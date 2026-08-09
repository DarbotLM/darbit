# darbit AGPL-3.0 License - https://github.com/darbotlm/darbit/license

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import torch

from darbit.utils import LOGGER
from darbit.utils.export.dbir import DBIR_MANIFEST, DBIR_METADATA, DBIR_ONNX, DBIR_PT2, DBIR_SCHEMA

from .base import BaseBackend


class DarbitIRBackend(BaseBackend):
    """Native darbit IR inference backend.

    Loads and runs inference with darbit IR models (``*_darbit_model/`` directories). The directory ``manifest.json``
    selects the runtime: ``pt2`` replays a serialized ``torch.export.ExportedProgram`` through PyTorch itself (no
    third-party runtime, CPU and CUDA, optional FP16), while ``onnx`` runs the ONNX fallback artifact through ONNX
    Runtime.
    """

    def load_model(self, weight: str | Path) -> None:
        """Load a darbit IR model from a directory containing ``manifest.json``.

        Args:
            weight (str | Path): Path to the model directory, or to a file inside it.
        """
        w = Path(weight)
        model_dir = w if w.is_dir() else w.parent
        LOGGER.info(f"Loading {model_dir} for darbit IR inference...")

        manifest_file = model_dir / DBIR_MANIFEST
        if manifest_file.is_file():
            manifest = json.loads(manifest_file.read_text(encoding="utf-8"))
        elif (model_dir / DBIR_PT2).is_file():  # tolerate a hand-assembled directory with no manifest
            manifest = {"schema": DBIR_SCHEMA, "runtime": "pt2", "model": DBIR_PT2}
        elif (model_dir / DBIR_ONNX).is_file():
            manifest = {"schema": DBIR_SCHEMA, "runtime": "onnx", "model": DBIR_ONNX}
        else:
            raise FileNotFoundError(
                f"darbit IR model not found in {model_dir}. A '{DBIR_MANIFEST}' and its referenced model file "
                f"('{DBIR_PT2}' or '{DBIR_ONNX}') are required. Re-export with format='dbir'."
            )

        schema = int(manifest.get("schema", 0))
        if schema > DBIR_SCHEMA:
            raise ValueError(
                f"darbit IR schema {schema} in {manifest_file} is newer than the supported schema {DBIR_SCHEMA}. "
                f"Upgrade darbit or re-export this model with format='dbir'."
            )

        self.runtime = manifest.get("runtime", "pt2")
        model_file = model_dir / manifest.get("model", DBIR_PT2 if self.runtime == "pt2" else DBIR_ONNX)
        if not model_file.is_file():
            raise FileNotFoundError(f"darbit IR model file '{model_file}' referenced by {manifest_file} is missing.")

        if self.runtime == "pt2":
            self._load_pt2(model_file)
        elif self.runtime == "onnx":
            self._load_onnx(model_file)
        else:
            raise ValueError(f"Unsupported darbit IR runtime '{self.runtime}' in {manifest_file}.")

        # Load metadata
        metadata_file = model_dir / DBIR_METADATA
        if metadata_file.exists():
            from darbit.utils import YAML

            self.apply_metadata(YAML.load(metadata_file))

    def _load_pt2(self, model_file: Path) -> None:
        """Load a serialized ``torch.export`` program and materialize it as an ``nn.Module``.

        Args:
            model_file (Path): Path to the ``model.pt2`` file.
        """
        from darbit.utils.torch_utils import TORCH_2_5

        if not TORCH_2_5:
            raise RuntimeError(
                f"darbit IR 'pt2' models require torch>=2.5.0 but torch=={torch.__version__} is installed."
            )
        self.model = torch.export.load(str(model_file)).module()
        # NOTE: no .eval() call here. torch.export bakes the capture-time training mode into the graph and
        # ExportedProgram.module() raises NotImplementedError on eval()/train().
        if isinstance(self.model, torch.nn.Module):
            self.model = self.model.to(self.device)
            if self.fp16:
                self.model.half()

    def _load_onnx(self, model_file: Path) -> None:
        """Load the ONNX fallback artifact through ONNX Runtime.

        Args:
            model_file (Path): Path to the ``model.onnx`` file.
        """
        from darbit.utils.checks import check_requirements

        cuda = isinstance(self.device, torch.device) and torch.cuda.is_available() and self.device.type != "cpu"
        check_requirements(("onnxruntime-gpu" if cuda else "onnxruntime", "onnxruntime", "onnxruntime-gpu"))
        import onnxruntime

        available = onnxruntime.get_available_providers()
        if cuda and "CUDAExecutionProvider" in available:
            providers = [("CUDAExecutionProvider", {"device_id": self.device.index or 0}), "CPUExecutionProvider"]
        else:
            providers = ["CPUExecutionProvider"]
            if cuda:
                LOGGER.warning("CUDA requested but CUDAExecutionProvider not available. Using CPU...")
                self.device = torch.device("cpu")
        self.session = onnxruntime.InferenceSession(str(model_file), providers=providers)
        self.output_names = [x.name for x in self.session.get_outputs()]
        self.input_name = self.session.get_inputs()[0].name

    def forward(self, im: torch.Tensor) -> torch.Tensor | list:
        """Run darbit IR inference.

        Args:
            im (torch.Tensor): Input image tensor in BCHW format, normalized to [0, 1].

        Returns:
            (torch.Tensor | list): Model predictions, as tensors for the ``pt2`` runtime or NumPy arrays for ``onnx``.
        """
        if self.runtime == "pt2":
            y = self.model(im.to(self.device))
            return list(y) if isinstance(y, (list, tuple)) else y
        return self.session.run(
            self.output_names, {self.input_name: im.cpu().numpy().astype(np.float32, copy=False)}
        )
