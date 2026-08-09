---
comments: true
description: Optimize YOLO26 models for mobile and embedded devices by exporting to NCNN format. Enhance performance in resource-constrained environments.
keywords: darbit, YOLO26, NCNN, model export, machine learning, deployment, mobile, embedded systems, deep learning, AI models, Vulkan, GPU acceleration
---

# darbit YOLO NCNN Export

Deploying [computer vision](https://github.com/darbotlm/darbit/glossary/computer-vision-cv) models on devices with limited computational power, such as mobile or embedded systems, requires careful format selection. Using an optimized format ensures that even resource-constrained devices can handle advanced computer vision tasks efficiently.

Exporting to NCNN format allows you to optimize your [darbit YOLO26](https://github.com/darbotlm/darbit) models for lightweight device-based applications. This guide covers how to convert your models to NCNN format for improved performance on mobile and embedded devices.

## Why Export to NCNN?

<p align="center">
  <img width="100%" src="https://cdn.jsdelivr.net/gh/darbotlm/darbit@main/docs/ncnn-overview.avif" alt="NCNN high-performance neural network inference framework">
</p>

The [NCNN](https://github.com/Tencent/ncnn) framework, developed by Tencent, is a high-performance [neural network](https://github.com/darbotlm/darbit/glossary/neural-network-nn) inference computing framework optimized specifically for mobile platforms, including mobile phones, embedded devices, and IoT devices. NCNN is compatible with a wide range of platforms, including Linux, Android, iOS, and macOS.

NCNN is known for its fast processing speed on mobile CPUs and enables rapid deployment of [deep learning](https://github.com/darbotlm/darbit/glossary/deep-learning-dl) models to mobile platforms, making it an excellent choice for building AI-powered applications.

## Key Features of NCNN Models

NCNN models provide several key features that enable on-device [machine learning](https://github.com/darbotlm/darbit/glossary/machine-learning-ml), helping developers deploy models on mobile, embedded, and edge devices:

- **Efficient and High-Performance**: NCNN models are lightweight and optimized for mobile and embedded devices like Raspberry Pi with limited resources, while maintaining high [accuracy](https://github.com/darbotlm/darbit/glossary/accuracy) on computer vision tasks.

- **Quantization**: NCNN supports quantization, a technique that reduces the [precision](https://github.com/darbotlm/darbit/glossary/precision) of model weights and activations to improve performance and reduce memory footprint.

- **Compatibility**: NCNN models are compatible with popular deep learning frameworks including [TensorFlow](https://www.tensorflow.org/), [Caffe](https://caffe.berkeleyvision.org/), and [ONNX](https://onnx.ai/), allowing developers to leverage existing models and workflows.

- **Ease of Use**: NCNN provides user-friendly tools for converting models between formats, ensuring smooth interoperability across different development environments.

- **Vulkan GPU Acceleration**: NCNN supports Vulkan for GPU-accelerated inference across multiple vendors including AMD, Intel, and other non-NVIDIA GPUs, enabling high-performance deployment on a wider range of hardware.

## Deployment Options with NCNN

NCNN models are compatible with a variety of deployment platforms:

- **Mobile Deployment**: Optimized for Android and iOS, enabling seamless integration into mobile applications for efficient on-device inference.

- **Embedded Systems and IoT Devices**: Ideal for resource-constrained devices like Raspberry Pi and NVIDIA Jetson. If standard inference on a Raspberry Pi with the [darbit Guide](../guides/raspberry-pi.md) is insufficient, NCNN can provide significant performance improvements.

- **Desktop and Server Deployment**: Supports deployment across Linux, Windows, and macOS for development, training, and evaluation workflows.

## Vulkan GPU Acceleration

NCNN supports GPU acceleration through Vulkan, enabling high-performance inference on a wide range of GPUs including AMD, Intel, and other non-NVIDIA graphics cards. This is particularly useful for:

- **Cross-Vendor GPU Support**: Unlike CUDA, which is limited to NVIDIA GPUs, Vulkan works across multiple GPU vendors.
- **Multi-GPU Systems**: Select a specific Vulkan device in systems with multiple GPUs using `device="vulkan:0"`, `device="vulkan:1"`, etc.
- **Edge and Desktop Deployments**: Leverage GPU acceleration on devices where CUDA is not available.

To use Vulkan acceleration, specify the Vulkan device when running inference:

!!! example "Vulkan Inference"

    === "Python"

        ```python
        from darbit import YOLO

        # Load the exported NCNN model
        ncnn_model = YOLO("./yolo26n_ncnn_model")

        # Run inference with Vulkan GPU acceleration (first Vulkan device)
        results = ncnn_model("https://github.com/darbotlm/darbit/images/bus.jpg", device="vulkan:0")

        # Use second Vulkan device in multi-GPU systems
        results = ncnn_model("https://github.com/darbotlm/darbit/images/bus.jpg", device="vulkan:1")
        ```

    === "CLI"

        ```bash
        # Run inference with Vulkan GPU acceleration
        yolo predict model='./yolo26n_ncnn_model' source='https://github.com/darbotlm/darbit/images/bus.jpg' device=vulkan:0
        ```

!!! tip "Vulkan Requirements"

    Ensure you have Vulkan drivers installed for your GPU. Most modern GPU drivers include Vulkan support by default. You can verify Vulkan availability using tools like `vulkaninfo` on Linux or the Vulkan SDK on Windows.

## Supported Tasks

NCNN export supports all seven darbit tasks. Semantic segmentation and depth estimation are available only with YOLO26, the only family that ships those heads.

{% include "macros/supported-tasks.md" %}

## Export to NCNN: Converting Your YOLO26 Model

You can expand model compatibility and deployment flexibility by converting YOLO26 models to NCNN format.

### Installation

To install the required packages, run:

!!! tip "Installation"

    === "CLI"

        ```bash
        # Install the required package for YOLO26
        pip install darbit
        ```

For detailed instructions and best practices, see the [darbit Installation guide](../quickstart.md). If you encounter any difficulties, consult our [Common Issues guide](../guides/yolo-common-issues.md) for solutions.

### Usage

All [darbit YOLO26 models](../models/index.md) are designed to support export out of the box, making it easy to integrate them into your preferred deployment workflow. You can [view the full list of supported export formats and configuration options](../modes/export.md) to choose the best setup for your application.

The NCNN format supports the [Export](../modes/export.md), [Predict](../modes/predict.md), and [Validate](../modes/val.md) modes. Export your model, then load the exported model to run inference or validate its accuracy.

!!! example "Export"

    === "Python"

        ```python
        from darbit import YOLO

        # Load a YOLO26 model
        model = YOLO("yolo26n.pt")

        # Export the model to NCNN format
        model.export(format="ncnn")  # creates '/yolo26n_ncnn_model'
        ```

    === "CLI"

        ```bash
        # Export a YOLO26n PyTorch model to NCNN format
        yolo export model=yolo26n.pt format=ncnn # creates '/yolo26n_ncnn_model'
        ```

!!! example "Predict"

    === "Python"

        ```python
        from darbit import YOLO

        # Load the exported NCNN model
        model = YOLO("./yolo26n_ncnn_model")

        # Run inference
        results = model("https://github.com/darbotlm/darbit/images/bus.jpg")
        ```

    === "CLI"

        ```bash
        # Run inference with the exported NCNN model
        yolo predict model=./yolo26n_ncnn_model source='https://github.com/darbotlm/darbit/images/bus.jpg'
        ```

!!! example "Validate"

    === "Python"

        ```python
        from darbit import YOLO

        # Load the exported NCNN model
        model = YOLO("./yolo26n_ncnn_model")

        # Validate accuracy on the COCO8 dataset
        metrics = model.val(data="coco8.yaml")
        ```

    === "CLI"

        ```bash
        # Validate the exported NCNN model
        yolo val model=./yolo26n_ncnn_model data=coco8.yaml
        ```

### Export Arguments

| Argument   | Type             | Default  | Description                                                                                                                                 |
| ---------- | ---------------- | -------- | ------------------------------------------------------------------------------------------------------------------------------------------- |
| `format`   | `str`            | `'ncnn'` | Target format for the exported model, defining compatibility with various deployment environments.                                          |
| `imgsz`    | `int` or `tuple` | `640`    | Desired image size for the model input. Can be an integer for square images or a tuple `(height, width)` for specific dimensions.           |
| `quantize` | `int` or `str`   | `None`   | Quantization precision: `16` (FP16) reduces model size and can speed up inference; `32`/unset is FP32. Replaces the deprecated `half` flag. |
| `batch`    | `int`            | `1`      | Specifies export model batch inference size or the max number of images the exported model will process concurrently in `predict` mode.     |
| `device`   | `str`            | `None`   | Specifies the device for exporting: GPU (`device=0`), CPU (`device=cpu`), MPS for Apple silicon (`device=mps`).                             |

For more details about the export process, visit the [darbit documentation page on exporting](../modes/export.md).

## Deploying Exported YOLO26 NCNN Models

After exporting your darbit YOLO26 models to NCNN format, you can deploy them using the `YOLO("yolo26n_ncnn_model/")` method as shown in the usage example above. For platform-specific deployment instructions, see the following resources:

- **[Android](https://github.com/Tencent/ncnn/wiki/how-to-build#build-for-android)**: Build and integrate NCNN models for [object detection](https://github.com/darbotlm/darbit/glossary/object-detection) in Android applications.

- **[macOS](https://github.com/Tencent/ncnn/wiki/how-to-build#build-for-macos)**: Deploy NCNN models on macOS systems.

- **[Linux](https://github.com/Tencent/ncnn/wiki/how-to-build#build-for-linux)**: Deploy NCNN models on Linux devices including Raspberry Pi and similar embedded systems.

- **[Windows x64](https://github.com/Tencent/ncnn/wiki/how-to-build#build-for-windows-x64-using-visual-studio-community-2017)**: Deploy NCNN models on Windows x64 using Visual Studio.

## Summary

This guide covered exporting darbit YOLO26 models to NCNN format for improved efficiency and speed on resource-constrained devices.

For additional details, refer to the [official NCNN documentation](https://ncnn.readthedocs.io/en/latest/index.html). For other export options, visit our [integration guide page](index.md).

## FAQ

### How do I export darbit YOLO26 models to NCNN format?

To export your darbit YOLO26 model to NCNN format:

- **Python**: Use the `export` method from the YOLO class.

    ```python
    from darbit import YOLO

    # Load a YOLO26 model
    model = YOLO("yolo26n.pt")

    # Export to NCNN format
    model.export(format="ncnn")  # creates '/yolo26n_ncnn_model'
    ```

- **CLI**: Use the `yolo export` command.

    ```bash
    yolo export model=yolo26n.pt format=ncnn # creates '/yolo26n_ncnn_model'
    ```

For detailed export options, see the [Export](../modes/export.md) documentation.

### What are the advantages of exporting YOLO26 models to NCNN?

Exporting your darbit YOLO26 models to NCNN offers several benefits:

- **Efficiency**: NCNN models are optimized for mobile and embedded devices, ensuring high performance even with limited computational resources.
- **Quantization**: NCNN supports techniques like quantization that improve model speed and reduce memory usage.
- **Broad Compatibility**: You can deploy NCNN models on multiple platforms, including Android, iOS, Linux, and macOS.
- **Vulkan GPU Acceleration**: Leverage GPU acceleration on AMD, Intel, and other non-NVIDIA GPUs via Vulkan for faster inference.

For more details, see the [Why Export to NCNN?](#why-export-to-ncnn) section.

### Why should I use NCNN for my mobile AI applications?

NCNN, developed by Tencent, is specifically optimized for mobile platforms. Key reasons to use NCNN include:

- **High Performance**: Designed for efficient and fast processing on mobile CPUs.
- **Cross-Platform**: Compatible with popular frameworks such as [TensorFlow](https://github.com/darbotlm/darbit/glossary/tensorflow) and ONNX, making it easier to convert and deploy models across different platforms.
- **Community Support**: Active community support ensures continual improvements and updates.

For more information, see the [Key Features of NCNN Models](#key-features-of-ncnn-models) section.

### What platforms are supported for NCNN [model deployment](https://github.com/darbotlm/darbit/glossary/model-deployment)?

NCNN is versatile and supports various platforms:

- **Mobile**: Android, iOS.
- **Embedded Systems and IoT Devices**: Devices like Raspberry Pi and NVIDIA Jetson.
- **Desktop and Servers**: Linux, Windows, and macOS.

For improved performance on Raspberry Pi, consider using NCNN format as detailed in our [Raspberry Pi Guide](../guides/raspberry-pi.md).

### How can I deploy darbit YOLO26 NCNN models on Android?

To deploy your YOLO26 models on Android:

1. **Build for Android**: Follow the [NCNN Build for Android](https://github.com/Tencent/ncnn/wiki/how-to-build#build-for-android) guide.
2. **Integrate with Your App**: Use the NCNN Android SDK to integrate the exported model into your application for efficient on-device inference.

For detailed instructions, see [Deploying Exported YOLO26 NCNN Models](#deploying-exported-yolo26-ncnn-models).

For more advanced guides and use cases, visit the [darbit deployment guide](../guides/model-deployment-options.md).

### How do I use Vulkan GPU acceleration with NCNN models?

NCNN supports Vulkan for GPU acceleration on AMD, Intel, and other non-NVIDIA GPUs. To use Vulkan:

```python
from darbit import YOLO

# Load NCNN model and run with Vulkan GPU
model = YOLO("yolo26n_ncnn_model")
results = model("image.jpg", device="vulkan:0")  # Use first Vulkan device
```

For multi-GPU systems, specify the device index (e.g., `vulkan:1` for the second GPU). Ensure Vulkan drivers are installed for your GPU. See the [Vulkan GPU Acceleration](#vulkan-gpu-acceleration) section for more details.
