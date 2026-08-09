---
id: architecture
title: Architecture
sidebar_position: 6
description: How the Darbit engine, model families, and configuration system fit together, from the Model facade down to task-specific trainers, validators, and predictors.
keywords: [darbit architecture, engine, model facade, trainer, validator, predictor, task map, nn modules]
---

# Architecture

Darbit is organized in layers so that adding a task or a model family means writing a small, well-defined set of new pieces rather than a parallel copy of the whole package.

```mermaid
graph TD
    A["Model facade<br/>darbit/engine/model.py"] --> B["task_map"]
    B --> C["Trainer"]
    B --> D["Validator"]
    B --> E["Predictor"]
    C --> F["BaseTrainer<br/>darbit/engine/trainer.py"]
    D --> G["BaseValidator<br/>darbit/engine/validator.py"]
    E --> H["BasePredictor<br/>darbit/engine/predictor.py"]
    F --> I["nn.tasks: parse_model"]
    G --> I
    H --> I
    I --> J["nn/modules: layer zoo"]
    H --> K["Results objects"]
    F --> L["Exporter<br/>darbit/engine/exporter.py"]
```

## The Model facade

Every user-facing entry point, whether the `darbit`/`yolo` CLI or the Python API, resolves to `darbit.engine.model.Model`. It exposes five methods — `.train()`, `.val()`, `.predict()`, `.export()`, and `.track()` — and lazily dispatches each call to task-specific components through the model family's `task_map` property. Loading a checkpoint or config also lets `Model` morph into a specialized subclass (for example `YOLOWorld`, `YOLOE`, or `RTDETR`) based on filename conventions, without the caller needing to know which subclass they will get in advance.

## Engine: model-agnostic core

`darbit/engine/` holds every piece of logic that does not depend on which task or model family is running:

- **`BaseTrainer`** drives the training loop: optimizer setup, learning-rate scheduling, checkpointing, and callback dispatch.
- **`BaseValidator`** runs a model against a validation set and computes task-appropriate metrics (mAP, mIoU, accuracy, delta1, and so on).
- **`BasePredictor`** runs inference on images, video, streams, or directories, and wraps outputs into `Results` objects.
- **`Exporter`** converts a trained checkpoint into one of twenty deployment formats (ONNX, TensorRT, OpenVINO, CoreML, TensorFlow variants, LiteRT, and more).
- **`Results`** is the unified output container: boxes, masks, keypoints, oriented boxes, classification probabilities, or depth maps, all exposed through consistent tensor accessors regardless of task.

## Models: family-specific subclasses

`darbit/models/` groups model families — `yolo`, `rtdetr`, `sam`, `fastsam`, `nas` — each of which subclasses the engine components per task. For example, `darbit/models/yolo/detect/{train,val,predict}.py` implements the detection-specific Trainer, Validator, and Predictor for the YOLO family. `YOLO.__init__` inspects the checkpoint or YAML filename and morphs into `YOLOWorld`, `YOLOE`, or `RTDETR` as needed, so `YOLO("yolo26n.pt")` and `YOLO("yolov8-worldv2.pt")` return objects with the same public interface but different internals.

## Neural network layer: building models from YAML

`darbit/nn/` is where model graphs are actually assembled:

- **`tasks.py`** parses a model YAML definition (`parse_model`) into a runnable `nn.Module` graph, wiring up the backbone, neck, and task-specific head.
- **`modules/`** is the layer zoo — every convolution, attention block, and head type referenced by name inside a model YAML.
- **`autobackend.py`** provides a single inference interface across every export format, so a `Predictor` does not need to know whether it is running a native PyTorch checkpoint, an ONNX graph, or a TensorRT engine.

## Configuration: one dict flows everywhere

`darbit/cfg/` centralizes configuration:

- **`default.yaml`** defines every train, val, predict, and export argument. The resulting `overrides` dictionary flows through `get_cfg` into every engine component, which is what makes `key=value` CLI arguments and Python keyword arguments behave identically.
- Model architecture YAMLs (`cfg/models/`), dataset YAMLs (`cfg/datasets/`), and tracker YAMLs (`cfg/trackers/`) describe the graph, the data, and the tracking algorithm respectively, independent of the code that consumes them.
- `cfg/__init__.py` also implements the `darbit`/`yolo` CLI `entrypoint`, argument parsing, and deprecation handling for renamed arguments.

## Data, utilities, solutions, and trackers

- **`darbit/data/`** implements dataset loading and augmentation shared across every task.
- **`darbit/utils/`** holds shared utilities and the lifecycle `callbacks/` system used for integration logging (Weights & Biases, TensorBoard, MLflow).
- **`darbit/solutions/`** contains ready-made vision applications (object counting, heatmaps, similarity search) built on top of the `Model` facade, and is also what the [local platform](./local-platform.md) serves.
- **`darbit/trackers/`** implements BoT-SORT and ByteTrack, the multi-object tracking algorithms used by `track` mode.

## Adding a task or model family

Extending Darbit follows the same pattern used by every existing task:

1. Add a Trainer/Validator/Predictor triplet under `darbit/models/<family>/<task>/`, subclassing the engine base classes.
2. Wire the triplet into that family's `task_map`.
3. Add the corresponding model class in `darbit/nn/tasks.py` if the task needs new head logic.
4. Add a model architecture YAML under `darbit/cfg/models/`.

Because every layer above the family-specific pieces is shared, a new task automatically gains the CLI grammar, configuration overrides, export pipeline, and callback system for free.

Continue to [API](./api.md) for the Python-facing surface of this architecture, or [Local Platform](./local-platform.md) to see how `darbit serve` provides portable local integration.
