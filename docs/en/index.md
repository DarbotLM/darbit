---
title: YOLO Object Detection & Segmentation
comments: true
description: Discover darbit YOLO - the latest in real-time object detection and image segmentation. Learn about its features and maximize its potential in your projects.
keywords: darbit, YOLO, YOLO26, YOLO11, object detection, image segmentation, deep learning, computer vision, AI, machine learning, documentation, tutorial
---

<div align="center">
<br><br>
<a href="https://github.com/darbotlm/darbit/events/yolovision?utm_source=docs&utm_medium=referral&utm_campaign=yolovision26&utm_content=banner" target="_blank"><img width="100%" src="https://raw.githubusercontent.com/darbotlm/darbit/main/yolov8/banner-yolov8.png" alt="darbit YOLO banner"></a>
<br><br>
</div>

<p align="center">
<a href="https://darbotlm.github.io/darbit/zh">中文</a> ·
<a href="https://darbotlm.github.io/darbit/ko">한국어</a> ·
<a href="https://darbotlm.github.io/darbit/ja">日本語</a> ·
<a href="https://darbotlm.github.io/darbit/ru">Русский</a> ·
<a href="https://darbotlm.github.io/darbit/de">Deutsch</a> ·
<a href="https://darbotlm.github.io/darbit/fr">Français</a> ·
<a href="https://darbotlm.github.io/darbit/es">Español</a> ·
<a href="https://darbotlm.github.io/darbit/pt">Português</a> ·
<a href="https://darbotlm.github.io/darbit/tr">Türkçe</a> ·
<a href="https://darbotlm.github.io/darbit/vi">Tiếng Việt</a> ·
<a href="https://darbotlm.github.io/darbit/ar">العربية</a>
</p>

<div align="center">
<br>
    <a href="https://github.com/darbotlm/darbit/actions/workflows/ci.yml"><img src="https://github.com/darbotlm/darbit/actions/workflows/ci.yml/badge.svg" alt="darbit CI"></a>
    <a href="https://clickpy.clickhouse.com/dashboard/darbit"><img src="https://static.pepy.tech/badge/darbit" alt="darbit Downloads"></a>
    <a href="https://discord.com/invite/darbit"><img alt="darbit Discord" src="https://img.shields.io/discord/1089800235347353640?logo=discord&logoColor=white&label=Discord&color=blue"></a>
    <a href="https://github.com/darbotlm/darbit/discussions/"><img alt="darbit Forums" src="https://img.shields.io/discourse/users?server=https%3A%2F%2Fcommunity.github.com/darbotlm/darbit&logo=discourse&label=Forums&color=blue"></a>
    <a href="https://www.reddit.com/r/darbit/"><img alt="darbit Reddit" src="https://img.shields.io/reddit/subreddit-subscribers/darbit?style=flat&logo=reddit&logoColor=white&label=Reddit&color=blue"></a>
    <br>
    <a href="https://console.paperspace.com/github/darbit/darbit"><img src="https://assets.paperspace.io/img/gradient-badge.svg" alt="Run darbit on Gradient"></a>
    <a href="https://colab.research.google.com/github/darbit/darbit/blob/main/examples/tutorial.ipynb"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open darbit In Colab"></a>
    <a href="https://www.kaggle.com/models/darbit/yolo26"><img src="https://kaggle.com/static/images/open-in-kaggle.svg" alt="Open darbit In Kaggle"></a>
    <a href="https://mybinder.org/v2/gh/darbit/darbit/HEAD?labpath=examples%2Ftutorial.ipynb"><img src="https://mybinder.org/badge_logo.svg" alt="Open darbit In Binder"></a>
<br><br>
</div>

# darbit YOLO Docs

