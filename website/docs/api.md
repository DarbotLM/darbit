---
id: api
title: API
sidebar_position: 8
description: The Python API surface for Darbit, the Model facade, Results objects, and configuration overrides shared with the CLI.
keywords: [darbit python api, model facade, results, predict, train, val, export, track]
---

# API

Darbit's Python API mirrors the CLI one-to-one: every `TASK MODE ARGS` command has an equivalent `Model` method call with the same keyword arguments.

## The `Model` facade

```python
from darbit import YOLO

# Load a pretrained checkpoint (downloads automatically on first use)
model = YOLO("yolo26n.pt")

# Train on your own dataset
train_results = model.train(
    data="coco8.yaml",   # dataset configuration YAML
    epochs=100,
    imgsz=640,
    device="cpu",        # or 0, or [0, 1, 2, 3] for multi-GPU
)

# Evaluate on the validation split
metrics = model.val()

# Run inference
results = model("path/to/image.jpg")
results[0].show()

# Export for deployment
path = model.export(format="onnx")
```

`YOLO` is the most common entry point, but the same facade backs every model family. Loading a checkpoint or config filename that matches a specialized family (for example a YOLO-World or RT-DETR checkpoint) automatically returns an instance with that family's behavior, while keeping the same five-method interface: `.train()`, `.val()`, `.predict()`, `.export()`, `.track()`.

## Predicting

```python
results = model.predict(
    source="path/to/image.jpg",
    conf=0.25,
    iou=0.7,
    imgsz=640,
    device="cpu",
)
```

`source` accepts a file path, directory, glob pattern, URL, video file, YouTube link, webcam index, or a list of any of these. `model(...)` is a shorthand for `model.predict(...)`.

## Results objects

Every predict or track call returns a list of `Results`, one per input image or frame, with task-appropriate accessors:

```python
for result in results:
    boxes = result.boxes       # detection boxes, present for detect/segment/pose/obb
    masks = result.masks       # instance segmentation masks, present for segment
    keypoints = result.keypoints  # pose keypoints, present for pose
    obb = result.obb           # rotated boxes, present for obb
    probs = result.probs       # classification probabilities, present for classify

    result.show()               # display annotated result
    result.save(filename="out.jpg")  # save annotated result to disk
    result.tojson()              # serialize detections to JSON
```

`Boxes`, `Masks`, `Keypoints`, `OBB`, and `Probs` all expose consistent tensor accessors (`.xyxy`, `.xywh`, `.xyxyn`, and their OBB equivalents `.xyxyxyxy`), so code that crops or post-processes results works the same way regardless of which task produced them. See [OCR](./ocr.md#python-api) for Darbit's native text-region result API.

## Training

```python
model = YOLO("yolo26n.pt")
model.train(data="coco8.yaml", epochs=100, imgsz=640)
```

Every argument accepted by the CLI's `key=value` syntax (see `darbit cfg` or [CLI](./cli.md)) is accepted as a Python keyword argument here, because both paths flow through the same configuration system described in [Architecture](./architecture.md#configuration-one-dict-flows-everywhere).

## Tracking

```python
results = model.track(source="path/to/video.mp4", tracker="bytetrack.yaml", persist=True)
```

`persist=True` keeps track IDs stable across repeated calls on frames from the same video stream.

## Exporting

```python
path = model.export(format="onnx", imgsz=640, dynamic=True, simplify=True)
```

`format` accepts any of the 20 supported deployment targets: `onnx`, `torchscript`, `openvino`, `engine` (TensorRT), `coreml`, `saved_model`, `pb`, `tflite`, `edgetpu`, `tfjs`, `paddle`, `ncnn`, `mnn`, `imx`, `rknn`, and others documented alongside the CLI `export` mode.

## Custom callbacks

Every engine component (`BaseTrainer`, `BaseValidator`, `BasePredictor`) supports lifecycle callbacks, which is how integrations such as Weights & Biases, TensorBoard, and MLflow hook into training and validation without modifying engine code:

```python
def on_train_epoch_end(trainer):
    print(f"Finished epoch {trainer.epoch}")

model.add_callback("on_train_epoch_end", on_train_epoch_end)
model.train(data="coco8.yaml", epochs=10)
```

Continue to [Architecture](./architecture.md) for how these calls map onto the underlying engine, or [Contributing](./contributing.md) to propose additions to the API.
