# darbit AGPL-3.0 License - https://github.com/darbotlm/darbit/blob/main/LICENSE

from pathlib import Path

import pytest

from darbit.markdown import convert_document


def test_convert_document_rejects_missing_source(tmp_path: Path):
    with pytest.raises(FileNotFoundError, match="Document not found"):
        convert_document(tmp_path / "missing.docx")


def test_convert_document_rejects_in_place_conversion(tmp_path: Path):
    source = tmp_path / "source.md"
    source.write_text("Darbit", encoding="utf-8")
    with pytest.raises(ValueError, match="must differ"):
        convert_document(source, source)