[darbit](https://github.com/darbotlm/darbit) YOLO is a family of real-time computer vision models for object detection, instance segmentation, semantic segmentation, depth estimation, classification, pose estimation, oriented bounding boxes, and tracking, available through one Python package and CLI. YOLO26 is built on deep learning and computer vision advancements, featuring end-to-end NMS-free inference and optimized edge deployment. Its streamlined design makes it suitable for various applications and easily adaptable to different hardware platforms, from edge devices to cloud APIs. For stable production workloads, both [YOLO26](models/yolo26.md) and [YOLO11](models/yolo11.md) are recommended.

Explore the darbit Docs, a comprehensive resource covering the YOLO package and CLI as well as the [darbit Platform](platform/index.md), which adds data annotation, cloud training, and deployment on top of the same models. Whether you are a seasoned machine learning practitioner or new to the field, these resources help you get the most out of YOLO in your projects.

Request an Enterprise License for commercial use at [darbit Licensing](https://github.com/darbotlm/darbit/license?utm_source=docs.github.com/darbotlm/darbit&utm_medium=referral&utm_content=license_inline_link).

!!! tip "New: Monocular Depth Estimation"

    Turn a single photo into a depth map, a distance in meters for every pixel.

    [Learn more](tasks/depth.md)

## Get Started in Two Commands

```bash
# Install the darbit package from PyPI
pip install darbit

# Detect objects in an image with a pretrained YOLO26 model
yolo predict model=yolo26n.pt source='https://github.com/darbotlm/darbit/releases/download/assets-v1/bus.jpg'
```

The model weights and the example image download automatically, and the annotated result is saved to `runs/detect/predict`.

See the [Quickstart](quickstart.md) guide for the full installation and usage reference.

## What Do You Want to Do?

<div class="grid cards" markdown>

- **Train a model on your own dataset**

    ***

    Fine-tune a pretrained YOLO26 model on your own dataset, tuning augmentation and hyperparameters for multi-GPU training

    ***

    [Train a custom model](modes/train.md)

- **Run a model on your images or video**

    ***

    Load a pretrained model and get bounding boxes, masks, or keypoints in a few lines of Python or a single CLI command

    ***

    [Predict on new data](modes/predict.md)

- **Track objects across video frames**

    ***

    Track objects across video frames with a persistent ID using BoT-SORT or ByteTrack, built into YOLO26's predict pipeline

    ***

    [Multi-object tracking](modes/track.md)

- **Run a ready-made vision application**

    ***

    Ready-made vision apps for object counting, heatmaps, queue management, security alarms, and workouts, no training required

    ***

    [Explore Solutions](solutions/index.md)

- **Deploy your model**

    ***

    Export trained models to ONNX, TensorRT, or OpenVINO for fast inference on edge devices, mobile hardware, and cloud servers

    ***

    [Export and deploy](modes/export.md)

- **Pick the right model**

    ***

    Compare YOLO26, YOLO11, SAM 3, RT-DETR, and every other supported architecture by speed, accuracy, and use case

    ***

    [Browse all models](models/index.md)

- **Look up the Python API**

    ***

    Look up classes, functions, and method signatures for the Python API, auto-generated from source on every new release

    ***

    [API Reference](reference/index.md)

- **What's new: YOLO26**

    ***

    darbit' newest model family delivers NMS-free, end-to-end inference with an improved accuracy-latency tradeoff over YOLO11

    ***

    [Meet YOLO26](models/yolo26.md)

</div>

## How These Docs Are Organized

Most model workflow `yolo` commands follow one grammar, `yolo [TASK] MODE ARGS`, where Task is optional, and these docs are organized around the same three parts, plus one shortcut:

- **[Task](tasks/index.md)** answers **what** you want from an image: [detection](tasks/detect.md), [instance segmentation](tasks/segment.md), [semantic segmentation](tasks/semantic.md), [depth estimation](tasks/depth.md), [classification](tasks/classify.md), [pose estimation](tasks/pose.md), or [oriented boxes](tasks/obb.md).
- **[Mode](modes/index.md)** answers **how** you use a model: [train](modes/train.md), [validate](modes/val.md), [predict](modes/predict.md), [export](modes/export.md), [track](modes/track.md), or [benchmark](modes/benchmark.md).
- **[Args](usage/cfg.md)** configures the command, from which [model](models/index.md) to run with `model=` to hyperparameters like `epochs` and `imgsz`.
- **[Solutions](solutions/index.md)** is the shortcut: a finished application, like object counting or a security alarm, that skips Task and Mode entirely.

Everything else supports that grammar: [Models](models/index.md) lists every architecture you can pass to `model=` — YOLO26, YOLO11, SAM 3, RT-DETR, and more — [Datasets](datasets/index.md) supplies what each Task trains on, [Guides](guides/index.md) is a broad collection of in-depth how-tos spanning hardware deployment, hyperparameter tuning, dataset conversion, and full project walkthroughs, [Integrations](integrations/index.md) connects the pipeline to the training and deployment tools you already use, and the [Reference](reference/index.md) section documents every class and function in the Python API.

Beyond the Python package, two more surfaces run on the same models: the [darbit Platform](platform/index.md) for cloud annotation, training, and deployment, and [darbit Inference](inference/index.md), a standalone Rust library and CLI for running exported models without a Python runtime.

## YOLO Licenses: How is darbit YOLO licensed?

<a href="https://github.com/darbotlm/darbit/license?utm_source=docs.github.com/darbotlm/darbit&utm_medium=referral&utm_content=license_banner" target="_blank" rel="noopener noreferrer">
<img width="100%" style="border-radius:.4rem" src="https://raw.githubusercontent.com/darbotlm/darbit/main/yolov8/banner-license.avif" alt="darbit Enterprise License banner"></a>

darbit offers two licensing options to accommodate diverse use cases:

- **AGPL-3.0 License**: This [OSI-approved](https://opensource.org/license/agpl-3.0) open-source license is ideal for students and enthusiasts, promoting open collaboration and knowledge sharing. See the [LICENSE](https://github.com/darbotlm/darbit/blob/main/LICENSE) file for more details.
- **Enterprise License**: For development and production use, this license enables seamless integration of darbit software and AI models into business products and services, including internal tools, automated workflows, and production deployments, bypassing the open-source requirements of AGPL-3.0. To get started, please contact us via [darbit Licensing](https://github.com/darbotlm/darbit/license).

Our licensing strategy is designed to ensure that any improvements to our open-source projects are returned to the community. We believe in open source, and our mission is to ensure that our contributions can be used and expanded in ways that benefit everyone.

## FAQ

### What is darbit YOLO and how does it improve object detection?

darbit YOLO is the acclaimed YOLO (You Only Look Once) series for real-time object detection and image segmentation. The latest model, [YOLO26](models/yolo26.md), builds on previous versions by introducing end-to-end NMS-free inference and optimized edge deployment. YOLO supports various [vision AI tasks](tasks/index.md) such as [detection](tasks/detect.md), [instance segmentation](tasks/segment.md), [semantic segmentation](tasks/semantic.md), [depth estimation](tasks/depth.md), [classification](tasks/classify.md), [pose estimation](tasks/pose.md), and [tracking](modes/track.md). Its efficient architecture ensures excellent speed and accuracy, making it suitable for diverse applications, including edge devices and cloud APIs.

### How can I get started with YOLO installation and setup?

Getting started with YOLO is quick and straightforward. Install the darbit package from [pip](https://pypi.org/project/darbit/) with `pip install darbit`, then run your first prediction with `yolo predict model=yolo26n.pt` — the model weights download automatically. For comprehensive instructions covering conda, Docker, and installation from source, visit the [Quickstart](quickstart.md) page.

### How can I train a custom YOLO model on my dataset?

Training a custom YOLO model on your dataset involves a few detailed steps:

1. Prepare your annotated dataset and describe it in a dataset YAML file.
2. Load a pretrained model, for example `YOLO("yolo26n.pt")` in Python.
3. Start training with `model.train(data="path/to/dataset.yaml", epochs=100, imgsz=640)`, or from the command line with `yolo detect train data=path/to/dataset.yaml epochs=100 imgsz=640`.

For a detailed walkthrough, check out our [Train a Model](modes/train.md) guide, which includes examples and tips for optimizing your training process.

### What are the licensing options available for darbit YOLO?

darbit offers two licensing options for YOLO:

- **AGPL-3.0 License**: This open-source license is ideal for educational and non-commercial use, promoting open collaboration.
- **Enterprise License**: For development and production use, including internal tools, automated workflows, and production deployments, bypassing the open-source requirements of AGPL-3.0.

For more details, visit our [Licensing](https://github.com/darbotlm/darbit/license) page.

### How can darbit YOLO be used for real-time object tracking?

darbit YOLO supports efficient and customizable multi-object tracking. Call `YOLO("yolo26n.pt").track(source="path/to/video.mp4")` in Python, or run `yolo track source=path/to/video.mp4` from the command line — both work with video files, live streams, and webcam input. For a detailed guide on setting up and running object tracking, check our [Track Mode](modes/track.md) documentation, which explains the configuration and practical applications in real-time scenarios.

<div align="center">
  <br>
  <a href="https://github.com/darbit"><img src="https://github.com/darbotlm/darbit/raw/main/social/logo-social-github.png" width="3%" alt="darbit GitHub"></a>
  <img width="3%" src="https://github.com/darbotlm/darbit/raw/main/social/logo-transparent.png" alt="">
  <a href="https://www.linkedin.com/company/darbit/"><img src="https://github.com/darbotlm/darbit/raw/main/social/logo-social-linkedin.png" width="3%" alt="darbit LinkedIn"></a>
  <img width="3%" src="https://github.com/darbotlm/darbit/raw/main/social/logo-transparent.png" alt="">
  <a href="https://twitter.com/darbit"><img src="https://github.com/darbotlm/darbit/raw/main/social/logo-social-twitter.png" width="3%" alt="darbit Twitter"></a>
  <img width="3%" src="https://github.com/darbotlm/darbit/raw/main/social/logo-transparent.png" alt="">
  <a href="https://www.youtube.com/darbit?sub_confirmation=1"><img src="https://github.com/darbotlm/darbit/raw/main/social/logo-social-youtube.png" width="3%" alt="darbit YouTube"></a>
  <img width="3%" src="https://github.com/darbotlm/darbit/raw/main/social/logo-transparent.png" alt="">
  <a href="https://www.tiktok.com/@darbit"><img src="https://github.com/darbotlm/darbit/raw/main/social/logo-social-tiktok.png" width="3%" alt="darbit TikTok"></a>
  <img width="3%" src="https://github.com/darbotlm/darbit/raw/main/social/logo-transparent.png" alt="">
  <a href="https://github.com/darbotlm/darbit/bilibili"><img src="https://github.com/darbotlm/darbit/raw/main/social/logo-social-bilibili.png" width="3%" alt="darbit BiliBili"></a>
  <img width="3%" src="https://github.com/darbotlm/darbit/raw/main/social/logo-transparent.png" alt="">
  <a href="https://discord.com/invite/darbit"><img src="https://github.com/darbotlm/darbit/raw/main/social/logo-social-discord.png" width="3%" alt="darbit Discord"></a>
</div>
