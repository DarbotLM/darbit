---
id: overview
title: Overview
sidebar_position: 1
description: Darbit is a native computer vision and OCR package for detection, segmentation, classification, pose estimation, deployment, and portable local platform integration.
keywords: [darbit, computer vision, YOLO, object detection, segmentation, OCR, machine learning, deep learning, python package]
---

# Overview

Darbit (**Detection Analysis Reasoning Bounded Interpolation Transformer**) is a native, fully renamed and refactored implementation of a YOLO-family computer vision stack. It targets complete feature parity with the upstream project it descends from while using the `darbit` namespace throughout its Python package, CLI, and configuration files. Darbit does not require any other vision package to be installed alongside it.

The project ships one Python package, equivalent `yolo` and `darbit` command-line entry points, native OCR, and a portable local platform service. Everything in these docs builds on that single package.

## What Darbit provides

- **A single Python package.** `pip install darbit` gives you training, validation, inference, export, and tracking for every supported task through one `Model` facade.
- **Two CLI entry points.** `yolo TASK MODE ARGS` and `darbit TASK MODE ARGS` are aliases for the same entry point, so existing scripts and muscle memory transfer directly.
- **Seven vision tasks.** Detection, instance segmentation, semantic segmentation, depth estimation, classification, pose estimation, and oriented bounding boxes, all reachable with the same argument grammar.
- **Native OCR.** A local OpenCV text-region detector and optional PyTorch CRNN/CTC recognizer are available through `darbit.OCR` and `darbit ocr`. See [OCR](./ocr.md).
- **Twenty export formats.** ONNX, TensorRT, OpenVINO, CoreML, TensorFlow variants, LiteRT, and more, for deployment from cloud GPUs to edge devices.
- **A local platform.** `darbit serve` starts a loopback-only service for settings, events, webhooks, and model artifact storage. See [Local Platform](./local-platform.md).

## How the documentation is organized

| Section | What it covers |
| --- | --- |
| [Installation](./installation.md) | Supported Python and PyTorch versions, pip/conda/Docker/source installs, and verifying your environment. |
| [CLI](./cli.md) | The `TASK MODE ARGS` grammar shared by `yolo` and `darbit`, with worked examples for every mode. |
| [Vision Tasks](./vision-tasks.md) | The seven supported tasks, what each one outputs, and when to choose it. |
| [OCR](./ocr.md) | Using detection and OBB models for text-region localization, plus a recognition hand-off pattern for full OCR pipelines. |
| [Architecture](./architecture.md) | The engine/model/task layering that every family (YOLO, RT-DETR, SAM) is built from. |
| [Local Platform](./local-platform.md) | Running `darbit serve` for portable local settings, events, webhooks, and model artifact storage. |
| [API](./api.md) | The Python `Model` facade, `Results` objects, and configuration overrides. |
| [Contributing](./contributing.md) | Coding conventions, the PR workflow, and how to propose a new model family or task. |
| [Roadmap](./roadmap.md) | Where the project is headed across models, export targets, and the local platform. |

## Quick example

```bash
pip install darbit
darbit predict model=yolo26n.pt source='https://darbit.example/assets/bus.jpg'
```

The model weights and the sample image download automatically on first use, and the annotated result is saved under `runs/detect/predict`. Continue with [Installation](./installation.md) for the full setup reference or [CLI](./cli.md) for every command.

## License

Darbit is available under two license options:

- **AGPL-3.0** — an [OSI-approved](https://opensource.org/license/agpl-3.0) open-source license, suitable for open collaboration, research, and education.
- **Enterprise License** — for teams that need to embed Darbit into closed-source products and internal tools without the copyleft obligations of AGPL-3.0.

See the `LICENSE` file in the [darbit repository](https://github.com/darbotlm/darbit) for the full text.
