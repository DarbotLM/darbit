# darbit AGPL-3.0 License - https://github.com/darbotlm/darbit/license
"""Native PyTorch text-recognition architecture and wrapper for darbit OCR.

This module ships a real, working CRNN-style architecture (CNN feature extractor -> BiLSTM sequence encoder -> CTC
classifier) implemented purely in `torch`/`torchvision`-free PyTorch -- it never imports paddle, paddlepaddle, or
x2paddle. What it does *not* ship is a pretrained checkpoint: darbit does not currently bundle trained OCR recognition
weights, so :class:`TextRecognizer` requires either a `weights=` checkpoint path or an explicit
`allow_untrained=True` opt-in (random-initialized weights, useful for pipeline wiring and contract tests, not for
accurate text output). See `darbit.ocr.errors.OCRWeightsError` for the exact failure mode.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np

from darbit.ocr.charset import DEFAULT_CHARSET, CTCLabelConverter
from darbit.ocr.errors import OCRDependencyError, OCRWeightsError
from darbit.utils import LOGGER

try:
    import cv2
except ImportError as e:  # pragma: no cover - opencv-python is a hard darbit dependency, this is a defensive guard
    raise OCRDependencyError(
        "darbit.ocr recognition requires OpenCV. Install it with: pip install opencv-python"
    ) from e

try:
    import torch
    from torch import nn
except ImportError as e:
    raise OCRDependencyError(
        "darbit.ocr recognition requires PyTorch. Install it with: pip install torch (darbit already depends on "
        "torch for its detection models, so this should normally already be satisfied)."
    ) from e

REC_IMG_HEIGHT = 32  # fixed input height for the CRNN backbone


class CRNN(nn.Module):
    """Compact CNN + BiLSTM + CTC text-recognition network (English-first, PaddleOCR-free).

    Architecture: a 5-block convolutional backbone that reduces a fixed-height grayscale image to a 1-pixel-tall
    feature map while preserving the width dimension as a time axis, followed by a 2-layer bidirectional LSTM that
    models character context along that axis, and a final linear classifier producing per-timestep logits over the
    character set (plus the CTC blank class).

    Attributes:
        num_classes (int): Number of output classes, including the CTC blank class at index 0.
        hidden_size (int): Hidden size of each LSTM direction.

    Examples:
        >>> import torch
        >>> model = CRNN(num_classes=63)
        >>> x = torch.rand(2, 1, 32, 100)  # (N, C, H, W)
        >>> model(x).shape[1:]  # (T, N, num_classes) -> classes dim
        torch.Size([2, 63])
    """

    def __init__(self, num_classes: int, hidden_size: int = 256, in_channels: int = 1) -> None:
        """Initialize the CRNN model.

        Args:
            num_classes (int): Number of output classes, including the CTC blank class.
            hidden_size (int): Hidden size of each LSTM direction.
            in_channels (int): Number of input image channels (1 for grayscale).
        """
        super().__init__()
        self.num_classes = num_classes
        self.hidden_size = hidden_size

        self.cnn = nn.Sequential(
            nn.Conv2d(in_channels, 64, 3, 1, 1),
            nn.ReLU(inplace=True),
            nn.MaxPool2d(2, 2),  # H: 32 -> 16
            nn.Conv2d(64, 128, 3, 1, 1),
            nn.ReLU(inplace=True),
            nn.MaxPool2d(2, 2),  # H: 16 -> 8
            nn.Conv2d(128, 256, 3, 1, 1),
            nn.BatchNorm2d(256),
            nn.ReLU(inplace=True),
            nn.Conv2d(256, 256, 3, 1, 1),
            nn.ReLU(inplace=True),
            nn.MaxPool2d((2, 1), (2, 1)),  # H: 8 -> 4, W unchanged
            nn.Conv2d(256, 512, 3, 1, 1),
            nn.BatchNorm2d(512),
            nn.ReLU(inplace=True),
            nn.Conv2d(512, 512, 3, 1, 1),
            nn.BatchNorm2d(512),
            nn.ReLU(inplace=True),
            nn.MaxPool2d((2, 1), (2, 1)),  # H: 4 -> 2, W unchanged
            nn.Conv2d(512, 512, 2, 1, 0),  # H: 2 -> 1
            nn.ReLU(inplace=True),
        )
        self.rnn = nn.LSTM(512, hidden_size, num_layers=2, bidirectional=True, batch_first=False)
        self.fc = nn.Linear(hidden_size * 2, num_classes)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        """Run the forward pass.

        Args:
            x (torch.Tensor): Input batch of shape (N, C, H, W) with H == 32.

        Returns:
            (torch.Tensor): Log-probabilities of shape (T, N, num_classes), the layout expected by `torch.nn.CTCLoss`
                and by `decode`.
        """
        features = self.cnn(x)  # (N, C, 1, W')
        _n, _c, h, _w = features.shape
        if h != 1:
            raise ValueError(
                f"Expected CNN backbone to reduce height to 1, got {h}. Input height must be {REC_IMG_HEIGHT}."
            )
        features = features.squeeze(2).permute(2, 0, 1)  # (W', N, C) == (T, N, C)
        recurrent, _ = self.rnn(features)  # (T, N, 2*hidden)
        logits = self.fc(recurrent)  # (T, N, num_classes)
        return logits.log_softmax(dim=2)


def preprocess_crop(image: np.ndarray, target_height: int = REC_IMG_HEIGHT, max_width: int = 512) -> torch.Tensor:
    """Resize a BGR/grayscale word crop to the fixed recognizer input height and convert it to a model-ready tensor.

    Args:
        image (np.ndarray): BGR or grayscale image crop containing a single word/line of text.
        target_height (int): Height (pixels) the CRNN backbone expects; width is scaled to preserve aspect ratio.
        max_width (int): Maximum width (pixels) after resizing, to bound memory/compute for pathological inputs.

    Returns:
        (torch.Tensor): Float tensor of shape (1, 1, target_height, W) normalized to [-1, 1].
    """
    h, w = image.shape[:2]
    if h == 0 or w == 0:
        raise ValueError("image crop must have non-zero height and width")
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY) if image.ndim == 3 else image
    new_w = max(1, min(max_width, round(w * target_height / h)))
    resized = cv2.resize(gray, (new_w, target_height), interpolation=cv2.INTER_LINEAR)
    tensor = torch.from_numpy(resized).float().div(127.5).sub(1.0)  # [0,255] -> [-1,1]
    return tensor.unsqueeze(0).unsqueeze(0)  # (1, 1, H, W)


class TextRecognizer:
    """Wraps a `CRNN` model with preprocessing, CTC decoding, and explicit weights/dependency error behavior.

    darbit does not bundle pretrained OCR recognition weights in this release. Callers must either supply a compatible
    `state_dict` checkpoint via `weights`, or explicitly pass `allow_untrained=True` to run the architecture with
    random initialization (useful for validating the end-to-end pipeline shape/contract, not for accurate text).

    Attributes:
        charset (str): Ordered character set the model predicts over (see `darbit.ocr.charset`).
        converter (CTCLabelConverter): Encodes/decodes between characters and CTC class indices.
        device (torch.device): Device the model runs on.
        model (CRNN): The underlying recognition network.

    Examples:
        >>> import numpy as np
        >>> recognizer = TextRecognizer(allow_untrained=True)
        >>> crop = np.full((32, 100, 3), 255, dtype=np.uint8)
        >>> text, conf = recognizer.recognize(crop)
        >>> isinstance(text, str) and isinstance(conf, float)
        True
    """

    def __init__(
        self,
        weights: str | Path | None = None,
        charset: str = DEFAULT_CHARSET,
        device: str | torch.device | None = None,
        allow_untrained: bool = False,
        hidden_size: int = 256,
    ) -> None:
        """Initialize the recognizer.

        Args:
            weights (str | Path | None): Path to a `torch.save`-produced `state_dict` checkpoint compatible with
                `CRNN(num_classes=len(charset) + 1, hidden_size=hidden_size)`. Mutually exclusive in effect with
                `allow_untrained` only in the sense that `weights`, when given, always takes precedence.
            charset (str): Character set to recognize; see `darbit.ocr.charset.DEFAULT_CHARSET` for the default
                English-first set.
            device (str | torch.device | None): Device to run on; defaults to CUDA if available, else CPU.
            allow_untrained (bool): If True and `weights` is None, build the model with random initialization instead
                of raising `OCRWeightsError`. Output text will not be meaningful in this mode.
            hidden_size (int): Hidden size of each LSTM direction; must match the checkpoint if `weights` is given.

        Raises:
            OCRWeightsError: If `weights` is None and `allow_untrained` is False.
        """
        if weights is None and not allow_untrained:
            raise OCRWeightsError(
                "darbit.ocr does not bundle pretrained text-recognition weights in this release. Pass "
                "weights='/path/to/checkpoint.pt' to load a compatible CRNN state_dict, or pass "
                "allow_untrained=True to run the native architecture with random initialization (for pipeline "
                "wiring/testing only -- output text will not be accurate)."
            )
        self.charset = charset
        self.converter = CTCLabelConverter(charset)
        self.device = (
            torch.device(device) if device is not None else torch.device("cuda" if torch.cuda.is_available() else "cpu")
        )
        self.model = CRNN(num_classes=self.converter.num_classes, hidden_size=hidden_size).to(self.device)
        self._weights_loaded = False

        if weights is not None:
            weights = Path(weights)
            if not weights.is_file():
                raise OCRWeightsError(f"Recognition weights not found: {weights}")
            try:
                state_dict = torch.load(str(weights), map_location=self.device, weights_only=True)
            except TypeError:  # older torch without weights_only kwarg
                state_dict = torch.load(str(weights), map_location=self.device)
            try:
                self.model.load_state_dict(state_dict)
            except RuntimeError as e:
                raise OCRWeightsError(
                    f"Checkpoint at {weights} is incompatible with CRNN(num_classes={self.converter.num_classes}, "
                    f"hidden_size={hidden_size}): {e}"
                ) from e
            self._weights_loaded = True

        self.model.eval()

    @property
    def is_trained(self) -> bool:
        """Return True if real weights were loaded (False for `allow_untrained=True` random initialization)."""
        return self._weights_loaded

    @torch.no_grad()
    def recognize(self, image: np.ndarray) -> tuple[str, float]:
        """Recognize the text contained in a single cropped word/line image.

        Args:
            image (np.ndarray): BGR or grayscale image crop containing a single word/line of text.

        Returns:
            (tuple[str, float]): Decoded text (empty string if nothing decoded) and mean per-timestep confidence in
                [0, 1] (the average max-softmax probability across selected timesteps; not calibrated against
                ground truth for an untrained model).
        """
        tensor = preprocess_crop(image).to(self.device)
        log_probs = self.model(tensor)  # (T, N=1, C)
        probs = log_probs.exp()
        conf_per_t, idx_per_t = probs.max(dim=2)  # (T, N)
        idx_seq = idx_per_t[:, 0].tolist()
        text = self.converter.decode_greedy([idx_seq])[0]

        # Average confidence only over timesteps that survive CTC collapsing (non-blank, non-repeat).
        kept_conf = []
        prev = None
        for t, idx in enumerate(idx_seq):
            if idx != self.converter.blank_idx and idx != prev:
                kept_conf.append(conf_per_t[t, 0].item())
            prev = idx
        mean_conf = float(np.mean(kept_conf)) if kept_conf else 0.0
        return text, mean_conf


LOGGER.debug("darbit.ocr.recognition loaded (native CRNN architecture, no paddle/paddlepaddle dependency)")

__all__ = ("CRNN", "REC_IMG_HEIGHT", "TextRecognizer", "preprocess_crop")
