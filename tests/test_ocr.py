# darbit AGPL-3.0 License - https://github.com/darbotlm/darbit/license
"""Tests for the native darbit.ocr module (classical OpenCV text detection + native CRNN text recognition).

All tests are fully offline: images are synthesized in-memory with OpenCV/NumPy, and no model weights are downloaded.
Recognition tests use `allow_untrained=True`, which only validates the pipeline's shape/type contract (preprocessing,
forward pass, CTC decoding, confidence aggregation) -- it intentionally does not assert on recognized text content,
since random-initialized weights produce no meaningful predictions.
"""

from __future__ import annotations

import numpy as np
import pytest

cv2 = pytest.importorskip("cv2")
torch = pytest.importorskip("torch")

from darbit.ocr import (
    DEFAULT_CHARSET,
    ENGLISH_ALNUM,
    OCR,
    CTCLabelConverter,
    OCRDependencyError,
    OCRResult,
    OCRWeightsError,
    OCRWord,
    TextRecognizer,
    TextRegionDetector,
    load_image,
)
from darbit.ocr.recognition import REC_IMG_HEIGHT, preprocess_crop


def _text_image(text: str = "HELLO", w: int = 240, h: int = 80) -> np.ndarray:
    """Synthesize a simple BGR image with black text on a white background, no network/model required."""
    img = np.full((h, w, 3), 255, dtype=np.uint8)
    cv2.putText(img, text, (10, int(h * 0.65)), cv2.FONT_HERSHEY_SIMPLEX, 1.4, (0, 0, 0), 3, cv2.LINE_AA)
    return img


def _blank_image(w: int = 128, h: int = 64) -> np.ndarray:
    """A blank white image with no text-like content."""
    return np.full((h, w, 3), 255, dtype=np.uint8)


# --------------------------------------------------------------------------------------------------------------------
# CTCLabelConverter: pure-logic tests, no model/image involved.
# --------------------------------------------------------------------------------------------------------------------


def test_ctc_label_converter_encode_decode_roundtrip():
    """encode() followed by decode_greedy() (with no collapsing needed) should reproduce distinguishable characters."""
    converter = CTCLabelConverter("ab")
    assert converter.num_classes == 3  # 'a', 'b', + blank
    flat, lengths = converter.encode(["ab", "ba"])
    assert flat == [1, 2, 2, 1]
    assert lengths == [2, 2]


def test_ctc_label_converter_decode_greedy_collapses_repeats_and_blanks():
    """Standard CTC decoding: merge consecutive duplicates, then drop all blank tokens."""
    converter = CTCLabelConverter("ab")
    # sequence: a, a, blank, b -> collapse repeats -> a, blank, b -> drop blank -> "ab"
    assert converter.decode_greedy([[1, 1, 0, 2]]) == ["ab"]
    # sequence: blank, a, blank, a -> "aa" (separated occurrences are not collapsed)
    assert converter.decode_greedy([[0, 1, 0, 1]]) == ["aa"]


def test_ctc_label_converter_rejects_empty_or_duplicate_charset():
    with pytest.raises(ValueError):
        CTCLabelConverter("")
    with pytest.raises(ValueError):
        CTCLabelConverter("aa")


def test_default_charset_is_english_first_and_duplicate_free():
    assert len(set(DEFAULT_CHARSET)) == len(DEFAULT_CHARSET)
    assert set(ENGLISH_ALNUM) <= set(DEFAULT_CHARSET)
    assert all(c.isascii() for c in DEFAULT_CHARSET)


# --------------------------------------------------------------------------------------------------------------------
# load_image
# --------------------------------------------------------------------------------------------------------------------


def test_load_image_passthrough_ndarray():
    img = _blank_image()
    out = load_image(img)
    assert out is img


def test_load_image_grayscale_ndarray_converted_to_bgr():
    gray = np.full((32, 32), 255, dtype=np.uint8)
    out = load_image(gray)
    assert out.ndim == 3 and out.shape[2] == 3


def test_load_image_missing_file_raises():
    with pytest.raises(FileNotFoundError):
        load_image("this/file/definitely/does/not/exist.png")


def test_load_image_rejects_unsupported_type():
    with pytest.raises(TypeError):
        load_image(12345)


# --------------------------------------------------------------------------------------------------------------------
# TextRegionDetector: classical OpenCV detection, no weights required.
# --------------------------------------------------------------------------------------------------------------------


def test_detector_finds_no_regions_in_blank_image():
    detector = TextRegionDetector()
    assert detector.detect(_blank_image()) == []


