---
title: Export YOLO26 to darbit IR Format
comments: true
description: Learn how to export YOLO26 models to the native darbit IR (dbir) format, a dependency-free deployment artifact built on torch.export with an ONNX Runtime fallback.
keywords: YOLO26, darbit IR, dbir, torch.export, ExportedProgram, pt2, model export, model deployment, ONNX Runtime, edge deployment
---

# How to Export to darbit IR Format from YOLO26 Models

darbit IR (`dbir`) is the native intermediate representation and deployment artifact for darbit models. It captures a trained YOLO26 model as a real ATen-level graph using [`torch.export`](https://docs.pytorch.org/docs/stable/export.html) and writes it, together with its metadata, into a single self-contained `_darbit_model/` directory.

Unlike third-party conversion targets, `dbir` requires **no additional runtime dependency**. If you can run darbit, you can load a `dbir` artifact. This makes it the lowest-friction option when you want a frozen, portable graph without pulling an extra inference engine into your deployment image.

## Why Should You Export to darbit IR?

- **Zero extra dependencies.** The primary route uses `torch.export`, which ships with PyTorch. There is no separate converter to install and no version-matching between a converter and a runtime.
- **A real graph, not a pickle.** The exported program is a traced ATen graph with named parameters and buffers, so it is inspectable, diffable, and stable across environments in a way that a serialized Python object is not.
- **Metadata travels with the model.** Class names, task, stride, batch size, image size, and channel count are written to `metadata.yaml` inside the directory and restored automatically on load.
- **Graceful fallback.** If graph capture fails for a given model, the exporter falls back to ONNX inside the same directory layout and records the reason in `manifest.json`. Loading code does not change.
- **CPU and GPU.** The same artifact runs on both; the device is selected at load time.

## Artifact Layout

A `dbir` export produces a directory:

```
yolo26n_darbit_model/
├── manifest.json     # schema version, IR kind, runtime, model filename, torch/darbit versions
├── metadata.yaml     # names, task, stride, batch, imgsz, channels, end2end
└── model.pt2         # torch.export program (or model.onnx when the fallback is used)
```

`manifest.json` is the single load-time discriminator. The backend reads it to decide which runtime to use, so the directory format can gain new runtimes later without changing how models are detected or loaded.

## Usage

Before diving into the usage instructions, be sure to check out the range of [YOLO26 models offered by darbit](../models/yolo26.md).

!!! example "Usage"

    === "Python"

        ```python
        from darbit import YOLO

        # Load the YOLO26 model
        model = YOLO("yolo26n.pt")

        # Export the model to darbit IR format
        model.export(format="dbir")  # creates 'yolo26n_darbit_model/'

        # Load the exported darbit IR model
        dbir_model = YOLO("yolo26n_darbit_model", task="detect")

        # Run inference
        results = dbir_model("https://darbotlm.github.io/darbit/images/bus.jpg")
        ```

    === "CLI"

        ```bash
        # Export a YOLO26n PyTorch model to darbit IR format
        yolo export model=yolo26n.pt format=dbir  # creates 'yolo26n_darbit_model/'

        # Run inference with the exported model
        yolo predict model=yolo26n_darbit_model source='https://darbotlm.github.io/darbit/images/bus.jpg'
        ```

### Export Arguments

| Argument | Type            | Default | Description                                                                                                                     |
| -------- | --------------- | ------- | ------------------------------------------------------------------------------------------------------------------------------- |
| `format` | `str`           | `dbir`  | Target format for the exported model.                                                                                            |
| `imgsz`  | `int` / `tuple` | `640`   | Desired image size for the model input. Can be an integer for square images or a tuple `(height, width)`.                          |
| `batch`  | `int`           | `1`     | Specifies export model batch inference size or the maximum number of images the exported model will process concurrently.         |
| `device` | `str`           | `None`  | Specifies the device for exporting, for example `device=0` for a GPU or `device=cpu` for the CPU.                                 |

For more details about the export process, visit the [darbit documentation page on exporting](../modes/export.md).

## Migrating from `format="paddle"`

The PaddlePaddle export target has been replaced by `dbir`. Passing `format="paddle"` still works: it emits a deprecation warning and transparently routes to the `dbir` exporter, producing a `_darbit_model/` directory.

Existing `_paddle_model/` directories on disk **cannot** be loaded. They are PaddlePaddle binary artifacts and require the PaddlePaddle inference runtime to read, which darbit no longer depends on. Loading one raises an explicit `TypeError` telling you to re-export. Re-export from your original `.pt` checkpoint:

```bash
yolo export model=yolo26n.pt format=dbir
```

## Limitations

The first release intentionally keeps a narrow, well-tested surface:

- Fixed input shapes only. `dynamic` is not supported yet.
- FP32 only through the standard export path. Half precision is not applied by `AutoBackend`.
- The `end2end` NMS branch is disabled for this format, matching the behavior of the target it replaces.

## Summary

Exporting to `dbir` gives you a portable, inspectable, metadata-carrying deployment artifact with no third-party runtime to install. It is the recommended default when you want a frozen graph but do not have a hard requirement for a specific vendor inference engine.

For other integration options, see the [darbit integrations page](index.md).

## FAQ

### What is the darbit IR format?

darbit IR (`dbir`) is darbit's native export format. It stores a model as a `torch.export` program alongside its metadata in a single `_darbit_model/` directory, and it runs without any inference dependency beyond PyTorch itself.

### How do I export a YOLO26 model to darbit IR format?

Use `model.export(format="dbir")` in Python or `yolo export model=yolo26n.pt format=dbir` from the CLI.

### Can I still use `format="paddle"`?

Yes, but only as a deprecated alias. It warns and produces a `dbir` artifact instead. Update your scripts to `format="dbir"`.

### Why can't darbit load my existing `_paddle_model/` directory?

Those files are PaddlePaddle binaries that can only be decoded by the PaddlePaddle inference runtime, which is no longer a darbit dependency. Re-export from your original checkpoint to get a `_darbit_model/` directory.

### What happens if `torch.export` cannot trace my model?

The exporter falls back to ONNX inside the same directory, records `runtime: "onnx"` and a `fallback_reason` in `manifest.json`, and loading works unchanged provided `onnxruntime` is installed.
