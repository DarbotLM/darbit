# darbit AGPL-3.0 License - https://github.com/darbotlm/darbit/license
"""Native, dependency-light text-region detection for darbit OCR.

This module intentionally does not use any learned detector: it is a classical, OpenCV-only pipeline (grayscale ->
binarization -> directional morphological merge -> contour filtering) that finds candidate text/word regions without
requiring any downloaded weights or network access. It is the "detection" half of the native OCR foundation described
in the darbit OCR roadmap; recognition (reading the text inside each region) is a separate, optional stage in
:mod:`darbit.ocr.recognition` that does require a model (either user-supplied weights or an explicit opt-in to run
untrained).
"""

from __future__ import annotations

from pathlib import Path

import numpy as np

from darbit.ocr.errors import OCRDependencyError
from darbit.utils.patches import imread

try:
    import cv2
except ImportError as e:  # pragma: no cover - opencv-python is a hard darbit dependency, this is a defensive guard
    raise OCRDependencyError(
        "darbit.ocr text detection requires OpenCV. Install it with: pip install opencv-python"
    ) from e


def load_image(source: str | Path | np.ndarray) -> np.ndarray:
    """Load a BGR image from a file path or pass through an existing numpy array.

    Args:
        source (str | Path | np.ndarray): Path to an image file, or an already-loaded BGR/grayscale numpy array.

    Returns:
        (np.ndarray): BGR image as a numpy array of shape (H, W, 3).

    Raises:
        FileNotFoundError: If `source` is a path and the image cannot be read.
        TypeError: If `source` is neither a path-like object nor a numpy array.
    """
    if isinstance(source, np.ndarray):
        img = source
        if img.ndim == 2:
            img = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)
        return img
    if isinstance(source, (str, Path)):
        img = imread(str(source))
        if img is None:
            raise FileNotFoundError(f"Could not read image: {source}")
        return img
    raise TypeError(f"source must be a str, Path, or np.ndarray, got {type(source)}")


class TextRegionDetector:
    """Classical, model-free text-region detector using OpenCV binarization and morphology.

    The algorithm: (1) grayscale + Otsu binarization (auto-inverted so text is foreground on both light- and
    dark-background images), (2) a wide, short morphological closing kernel that merges nearby character strokes into
    word/line-shaped blobs while suppressing sparse non-text noise, (3) contour extraction with area/aspect/solidity
    filtering to discard blobs unlikely to be text, and (4) reading-order sorting (top-to-bottom, then left-to-right
    within a text-line band).

    This is a real, working algorithm (not a stub): it requires no trained weights, no network access, and no
    PaddleOCR-family dependency. It is best suited to reasonably high-contrast printed/UI text; it is not a
    replacement for a learned scene-text detector on complex natural images.

    Attributes:
        min_area (int): Minimum contour bounding-box area (in pixels) to keep as a candidate text region.
        max_area_ratio (float): Maximum fraction of total image area a single region may cover (filters full-image
            false positives such as page borders).
        merge_kernel (tuple[int, int]): (width, height) of the morphological closing kernel used to merge characters
            into words; wider merges more aggressively across whitespace.
        min_solidity (float): Minimum ratio of contour area to its bounding-box area; filters sparse, non-text blobs.

    Examples:
        >>> import numpy as np
        >>> detector = TextRegionDetector()
        >>> blank = np.full((64, 256, 3), 255, dtype=np.uint8)
        >>> detector.detect(blank)
        []
    """

    def __init__(
        self,
        min_area: int = 24,
        max_area_ratio: float = 0.5,
        merge_kernel: tuple[int, int] = (15, 3),
        min_solidity: float = 0.15,
    ) -> None:
        """Initialize the detector with region-filtering thresholds.

        Args:
            min_area (int): Minimum contour bounding-box area (pixels) to keep as a candidate text region.
            max_area_ratio (float): Maximum fraction of total image area a single region may cover.
            merge_kernel (tuple[int, int]): (width, height) of the morphological closing kernel.
            min_solidity (float): Minimum contour-area / bounding-box-area ratio to keep a region.
        """
        self.min_area = min_area
        self.max_area_ratio = max_area_ratio
        self.merge_kernel = merge_kernel
        self.min_solidity = min_solidity

    def _binarize(self, gray: np.ndarray) -> np.ndarray:
        """Return a binary image with text as white foreground on a black background."""
        _, binary = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
        # THRESH_OTSU with INV assumes darker text; if the result is mostly foreground the image likely has light
        # text on a dark background (or is inverted), so flip it back.
        if cv2.countNonZero(binary) > binary.size * 0.5:
            binary = cv2.bitwise_not(binary)
        return binary

    def detect(self, source: str | Path | np.ndarray) -> list[tuple[tuple[float, float, float, float], float]]:
        """Detect candidate text regions in an image.

        Args:
            source (str | Path | np.ndarray): Path to an image file, or a BGR/grayscale numpy array.

        Returns:
            (list[tuple[tuple[float, float, float, float], float]]): List of ((x1, y1, x2, y2), confidence) tuples in
                reading order. `confidence` is a heuristic in [0, 1] derived from contour solidity, not a learned
                probability.
        """
        img = load_image(source)
        h, w = img.shape[:2]
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY) if img.ndim == 3 else img
        binary = self._binarize(gray)

        kernel = cv2.getStructuringElement(cv2.MORPH_RECT, self.merge_kernel)
        merged = cv2.morphologyEx(binary, cv2.MORPH_CLOSE, kernel)

        contours, _ = cv2.findContours(merged, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        max_area = h * w * self.max_area_ratio

        regions = []
        for cnt in contours:
            x, y, bw, bh = cv2.boundingRect(cnt)
            box_area = bw * bh
            if box_area < self.min_area or box_area > max_area:
                continue
            solidity = cv2.contourArea(cnt) / box_area if box_area else 0.0
            if solidity < self.min_solidity:
                continue
            regions.append(((float(x), float(y), float(x + bw), float(y + bh)), float(min(solidity, 1.0))))

        return self._sort_reading_order(regions)

    @staticmethod
    def _sort_reading_order(
        regions: list[tuple[tuple[float, float, float, float], float]],
    ) -> list[tuple[tuple[float, float, float, float], float]]:
        """Sort regions top-to-bottom into text-line bands, then left-to-right within each band."""
        if not regions:
            return regions
        heights = [box[3] - box[1] for box, _ in regions]
        band_height = max(np.median(heights) * 0.6, 1.0)

        def sort_key(item):
            (x1, y1, _, _), _ = item
            return (round(y1 / band_height), x1)

        return sorted(regions, key=sort_key)


__all__ = ("TextRegionDetector", "load_image")