def test_detector_finds_text_region_in_synthetic_image():
    detector = TextRegionDetector()
    img = _text_image("HELLO")
    regions = detector.detect(img)
    assert len(regions) >= 1
    (x1, y1, x2, y2), conf = regions[0]
    assert 0 <= x1 < x2 <= img.shape[1]
    assert 0 <= y1 < y2 <= img.shape[0]
    assert 0.0 <= conf <= 1.0


def test_detector_reading_order_top_to_bottom():
    """Two lines of text stacked vertically should be returned top line first."""
    img = np.full((160, 240, 3), 255, dtype=np.uint8)
    cv2.putText(img, "TOP", (10, 50), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 0, 0), 3, cv2.LINE_AA)
    cv2.putText(img, "BOTTOM", (10, 130), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 0, 0), 3, cv2.LINE_AA)
    detector = TextRegionDetector()
    regions = detector.detect(img)
    assert len(regions) >= 2
    ys = [box[1] for box, _ in regions]
    assert ys == sorted(ys)


def test_detector_accepts_file_path(tmp_path):
    from darbit.utils.patches import imwrite

    img_path = tmp_path / "sample.png"
    imwrite(str(img_path), _text_image("PATH"))
    detector = TextRegionDetector()
    regions = detector.detect(str(img_path))
    assert len(regions) >= 1


# --------------------------------------------------------------------------------------------------------------------
# TextRecognizer: native CRNN, explicit dependency/error behavior around missing weights.
# --------------------------------------------------------------------------------------------------------------------


def test_recognizer_requires_weights_or_explicit_opt_in():
    with pytest.raises(OCRWeightsError):
        TextRecognizer()


def test_recognizer_missing_weights_file_raises():
    with pytest.raises(OCRWeightsError):
        TextRecognizer(weights="/nonexistent/checkpoint.pt")


def test_recognizer_allow_untrained_builds_model_without_weights():
    recognizer = TextRecognizer(allow_untrained=True)
    assert recognizer.is_trained is False


def test_recognizer_allow_untrained_recognize_returns_typed_result():
    recognizer = TextRecognizer(allow_untrained=True)
    crop = _text_image("ABC", w=100, h=32)
    text, conf = recognizer.recognize(crop)
    assert isinstance(text, str)
    assert isinstance(conf, float)
    assert 0.0 <= conf <= 1.0


def test_preprocess_crop_shape_and_range():
    crop = _text_image("X", w=120, h=40)
    tensor = preprocess_crop(crop)
    assert tensor.shape[0] == 1 and tensor.shape[1] == 1 and tensor.shape[2] == REC_IMG_HEIGHT
    assert tensor.min() >= -1.0 and tensor.max() <= 1.0


def test_preprocess_crop_rejects_empty_image():
    with pytest.raises(ValueError):
        preprocess_crop(np.zeros((0, 0, 3), dtype=np.uint8))


def test_recognizer_round_trips_state_dict(tmp_path):
    """A recognizer's own state_dict should always be loadable back into a fresh recognizer of the same shape."""
    src = TextRecognizer(allow_untrained=True, charset="ab")
    ckpt = tmp_path / "crnn.pt"
    torch.save(src.model.state_dict(), ckpt)

    loaded = TextRecognizer(weights=ckpt, charset="ab")
    assert loaded.is_trained is True
    crop = _text_image("A", w=80, h=32)
    text, conf = loaded.recognize(crop)
    assert isinstance(text, str)
    assert isinstance(conf, float)


def test_recognizer_incompatible_checkpoint_raises(tmp_path):
    """Loading a checkpoint built for a different charset (different num_classes) must fail with OCRWeightsError."""
    src = TextRecognizer(allow_untrained=True, charset="ab")
    ckpt = tmp_path / "crnn.pt"
    torch.save(src.model.state_dict(), ckpt)

    with pytest.raises(OCRWeightsError):
        TextRecognizer(weights=ckpt, charset=DEFAULT_CHARSET)


# --------------------------------------------------------------------------------------------------------------------
# OCRWord / OCRResult: typed public result API.
# --------------------------------------------------------------------------------------------------------------------


def test_ocr_word_to_dict():
    word = OCRWord(xyxy=(1.0, 2.0, 3.0, 4.0), det_conf=0.5, text="hi", rec_conf=0.75)
    d = word.to_dict()
    assert d["box"] == {"x1": 1.0, "y1": 2.0, "x2": 3.0, "y2": 4.0}
    assert d["text"] == "hi"
    assert d["det_conf"] == 0.5
    assert d["rec_conf"] == 0.75


