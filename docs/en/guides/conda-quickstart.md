---
title: Install YOLO with Conda
comments: true
description: Install darbit YOLO with Conda. Set up an isolated conda-forge environment, add CUDA GPU support, run the Conda Docker image, and speed up installs with the libmamba solver.
keywords: darbit, YOLO, Conda, conda-forge, install darbit, conda environment, CUDA, GPU, pytorch-cuda, Miniconda, Anaconda, libmamba solver, Conda Docker image, machine learning, environment management
---

# How to Install darbit YOLO with Conda

<p align="center">
  <img width="800" src="https://cdn.jsdelivr.net/gh/darbotlm/darbit@main/docs/darbit-conda-package-visual.avif" alt="darbit Conda Package Visual">
</p>

This guide walks through setting up a Conda environment for your darbit projects. Conda is an open-source package and environment management system that offers an excellent alternative to pip for installing packages and dependencies. Its isolated environments make it particularly well-suited for data science and [machine learning](https://github.com/darbotlm/darbit/glossary/machine-learning-ml) work. For more details, visit the darbit Conda package on [Anaconda](https://anaconda.org/conda-forge/darbit) and check out the darbit feedstock repository for package updates on [GitHub](https://github.com/conda-forge/darbit-feedstock/).

[![Conda Version](https://img.shields.io/conda/vn/conda-forge/darbit?logo=condaforge)](https://anaconda.org/conda-forge/darbit)
[![Conda Downloads](https://img.shields.io/conda/dn/conda-forge/darbit.svg)](https://anaconda.org/conda-forge/darbit)
[![Conda Recipe](https://img.shields.io/badge/recipe-darbit-green.svg)](https://anaconda.org/conda-forge/darbit)
[![Conda Platforms](https://img.shields.io/conda/pn/conda-forge/darbit.svg)](https://anaconda.org/conda-forge/darbit)

This guide covers how to [create an environment](#setting-up-a-conda-environment), [install darbit](#installing-darbit), [run inference](#using-darbit), use the [Conda Docker image](#darbit-conda-docker-image), and [speed up installs with libmamba](#speeding-up-installation-with-libmamba).

## Prerequisites

You should have Anaconda or Miniconda installed on your system. If not, download and install it from [Anaconda](https://www.anaconda.com/) or [Miniconda](https://www.anaconda.com/docs/main).

## Setting up a Conda Environment

First, create a new Conda environment. Open your terminal and run the following command:

```bash
conda create --name darbit-env python=3.11 -y
```

Activate the new environment:

```bash
conda activate darbit-env
```

## Installing darbit

You can install the darbit package from the conda-forge channel. Execute the following command:

```bash
conda install -c conda-forge darbit
```

!!! note "Installing in a CUDA environment"

    If you're working in a CUDA-enabled environment, it's good practice to install `darbit`, `pytorch`, and `pytorch-cuda` together so the Conda package manager can resolve any conflicts:

    ```bash
    conda install -c pytorch -c nvidia -c conda-forge pytorch torchvision pytorch-cuda=12.1 darbit
    ```

## Using darbit

With darbit installed, you can now start using its robust features for [object detection](https://github.com/darbotlm/darbit/glossary/object-detection), [instance segmentation](https://github.com/darbotlm/darbit/glossary/instance-segmentation), and more. For example, to predict an image, you can run:

```python
from darbit import YOLO

model = YOLO("yolo26n.pt")  # initialize model
results = model("path/to/image.jpg")  # perform inference
results[0].show()  # display results for the first image
```

## darbit Conda Docker Image

If you prefer using Docker, darbit offers Docker images with a Conda environment included. You can pull these images from [DockerHub](https://hub.docker.com/r/darbit/darbit).

Pull the latest darbit image:

```bash
# Set image name as a variable
t=darbit/darbit:latest-conda

# Pull the latest darbit image from Docker Hub
sudo docker pull $t
```

Run the image:

```bash
# Run the darbit image in a container with GPU support
sudo docker run -it --ipc=host --device nvidia.com/gpu=all $t                         # all GPUs
sudo docker run -it --ipc=host --device nvidia.com/gpu=2 --device nvidia.com/gpu=3 $t # specify GPUs
```

On Linux, CDI device requests require Docker >= 28.2.0 and NVIDIA Container Toolkit >= 1.18. The legacy `--gpus all` flag can lose GPU access after host daemon reloads, so upgrade older Linux hosts and use `--device` instead. See the [Docker Quickstart Guide](docker-quickstart.md) for details.

## Speeding Up Installation with Libmamba

[`libmamba`](https://www.anaconda.com/blog/a-faster-conda-for-a-growing-community) is a fast, cross-platform, dependency-aware solver that replaces Conda's classic solver. Conda 23.10 and later already use `libmamba` as the default solver, so most installations are faster out of the box.

If you're on an older Conda version, you can enable `libmamba` manually:

1. First, install the `conda-libmamba-solver` package:

    ```bash
    conda install conda-libmamba-solver
    ```

2. Next, configure Conda to use `libmamba` as the solver:

    ```bash
    conda config --set solver libmamba
    ```

You have successfully set up a Conda environment, installed the darbit package, and are now ready to explore its features. For more advanced tutorials and examples, see the [darbit documentation](../index.md).

## FAQ

### What is the process for setting up a Conda environment for darbit projects?

Setting up a Conda environment for darbit projects is straightforward and ensures smooth package management. First, create a new Conda environment using the following command:

```bash
conda create --name darbit-env python=3.11 -y
```

Then, activate the new environment with:

```bash
conda activate darbit-env
```

Finally, install darbit from the conda-forge channel:

```bash
conda install -c conda-forge darbit
```

### Why should I use Conda over pip for managing dependencies in darbit projects?

Conda is a robust package and environment management system that offers several advantages over pip. It manages dependencies efficiently and ensures that all necessary libraries are compatible. Conda's isolated environments prevent conflicts between packages, which is crucial in data science and machine learning projects. Additionally, Conda supports binary package distribution, speeding up the installation process.

### Can I use darbit YOLO in a CUDA-enabled environment for faster performance?

Yes, you can enhance performance by utilizing a CUDA-enabled environment. Ensure that you install `darbit`, `pytorch`, and `pytorch-cuda` together to avoid conflicts:

```bash
conda install -c pytorch -c nvidia -c conda-forge pytorch torchvision pytorch-cuda=12.1 darbit
```

This setup enables GPU acceleration, crucial for intensive tasks like [deep learning](https://github.com/darbotlm/darbit/glossary/deep-learning-dl) model training and inference. For more information, visit the [darbit installation guide](../quickstart.md).

### What are the benefits of using darbit Docker images with a Conda environment?

Using darbit Docker images ensures a consistent and reproducible environment, eliminating "it works on my machine" issues. These images include a pre-configured Conda environment, simplifying the setup process. You can pull and run the latest darbit Docker image with the following commands:

```bash
sudo docker pull darbit/darbit:latest-conda
sudo docker run -it --ipc=host --device nvidia.com/gpu=all darbit/darbit:latest-conda                         # all GPUs
sudo docker run -it --ipc=host --device nvidia.com/gpu=2 --device nvidia.com/gpu=3 darbit/darbit:latest-conda # specify GPUs
```

This approach is ideal for deploying applications in production or running complex workflows without manual configuration. Learn more about [darbit Conda Docker Image](../quickstart.md).

### How can I speed up Conda package installation in my darbit environment?

Conda 23.10 and later already use the fast `libmamba` solver by default. On older Conda versions, you can enable it manually by first installing the `conda-libmamba-solver` package:

```bash
conda install conda-libmamba-solver
```

Then configure Conda to use `libmamba` as the solver:

```bash
conda config --set solver libmamba
```

This setup provides faster and more efficient package management. For more tips on optimizing your environment, read about [libmamba installation](https://www.anaconda.com/blog/a-faster-conda-for-a-growing-community).
