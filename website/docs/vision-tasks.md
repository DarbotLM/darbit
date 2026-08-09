---
id: vision-tasks
title: Vision Tasks
sidebar_position: 4
description: The seven vision tasks supported by Darbit, detection, instance segmentation, semantic segmentation, depth estimation, classification, pose estimation, and oriented bounding boxes.
keywords: [darbit tasks, object detection, instance segmentation, semantic segmentation, depth estimation, classification, pose estimation, oriented bounding box, obb]
---

# Vision Tasks

A task answers **what** you want out of an image or video frame. Darbit supports seven tasks through the same `Model` facade and the same `TASK MODE ARGS` CLI grammar, so switching tasks is a matter of loading a different checkpoint.

| Task | CLI keyword | Output | Typical use case |
| --- | --- | --- | --- |
| Detection | `detect` | Axis-aligned bounding boxes with class and confidence | Counting, alerting, general-purpose localization |
| Instance segmentation | `segment` | Per-object pixel masks in addition to boxes | Precise object outlines, area measurement |
| Semantic segmentation | `semantic` | A per-pixel class label for the whole frame | Scene understanding, drivable-area and free-space mapping |
| Depth estimation | `depth` | A per-pixel distance in meters | Monocular 3D perception, obstacle distance |
| Classification | `classify` | A single label (or top-k labels) for the whole image | Sorting, tagging, quality inspection |
| Pose estimation | `pose` | Keypoint locations per detected instance | Movement analysis, ergonomics, fitness tracking |
| Oriented bounding boxes | `obb` | Rotated bounding boxes with an angle | Aerial imagery, rotated text lines and documents |

## Detection

```bash
darbit detect predict model=yolo26n.pt source=path/to/image.jpg
```

Detection is the default task for most checkpoints and the foundation that [tracking](#tracking-on-top-of-any-task) and the [OCR text-localization pattern](./ocr.md) build on.

## Instance segmentation

```bash
darbit segment predict model=yolo26n-seg.pt source=path/to/image.jpg
```

Use instance segmentation when you need the exact silhouette of each object, not just its bounding box, for example measuring the area of a defect or cutting out an object cleanly from its background.

## Semantic segmentation

```bash
darbit semantic predict model=yolo26n-sem.pt source=path/to/image.jpg
```

Semantic segmentation labels every pixel with a class (road, sidewalk, building, sky) without distinguishing individual instances of the same class. It answers "what is at this pixel," where instance segmentation answers "which object does this pixel belong to."

## Depth estimation

```bash
darbit depth predict model=yolo26n-depth.pt source=path/to/image.jpg
```

Depth estimation turns a single RGB photo into a per-pixel distance map in meters, without requiring a stereo pair or a depth sensor. It is the newest task in Darbit and complements detection and segmentation for applications that need distance, not just position in the 2D frame.

## Classification

```bash
darbit classify predict model=yolo26n-cls.pt source=path/to/image.jpg
```

Classification assigns one label to the entire image. Use it for sorting pipelines, quality-control gates, or as a fast pre-filter before running a heavier detection model.

## Pose estimation

```bash
darbit pose predict model=yolo26n-pose.pt source=path/to/image.jpg
```

Pose estimation locates a fixed set of keypoints (joints) for each detected instance. It is commonly used for fitness-rep counting, ergonomics analysis, and action recognition.

## Oriented bounding boxes (OBB)

```bash
darbit obb predict model=yolo26n-obb.pt source=path/to/image.jpg
```

OBB adds a rotation angle to the standard bounding box, which matters whenever objects are not axis-aligned in the frame, for example ships and vehicles in aerial imagery or lines of text photographed at an angle. See [OCR](./ocr.md) for using OBB and detection models as the localization stage of a text-recognition pipeline.

## Tracking on top of any task

`track` mode adds a persistent ID across video frames to detect, segment, pose, and OBB models:

```bash
darbit track source=path/to/video.mp4 model=yolo26n.pt tracker=bytetrack.yaml
```

Darbit ships `bytetrack.yaml` and `botsort.yaml` tracker configurations out of the box, alongside additional tracker variants in `darbit/cfg/trackers/`.

## Choosing a task

Start from the output you need, not the model family:

- Need a box around every object? **Detection.**
- Need the exact pixels of every object? **Instance segmentation.**
- Need every pixel labeled, without separating instances? **Semantic segmentation.**
- Need distance to the camera? **Depth estimation.**
- Need one label for the whole image? **Classification.**
- Need joints or landmarks per object? **Pose estimation.**
- Need boxes that follow rotation, like text lines or aerial vehicles? **Oriented bounding boxes.**

Continue to [OCR](./ocr.md) to see how detection and OBB models fit into a full text-recognition pipeline, or [Architecture](./architecture.md) to see how every task shares the same engine internally.
