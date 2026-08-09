# darbit AGPL-3.0 License - https://github.com/darbotlm/darbit/license
"""darbit native OCR: OpenCV-based text detection and CRNN-based text recognition.

This is the first foundation of a Darbit-native OCR stack that does not import or depend on `paddleocr`,
`paddlepaddle`, or `x2paddle`. It intentionally does not claim feature parity with PaddleOCR:

- Text-region detection (`TextRegionDetector`) is a real, working classical OpenCV algorithm, usable immediately with
  no trained weights and no network access.
- Text recognition (`TextRecognizer`, `CRNN`) is a real, working native PyTorch architecture, but darbit does not
  bundle pretrained recognition weights in this release. Recognition requires either a caller-supplied checkpoint
  (`weights=`) or an explicit `allow_untrained=True` opt-in acknowledging non-accurate output.

Usage: See `darbit/ocr/pipeline.py` (`OCR` facade), `darbit/ocr/detection.py`, `darbit/ocr/recognition.py`, and
`darbit/ocr/results.py` for the typed public API.
"""

from __future__ import annotations

from darbit.ocr.charset import DEFAULT_CHARSET, ENGLISH_ALNUM, ENGLISH_PRINTABLE, CTCLabelConverter
from darbit.ocr.detection import TextRegionDetector, load_image
from darbit.ocr.errors import OCRDependencyError, OCRError, OCRWeightsError
from darbit.ocr.pipeline import OCR
from darbit.ocr.recognition import CRNN, TextRecognizer
from darbit.ocr.results import OCRResult, OCRWord

__all__ = (
    "CRNN",
    "DEFAULT_CHARSET",
    "ENGLISH_ALNUM",
    "ENGLISH_PRINTABLE",
    "OCR",
    "CTCLabelConverter",
    "OCRDependencyError",
    "OCRError",
    "OCRResult",
    "OCRWeightsError",
    "OCRWord",
    "TextRecognizer",
    "TextRegionDetector",
    "load_image",
)
