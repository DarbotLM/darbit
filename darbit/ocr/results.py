# darbit AGPL-3.0 License - https://github.com/darbotlm/darbit/license
"""Typed result containers for the native darbit OCR pipeline.

These classes intentionally follow the conventions of :mod:`darbit.engine.results` (``SimpleClass`` string
representation, ``DataExportMixin`` for Polars/CSV/JSON export, ``Annotator``-based plotting) so OCR results feel
consistent with detection/segmentation ``Results`` objects elsewhere in darbit.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

import numpy as np

from darbit.utils import DataExportMixin, SimpleClass
from darbit.utils.patches import imwrite
from darbit.utils.plotting import Annotator, colors


@dataclass
class OCRWord:
    """A single detected (and optionally recognized) text region.

    Attributes:
        xyxy (tuple[float, float, float, float]): Axis-aligned box in the original image as (x1, y1, x2, y2).
        det_conf (float): Detector confidence/quality heuristic in [0, 1]; classical detectors report a proxy score
            (e.g. contour solidity), not a learned probability.
        text (str | None): Recognized text, or None if no recognizer was configured for the pipeline run.
        rec_conf (float | None): Mean per-character recognition confidence in [0, 1], or None if not recognized.
    """

    xyxy: tuple[float, float, float, float]
    det_conf: float
    text: str | None = None
    rec_conf: float | None = None

    @property
    def xywh(self) -> tuple[float, float, float, float]:
        """Return the box as (x_center, y_center, width, height)."""
        x1, y1, x2, y2 = self.xyxy
        return ((x1 + x2) / 2, (y1 + y2) / 2, x2 - x1, y2 - y1)

    def to_dict(self, decimals: int = 5) -> dict[str, Any]:
        """Convert this word to a plain, JSON-serializable dictionary.

        Args:
            decimals (int): Number of decimal places to round floating-point values to.

        Returns:
            (dict[str, Any]): Dictionary with `box`, `det_conf`, `text`, and `rec_conf` keys.
        """
        return {
            "box": {k: round(v, decimals) for k, v in zip(("x1", "y1", "x2", "y2"), self.xyxy)},
            "det_conf": round(self.det_conf, decimals),
            "text": self.text,
            "rec_conf": None if self.rec_conf is None else round(self.rec_conf, decimals),
        }


class OCRResult(SimpleClass, DataExportMixin):
    """Container for all words detected (and optionally recognized) in a single image.

    Attributes:
        orig_img (np.ndarray): The original BGR image as a numpy array.
        orig_shape (tuple[int, int]): Original image shape as (height, width).
        path (str): Path to the source image, or an empty string for in-memory arrays.
        words (list[OCRWord]): Detected text regions in reading order (top-to-bottom, left-to-right).
        speed (dict[str, float | None]): Stage timings in milliseconds: `detect`, `recognize`, `total`.

    Methods:
        text: Join all recognized word strings into a single string.
        summary: Convert results to a list of plain dictionaries (one per word).
        plot: Draw detected boxes (and recognized text, if any) on a copy of the original image.
        save: Write the annotated image to disk.

    Examples:
        >>> from darbit.ocr import OCR
        >>> result = OCR().predict("image.jpg")  # doctest: +SKIP
        >>> len(result)  # doctest: +SKIP
        >>> result.text()  # doctest: +SKIP
        >>> result.summary()  # doctest: +SKIP
    """

    def __init__(
        self,
        orig_img: np.ndarray,
        path: str = "",
        words: list[OCRWord] | None = None,
        speed: dict[str, float | None] | None = None,
    ) -> None:
        """Initialize an OCRResult.

        Args:
            orig_img (np.ndarray): The original BGR image as a numpy array.
            path (str): Path to the source image, or an empty string for in-memory arrays.
            words (list[OCRWord] | None): Detected (and optionally recognized) text regions.
            speed (dict[str, float | None] | None): Stage timings in milliseconds.
        """
        self.orig_img = orig_img
        self.orig_shape = orig_img.shape[:2]
        self.path = path
        self.words: list[OCRWord] = words or []
        self.speed = speed if speed is not None else {"detect": None, "recognize": None, "total": None}

    def __len__(self) -> int:
        """Return the number of detected words."""
        return len(self.words)

    def __getitem__(self, idx: int | slice) -> OCRWord | list[OCRWord]:
        """Return the word (or slice of words) at the given index."""
        return self.words[idx]

    def __iter__(self):
        """Iterate over detected words in reading order."""
        return iter(self.words)

    def text(self, sep: str = " ") -> str:
        """Join all recognized word strings into a single string, skipping unrecognized (text=None) words.

        Args:
            sep (str): Separator placed between recognized words.

        Returns:
            (str): Concatenated recognized text.
        """
        return sep.join(w.text for w in self.words if w.text)

    def summary(self, normalize: bool = False, decimals: int = 5) -> list[dict[str, Any]]:
        """Convert results to a list of plain dictionaries, one per detected word.

        Args:
            normalize (bool): If True, normalize box coordinates to [0, 1] relative to image shape.
            decimals (int): Number of decimal places to round floating-point values to.

        Returns:
            (list[dict[str, Any]]): One summary dictionary per word, ordered as `self.words`.
        """
        h, w = self.orig_shape
        out = []
        for word in self.words:
            d = word.to_dict(decimals=decimals)
            if normalize:
                d["box"] = {
                    "x1": round(d["box"]["x1"] / w, decimals),
                    "y1": round(d["box"]["y1"] / h, decimals),
                    "x2": round(d["box"]["x2"] / w, decimals),
                    "y2": round(d["box"]["y2"] / h, decimals),
                }
            out.append(d)
        return out

    def plot(self, conf: bool = True, line_width: int | None = None) -> np.ndarray:
        """Draw detected boxes and recognized text (if any) on a copy of the original image.

        Args:
            conf (bool): Whether to append confidence values to each label.
            line_width (int, optional): Line width for drawn boxes; auto-scaled from image size if None.

        Returns:
            (np.ndarray): Annotated BGR image as a numpy array.
        """
        annotator = Annotator(self.orig_img.copy(), line_width=line_width)
        for i, word in enumerate(self.words):
            label = word.text if word.text is not None else ""
            if conf:
                score = word.rec_conf if word.rec_conf is not None else word.det_conf
                label = f"{label} {score:.2f}".strip()
            annotator.box_label(list(word.xyxy), label, color=colors(i, True))
        return annotator.result()

    def save(self, filename: str | Path = "ocr_result.jpg", **kwargs) -> str:
        """Save the annotated image (see `plot`) to disk.

        Args:
            filename (str | Path): Output image path.
            **kwargs: Additional keyword arguments forwarded to `plot`.

        Returns:
            (str): The filename the image was saved to.
        """
        imwrite(str(filename), self.plot(**kwargs))
        return str(filename)


__all__ = ("OCRResult", "OCRWord")
