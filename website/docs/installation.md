---
id: installation
title: Installation
sidebar_position: 2
description: Install Darbit with pip, conda, Docker, or from source, and verify a Python greater than or equal to 3.8 and PyTorch greater than or equal to 1.8 environment.
keywords: [darbit installation, pip install darbit, conda, docker, python, pytorch, source install]
---

# Installation

Darbit targets **Python 3.8+** and **PyTorch 1.8+**, and runs on Linux, macOS, and Windows. Choose the installation method that matches your workflow.

## Install with pip (recommended)

```bash
pip install darbit
```

This pulls in all required dependencies, including PyTorch, torchvision, OpenCV, Pillow, PyYAML, and NumPy. If you already manage PyTorch separately (for example, to pin a specific CUDA build), install PyTorch first following the [official PyTorch instructions](https://pytorch.org/get-started/locally/), then `pip install darbit`.

### Optional extras

Darbit uses extras to keep the base install lean. Add the ones you need:

```bash
# Export to ONNX, OpenVINO, and other lightweight formats
pip install "darbit[export-base]"

# TensorFlow-family export targets (SavedModel, TFLite, TF.js, Edge TPU)
pip install "darbit[export-tensorflow]"

# CoreML export for Apple platforms
pip install "darbit[export-coreml]"

# Ready-made vision apps (object counting, heatmaps, similarity search, and more)
pip install "darbit[solutions]"

# Everything needed for local development, linting, and running the test suite
pip install "darbit[dev]"
```

Combine extras with commas, for example `pip install "darbit[export-base,solutions]"`.

## Install with conda

```bash
conda install -c conda-forge darbit
```

Conda resolves the full dependency chain, including CUDA-enabled PyTorch builds, without requiring a separate CUDA/cuDNN installation step.

## Install with Docker

Docker images bundle Darbit with the correct CUDA, cuDNN, and PyTorch versions preinstalled, avoiding local environment setup entirely.

```bash
# Pull the latest image
docker pull darbit/darbit:latest

# Run with GPU support (requires the NVIDIA Container Toolkit)
docker run -it --ipc=host --gpus all darbit/darbit:latest
```

Image variants exist for CPU-only, ARM64, and Jetson deployments — see the `docker/` directory in the repository for each Dockerfile.

## Install from source

Use a source install to track the latest changes, contribute a fix, or add a new model family.

```bash
git clone https://github.com/darbotlm/darbit.git
cd darbit
pip install -e ".[dev]"
```

The editable install (`-e`) links the package to your working copy, so local edits take effect immediately without reinstalling. Test extras (`export-base`, `solutions`) are required for the full test suite:

```bash
pip install -e ".[dev,export-base,solutions]"
```

## Verify your installation

```bash
darbit checks
```

This prints your Python version, PyTorch version, CUDA availability, and Darbit version, and flags any missing or mismatched dependencies. Then run the fastest end-to-end smoke test:

```bash
darbit predict model=yolo26n.pt
```

This downloads the `yolo26n.pt` checkpoint and a sample image automatically, runs detection, and writes the annotated output to `runs/detect/predict`. If that command completes without errors, your installation is ready.

## Platform notes

- **Windows CPU users**: PyTorch 2.4.0 has a known issue on Windows CPU builds; Darbit pins around it automatically, but if you manage PyTorch yourself avoid that exact version.
- **Apple Silicon**: PyTorch's `mps` backend is supported for inference and training; pass `device=mps` to any command.
- **GPU servers**: pass `device=0` (or a list like `device=0,1,2,3`) to any train, val, predict, or export command to target specific CUDA devices.

Continue with the [CLI reference](./cli.md) to run your first task, or jump to [Vision Tasks](./vision-tasks.md) to pick the right task for your project.
