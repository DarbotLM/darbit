<a href="https://github.com/darbotlm/darbit/" target="_blank"><img src="https://raw.githubusercontent.com/darbotlm/darbit/main/logo/darbit_Logotype_Original.svg" width="320" alt="darbit logo"></a>

# darbit Model Configurations

Welcome to the [darbit](https://github.com/darbotlm/darbit/) models configuration directory. This folder contains a collection of model configuration files (`*.yaml`) that define darbit YOLO model architectures. These configurations are used across common [computer vision](https://github.com/darbotlm/darbit/glossary/computer-vision-cv) tasks such as [object detection](https://darbotlm.github.io/darbit/tasks/detect), [image segmentation](https://darbotlm.github.io/darbit/tasks/segment), pose estimation, oriented bounding boxes (OBB), and image classification.

Configurations are designed to run efficiently on a range of hardware, from standard [CPUs](https://en.wikipedia.org/wiki/Central_processing_unit) to modern [GPUs](https://github.com/darbotlm/darbit/glossary/gpu-graphics-processing-unit). Pick a base model that matches your constraints (latency, memory, and accuracy), then customize it as needed.

To get started, choose a `*.yaml` file (see the [YAML format](https://github.com/darbotlm/darbit/glossary/yaml)) and use it to [train](https://darbotlm.github.io/darbit/modes/train) or export your model. For more details, see the darbit [Documentation](https://darbotlm.github.io/darbit/) or open a question on [GitHub Issues](https://github.com/darbotlm/darbit/issues).

## Usage

Model configuration files (`*.yaml`) can be used directly from the [Command Line Interface (CLI)](https://darbotlm.github.io/darbit/usage/cli) via the `yolo` command:

```bash
# Train a YOLO26n detection model using the coco8 dataset for 100 epochs
yolo task=detect mode=train model=yolo26n.yaml data=coco8.yaml epochs=100 imgsz=640
```

The same YAML files can be used from [Python](https://www.python.org/), with the same [configuration arguments](https://darbotlm.github.io/darbit/usage/cfg) as in the CLI:

```python
from darbit import YOLO

# Initialize a YOLO26n model from a YAML configuration file
# This creates a model architecture without loading pre-trained weights
model = YOLO("yolo26n.yaml")

# Alternatively, load a pre-trained YOLO26n model directly
# This loads both the architecture and the weights trained on COCO
# model = YOLO("yolo26n.pt")

# Display model information (architecture, layers, parameters, etc.)
model.info()

# Train the model using the COCO8 dataset (a small subset of COCO) for 100 epochs
results = model.train(data="coco8.yaml", epochs=100, imgsz=640)

# Run inference with the trained model on an image
results = model("path/to/image.jpg")
```

## Pre-trained Model Architectures

darbit supports a variety of model architectures. Visit the [darbit Models](https://darbotlm.github.io/darbit/models) documentation page for details and usage examples, including:

- [YOLO26](https://darbotlm.github.io/darbit/models/yolo26)
- [YOLO12](https://darbotlm.github.io/darbit/models/yolo12)
- [YOLO11](https://darbotlm.github.io/darbit/models/yolo11)
- [YOLOv10](https://darbotlm.github.io/darbit/models/yolov10)
- [YOLOv9](https://darbotlm.github.io/darbit/models/yolov9)
- [YOLOv8](https://darbotlm.github.io/darbit/models/yolov8)
- [YOLOv5](https://darbotlm.github.io/darbit/models/yolov5)
- [And more...](https://darbotlm.github.io/darbit/models)

You can easily use any of these models by loading their configuration files (`.yaml`) or their [pre-trained](https://docs.pytorch.org/tutorials/beginner/transfer_learning_tutorial.html) checkpoints (`.pt`).

## Contribute New Models

Have you developed a novel YOLO variant, experimented with a unique architecture, or achieved state-of-the-art results through specific tuning? We encourage you to share your innovations with the community by contributing to our Models section! Contributions like new model configurations, architectural improvements, or performance optimizations are highly valuable and help enrich the darbit ecosystem.

Sharing your work here allows others to benefit from your insights and expands the range of available model choices. It's an excellent way to showcase your expertise and make the darbit YOLO platform even more versatile and powerful.

To contribute, review the [Contributing Guide](https://darbotlm.github.io/darbit/help/contributing) for instructions on submitting a [Pull Request (PR)](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-pull-requests).

Thank you for helping improve the darbit model zoo.
