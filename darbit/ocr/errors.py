# darbit AGPL-3.0 License - https://github.com/darbotlm/darbit/license
"""Exception types for the native darbit OCR module."""

from __future__ import annotations


class OCRError(Exception):
    """Base exception for all darbit.ocr errors."""


class OCRDependencyError(OCRError):
    """Raised when an optional or required OCR dependency is missing or unusable.

    Examples:
        >>> raise OCRDependencyError("cv2 is required for text detection: pip install opencv-python")
        Traceback (most recent call last):
            ...
        darbit.ocr.errors.OCRDependencyError: cv2 is required for text detection: pip install opencv-python
    """


class OCRWeightsError(OCRError):
    """Raised when text-recognition weights are missing, invalid, or unspecified without explicit opt-in.

    This is distinct from :class:`OCRDependencyError`: the required Python packages (torch, opencv) are installed and
    importable, but no trained recognition weights are available. darbit does not bundle pretrained OCR recognition
    weights in this release, so this is the expected error unless the caller either supplies ``weights=`` pointing to a
    compatible checkpoint or explicitly passes ``allow_untrained=True`` to acknowledge random-initialized, non-accurate
    output (useful for pipeline wiring, shape/contract tests, and future fine-tuning).
    """
