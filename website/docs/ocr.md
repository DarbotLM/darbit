---
id: ocr
title: OCR
sidebar_position: 5
description: Detect text regions with Darbit's native OpenCV pipeline and optionally recognize them with a PyTorch CRNN/CTC model.
keywords: [darbit ocr, native ocr, text detection, CRNN, CTC, text recognition]
---

# OCR

Darbit includes a native OCR pipeline with no PaddleOCR or PaddlePaddle dependency:

- An OpenCV text-region detector that works without model weights.
- An optional PyTorch CRNN/BiLSTM/CTC recognizer.
- Typed results with plotting, image saving, and structured summaries.

Recognition weights are not bundled in this release. Detection works immediately; accurate text recognition requires a
trained Darbit CRNN checkpoint supplied by the caller.

## Command line

Run detection-only OCR:

```bash
darbit ocr source=path/to/document.jpg
```

The command prints detected regions and saves an annotated image. Provide recognition weights when they are available:

```bash
darbit ocr source=path/to/document.jpg rec_weights=path/to/recognizer.pt
```

## Python API

`OCR()` runs detection-only by default:

```python
from darbit import OCR

result = OCR().predict("path/to/document.jpg")

for word in result:
    print(word.xyxy, word.det_conf)

result.save("ocr-result.jpg")
print(result.summary())
```

Enable recognition with a trained checkpoint:

```python
from darbit import OCR

ocr = OCR(rec_weights="path/to/recognizer.pt", device="cuda:0")
result = ocr.predict("path/to/document.jpg")

print(result.text())
for word in result:
    print(word.text, word.rec_conf, word.xyxy)
```

The source can be an image path or a BGR/grayscale NumPy array.

## Result contract

Each `OCRWord` contains:

| Field | Meaning |
| --- | --- |
| `xyxy` | Axis-aligned text-region coordinates. |
| `det_conf` | Classical detector quality score from 0 to 1. |
| `text` | Recognized text, or `None` in detection-only mode. |
| `rec_conf` | Recognition confidence, or `None` in detection-only mode. |

`OCRResult` preserves the source image, returns words in reading order, records stage timings, and supports `text()`,
`summary()`, `plot()`, and `save()`.

## Training status

The detector and recognition architecture are native, but this first release does not include pretrained recognition
weights, OCR training commands, table extraction, orientation classification, or language-specific model packs. These
remain roadmap work and are not represented as complete PaddleOCR feature parity.

Detection and OBB tasks remain useful when training learned document-layout or rotated-text localizers. See
[Vision Tasks](./vision-tasks.md) for those workflows and [API](./api.md) for the broader model interface.
