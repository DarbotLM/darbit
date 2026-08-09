# darbit AGPL-3.0 License - https://github.com/darbotlm/darbit/license

from __future__ import annotations

import json
from pathlib import Path

import torch

from darbit.utils import LOGGER, YAML
from darbit.utils.torch_utils import TORCH_2_5

# darbit IR artifact layout constants. The manifest is the single load-time discriminator: the backend never guesses
# the runtime from file globs, which keeps the directory format extensible without touching AutoBackend._model_type.
DBIR_MANIFEST = "manifest.json"
DBIR_METADATA = "metadata.yaml"
DBIR_PT2 = "model.pt2"
DBIR_ONNX = "model.onnx"
DBIR_SCHEMA = 1  # bump when the manifest layout changes incompatibly


def torch2dbir(
    model: torch.nn.Module,
    im: torch.Tensor,
    output_dir: Path | str,
    metadata: dict | None = None,
    prefix: str = "",
) -> str:
    """Export a PyTorch model to the native darbit IR (``dbir``) directory format.

    The primary route captures an ``torch.export.ExportedProgram`` (an ATen-level FX graph with named parameters and
    buffers) and serializes it with ``torch.export.save`` to ``model.pt2``. This requires no third-party runtime and no
    dependency beyond PyTorch itself. When ``torch.export`` is unavailable (torch<2.5) or fails to capture the graph,
    the export falls back to ONNX in the same directory and records ``runtime="onnx"`` in the manifest so the backend
    can select the matching loader.

    Args:
        model (torch.nn.Module): The PyTorch model to export.
        im (torch.Tensor): Example input tensor for graph capture.
        output_dir (Path | str): Directory to save the exported darbit IR model.
        metadata (dict | None): Optional metadata saved as ``metadata.yaml``.
        prefix (str): Prefix for log messages.

    Returns:
        (str): Path to the exported ``_darbit_model`` directory.
    """
    from darbit import __version__

    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    LOGGER.info(f"\n{prefix} starting export with torch.export {torch.__version__}...")

    runtime, ir, model_file, reason = "pt2", "torch.export", DBIR_PT2, None
    if not TORCH_2_5:
        reason = f"torch>=2.5.0 required for torch.export serialization but torch=={torch.__version__} installed"
    else:
        try:
            exported = torch.export.export(model, (im,))
            torch.export.save(exported, output_dir / DBIR_PT2)
        except Exception as e:  # graph capture or serialization failed, degrade to the ONNX runtime
            reason = f"torch.export failed ({type(e).__name__}: {e})"

    if reason is not None:
        LOGGER.warning(f"{prefix} {reason}, falling back to the ONNX runtime for this export.")
        from darbit.utils.checks import check_requirements
        from darbit.utils.export.engine import torch2onnx

        check_requirements("onnx>=1.12.0")  # torch.onnx.export serializes through the onnx package
        (output_dir / DBIR_PT2).unlink(missing_ok=True)  # drop any partial .pt2 write
        try:
            torch2onnx(model=model, im=im, output_file=output_dir / DBIR_ONNX)
        except Exception as e:
            raise RuntimeError(
                f"darbit IR export failed on both routes. torch.export: {reason}. ONNX fallback: "
                f"{type(e).__name__}: {e}"
            ) from e
        runtime, ir, model_file = "onnx", "onnx", DBIR_ONNX

    manifest = {
        "schema": DBIR_SCHEMA,
        "ir": ir,
        "runtime": runtime,
        "model": model_file,
        "torch": torch.__version__,
        "darbit": __version__,
        "input_names": ["images"],
        "fallback_reason": reason,
    }
    (output_dir / DBIR_MANIFEST).write_text(json.dumps(manifest, indent=2), encoding="utf-8")

    if metadata:
        YAML.save(output_dir / DBIR_METADATA, metadata)  # add metadata.yaml
    return str(output_dir)
