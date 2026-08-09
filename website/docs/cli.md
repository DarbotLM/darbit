---
id: cli
title: CLI
sidebar_position: 3
description: The darbit and yolo command line interfaces share one TASK MODE ARGS grammar for training, validation, prediction, export, tracking, and benchmarking.
keywords: [darbit cli, yolo cli, command line interface, train, predict, export, track, benchmark]
---

# Command Line Interface

Darbit installs two equivalent console entry points, `darbit` and `yolo`, that both resolve to the same command parser. Use whichever name reads better in your scripts; every example below works identically with either.

## Syntax

```bash
darbit TASK MODE ARGS
```

- **`TASK`** (optional) is one of `detect`, `segment`, `semantic`, `depth`, `classify`, `pose`, `obb`. When omitted, Darbit infers the task from the loaded model checkpoint.
- **`MODE`** (required) is one of `train`, `val`, `predict`, `export`, `track`, `benchmark`.
- **`ARGS`** (optional) are any number of `key=value` pairs, such as `imgsz=640` or `epochs=100`, that override the defaults documented in the [API](./api.md) configuration reference.

## Train

Train a detection model for 10 epochs with an initial learning rate of 0.01:

```bash
darbit train data=coco8.yaml model=yolo26n.pt epochs=10 lr0=0.01
```

## Validate

Validate a pretrained detection model at batch size 1 and image size 640:

```bash
darbit val model=yolo26n.pt data=coco8.yaml batch=1 imgsz=640
```

## Predict

Run inference on an image, video, directory, glob, URL, or webcam index. Task is inferred from the checkpoint, so it can be omitted:

```bash
darbit predict model=yolo26n-seg.pt source='https://darbit.example/assets/bus.jpg' imgsz=320
```

## Export

Export a trained model to a deployment format. No `TASK` is required for export:

```bash
darbit export model=yolo26n-cls.pt format=onnx imgsz=224,128
```

## Track

Run multi-object tracking with a persistent ID across video frames, built on top of predict:

```bash
darbit track source=path/to/video.mp4 model=yolo26n.pt tracker=bytetrack.yaml
```

## Benchmark

Benchmark a model's speed and accuracy across every supported export format:

```bash
darbit benchmark model=yolo26n.pt data=coco8.yaml imgsz=640
```

## Solutions

Ready-made vision applications skip the `TASK MODE` grammar entirely and run directly from the CLI:

```bash
# Count objects crossing a region in a video
darbit solutions count source=path/to/video.mp4 region="[(20, 400), (1080, 400), (1080, 360), (20, 360)]"

# Generate a heatmap of activity across a video
darbit solutions heatmap model=yolo26n.pt

# Launch the local Streamlit inference dashboard
darbit streamlit-predict
```

List every available solution with:

```bash
darbit solutions help
```

## Special commands

```bash
darbit help          # print the full CLI help message
darbit checks         # verify your environment and print version information
darbit version        # print the installed Darbit version
darbit settings       # view or reset persisted global settings
darbit login API_KEY  # authenticate against the darbit Platform
darbit logout         # clear stored authentication
darbit copy-cfg       # copy the default configuration YAML to the working directory
darbit cfg            # print every configurable argument and its default value
```

## Overriding arguments

Any argument in the default configuration can be overridden as a `key=value` pair, including nested types like lists (`imgsz=640,480`) and Python literals (`overlap_mask=False`). Run `darbit cfg` at any time to see the complete, current list of arguments and defaults.

Continue with [Vision Tasks](./vision-tasks.md) to see what each task produces, or [Local Platform](./local-platform.md) to run `darbit serve` for a browser-based workflow.
