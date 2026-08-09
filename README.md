# Darbit

**Detection Analysis Reasoning Bounded Interpolation Transformer**

Darbit is a native vision, OCR, training, inference, export, tracking, and portable platform toolkit. Its vision
implementation is a complete namespace refactor of the Ultralytics codebase and does not require the `ultralytics`
Python package.

- Source: <https://github.com/darbotlm/darbit>
- Documentation: <https://darbotlm.github.io/darbit/>
- Issues: <https://github.com/darbotlm/darbit/issues>
- Discussions: <https://github.com/darbotlm/darbit/discussions>

## First-source installation

Darbit targets Python 3.14 and PyTorch 2.9 or newer. Build and install everything from the local checkout:

```powershell
git clone https://github.com/darbotlm/darbit
cd darbit
.\setup.ps1 -Dev -Test -Docs
```

For a manual installation:

```powershell
py -3.14 -m pip install --editable ".[dev]"
py -3.14 -m build
```

## Portable platform

Start the local Darbit platform:

```powershell
py -3.14 -m darbit serve
```

The service binds to `127.0.0.1:8765`. It provides the local interface, health and settings APIs, event ingestion,
model artifact uploads, and persistent storage under `~/.darbit/platform`. Set `DARBIT_PLATFORM_URL` only when
explicitly connecting to another Darbit host.

## Vision

```python
from darbit import YOLO

model = YOLO("yolo26n.yaml")
results = model("darbit/assets/bus.jpg")
```

Darbit supports detection, instance segmentation, semantic segmentation, depth estimation, classification, pose,
oriented boxes, tracking, training, validation, prediction, benchmarking, and export.

## OCR

Darbit includes an English-first native OCR foundation under `darbit.ocr`. It does not import PaddleOCR,
PaddlePaddle, or X2Paddle. The OCR roadmap expands this foundation with trained Darbit text detection and recognition
weights, document layout analysis, tables, evaluation datasets, and export coverage.

## Native export

The Darbit IR (`dbir`) format replaces the PaddlePaddle/X2Paddle integration with a Darbit-owned directory artifact
backed by `torch.export`. Existing `format="paddle"` callers receive a migration warning and are redirected to DBIR;
legacy Paddle binary directories require re-exporting from their source checkpoint.

## Markdown ingestion

The `darbit-markdown-plugin` command converts supported documents to Markdown through Microsoft MarkItDown for
ingestion into the Docusaurus documentation site:

```powershell
darbit-markdown-plugin input.docx --output website/docs/imported/input.md
```

## Development

```powershell
py -3.14 -m pytest -q tests
py -3.14 -m build
cd website
npm install
npm run build
```

## Licensing

The combined Python distribution and inherited implementation remain licensed under AGPL-3.0-or-later; see
[LICENSE](LICENSE). Independently authored standalone components identified in [NOTICE](NOTICE) may also be used under
the attached [Apache License 2.0](LICENSES/Apache-2.0.txt). The Apache attachment does not relicense inherited
AGPL-covered code.