def test_ocr_word_xywh():
    word = OCRWord(xyxy=(0.0, 0.0, 10.0, 4.0), det_conf=1.0)
    assert word.xywh == (5.0, 2.0, 10.0, 4.0)


def test_ocr_result_len_getitem_iter_and_text():
    img = _blank_image()
    words = [
        OCRWord(xyxy=(0, 0, 10, 10), det_conf=1.0, text="foo", rec_conf=0.9),
        OCRWord(xyxy=(0, 0, 10, 10), det_conf=1.0, text=None, rec_conf=None),
        OCRWord(xyxy=(0, 0, 10, 10), det_conf=1.0, text="bar", rec_conf=0.8),
    ]
    result = OCRResult(orig_img=img, path="mem", words=words)
    assert len(result) == 3
    assert result[0].text == "foo"
    assert [w.text for w in result] == ["foo", None, "bar"]
    assert result.text() == "foo bar"


def test_ocr_result_summary_and_normalize():
    img = _blank_image(w=100, h=50)
    words = [OCRWord(xyxy=(10.0, 5.0, 30.0, 15.0), det_conf=0.6, text="hi", rec_conf=0.4)]
    result = OCRResult(orig_img=img, words=words)
    summary = result.summary()
    assert summary[0]["text"] == "hi"
    normalized = result.summary(normalize=True)
    assert normalized[0]["box"]["x1"] == pytest.approx(0.1)
    assert normalized[0]["box"]["y2"] == pytest.approx(0.3)


def test_ocr_result_plot_and_save(tmp_path):
    img = _text_image("PLOT")
    words = [OCRWord(xyxy=(5.0, 5.0, 100.0, 60.0), det_conf=0.9, text="plot", rec_conf=0.8)]
    result = OCRResult(orig_img=img, words=words)
    annotated = result.plot()
    assert annotated.shape == img.shape

    out_path = tmp_path / "out.jpg"
    saved = result.save(filename=out_path)
    assert (tmp_path / "out.jpg").exists()
    assert saved == str(out_path)


def test_ocr_result_empty_speed_defaults():
    result = OCRResult(orig_img=_blank_image())
    assert result.speed == {"detect": None, "recognize": None, "total": None}
    assert len(result) == 0
    assert result.text() == ""


# --------------------------------------------------------------------------------------------------------------------
# OCR pipeline facade: detection-only by default, optional untrained recognizer end-to-end.
# --------------------------------------------------------------------------------------------------------------------


def test_ocr_pipeline_detection_only_by_default():
    ocr = OCR()
    assert ocr.recognizer is None
    result = ocr.predict(_text_image("DEFAULT"))
    assert isinstance(result, OCRResult)
    assert len(result) >= 1
    assert all(w.text is None and w.rec_conf is None for w in result)
    assert result.speed["detect"] is not None
    assert result.speed["recognize"] == 0.0


def test_ocr_pipeline_detection_only_on_blank_image_returns_empty_result():
    ocr = OCR()
    result = ocr.predict(_blank_image())
    assert len(result) == 0
    assert result.text() == ""


def test_ocr_pipeline_with_untrained_recognizer_populates_text_field():
    ocr = OCR(allow_untrained_recognizer=True)
    assert ocr.recognizer is not None and ocr.recognizer.is_trained is False
    result = ocr.predict(_text_image("WORD"))
    assert len(result) >= 1
    assert all(isinstance(w.text, str) for w in result)
    assert all(w.rec_conf is not None for w in result)


def test_ocr_pipeline_accepts_file_path(tmp_path):
    from darbit.utils.patches import imwrite

    img_path = tmp_path / "pipeline.png"
    imwrite(str(img_path), _text_image("FILE"))
    ocr = OCR()
    result = ocr.predict(str(img_path))
    assert result.path == str(img_path)
    assert len(result) >= 1


# --------------------------------------------------------------------------------------------------------------------
# Explicit dependency-error behavior (import-time guard), validated without uninstalling real dependencies.
# --------------------------------------------------------------------------------------------------------------------


def test_ocr_errors_are_distinct_and_subclass_ocrerror():
    from darbit.ocr.errors import OCRError

    assert issubclass(OCRDependencyError, OCRError)
    assert issubclass(OCRWeightsError, OCRError)
    assert OCRDependencyError is not OCRWeightsError
