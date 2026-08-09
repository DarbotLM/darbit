# darbit AGPL-3.0 License - https://github.com/darbotlm/darbit/license
"""Native darbit OCR pipeline: classical text-region detection plus optional CRNN-based text recognition.

This module composes :class:`darbit.ocr.detection.TextRegionDetector` (always available, no weights required) with an
optional :class:`darbit.ocr.recognition.TextRecognizer` (requires either user-supplied weights or an explicit
`allow_untrained_recognizer=True` opt-in) into a single `OCR.predict()` entry point that returns a typed
:class:`darbit.ocr.results.OCRResult`.
"""

from __future__ import annotations

import time
from pathlib import Path

import numpy as np

from darbit.ocr.charset import DEFAULT_CHARSET
from darbit.ocr.detection import TextRegionDetector, load_image
from darbit.ocr.recognition import TextRecognizer
from darbit.ocr.results import OCRResult, OCRWord


class OCR:
    """End-to-end native darbit OCR pipeline: text-region detection plus optional text recognition.

    By default `OCR()` runs detection-only (no recognizer configured) so it works with zero extra setup, no network
    access, and no bundled model weights -- consistent with darbit not shipping pretrained OCR recognition weights in
    this release. Pass `rec_weights` (a trained CRNN checkpoint) or `allow_untrained_recognizer=True` to also populate
    `OCRWord.text`/`rec_conf`.

    Attributes:
        detector (TextRegionDetector): Classical OpenCV text-region detector.
        recognizer (TextRecognizer | None): Optional CRNN-based text recognizer.

    Examples:
        >>> import numpy as np
        >>> ocr = OCR()  # detection-only, no weights required
        >>> blank = np.full((64, 256, 3), 255, dtype=np.uint8)
        >>> result = ocr.predict(blank)
        >>> len(result)
        0
    """

    def __init__(
        self,
        rec_weights: str | Path | None = None,
        allow_untrained_recognizer: bool = False,
        charset: str = DEFAULT_CHARSET,
        device: str | None = None,
        detector_kwargs: dict | None = None,
    ) -> None:
        """Initialize the OCR pipeline.

        Args:
            rec_weights (str | Path | None): Path to a trained CRNN recognition checkpoint. If None and
                `allow_untrained_recognizer` is False, the pipeline runs detection-only.
            allow_untrained_recognizer (bool): If True and `rec_weights` is None, enable the recognizer with random
                initialization (for pipeline wiring/testing only; not accurate text output).
            charset (str): Character set for the recognizer; ignored if the recognizer is not enabled.
            device (str | None): Device for the recognizer (e.g. "cpu", "cuda:0"); ignored if the recognizer is not
                enabled.
            detector_kwargs (dict | None): Extra keyword arguments forwarded to `TextRegionDetector`.
        """
        self.detector = TextRegionDetector(**(detector_kwargs or {}))
        self.recognizer: TextRecognizer | None = None
        if rec_weights is not None or allow_untrained_recognizer:
            self.recognizer = TextRecognizer(
                weights=rec_weights, charset=charset, device=device, allow_untrained=allow_untrained_recognizer
            )

    def predict(self, source: str | Path | np.ndarray) -> OCRResult:
        """Run the OCR pipeline on a single image.

        Args:
            source (str | Path | np.ndarray): Path to an image file, or a BGR/grayscale numpy array.

        Returns:
            (OCRResult): Detected (and, if a recognizer is configured, recognized) text regions in reading order.
        """
        t_start = time.perf_counter()
        img = load_image(source)

        t0 = time.perf_counter()
        regions = self.detector.detect(img)
        detect_ms = (time.perf_counter() - t0) * 1000

        words = []
        recognize_ms = 0.0
        for box, det_conf in regions:
            text, rec_conf = None, None
            if self.recognizer is not None:
                x1, y1, x2, y2 = (round(v) for v in box)
                crop = img[max(y1, 0) : max(y2, 1), max(x1, 0) : max(x2, 1)]
                if crop.size:
                    t1 = time.perf_counter()
                    text, rec_conf = self.recognizer.recognize(crop)
                    recognize_ms += (time.perf_counter() - t1) * 1000
            words.append(OCRWord(xyxy=box, det_conf=det_conf, text=text, rec_conf=rec_conf))

        total_ms = (time.perf_counter() - t_start) * 1000
        path = str(source) if isinstance(source, (str, Path)) else ""
        return OCRResult(
            orig_img=img,
            path=path,
            words=words,
            speed={"detect": detect_ms, "recognize": recognize_ms, "total": total_ms},
        )


__all__ = ("OCR",)
