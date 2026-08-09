# darbit AGPL-3.0 License - https://github.com/darbotlm/darbit/blob/main/LICENSE

from __future__ import annotations

import argparse
from pathlib import Path


def convert_document(source: str | Path, output: str | Path | None = None) -> Path:
    """Convert a supported document to Markdown with MarkItDown."""
    source_path = Path(source).expanduser().resolve()
    if not source_path.is_file():
        raise FileNotFoundError(f"Document not found: {source_path}")
    output_path = (
        Path(output).expanduser().resolve()
        if output
        else source_path.with_name(f"{source_path.stem}.md")
    )
    if output_path == source_path:
        raise ValueError("Output path must differ from the source path.")

    try:
        from markitdown import MarkItDown
    except ImportError as error:
        raise RuntimeError("MarkItDown is required. Install Darbit with the 'dev' extra.") from error

    result = MarkItDown().convert(str(source_path))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(result.text_content, encoding="utf-8")
    return output_path


def main() -> None:
    """Run the Darbit document-to-Markdown converter."""
    parser = argparse.ArgumentParser(
        prog="darbit-markdown-plugin",
        description="Convert documents to Markdown for the Darbit Docusaurus documentation pipeline.",
    )
    parser.add_argument("source", help="Document to convert")
    parser.add_argument("-o", "--output", help="Destination Markdown file")
    args = parser.parse_args()
    print(convert_document(args.source, args.output))
