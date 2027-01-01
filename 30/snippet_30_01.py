from pathlib import Path
from borb.pdf import (
    Document, FixedColumnWidthTable, GetText, HexColor, Page,
    Paragraph, PDF, Pipeline, SingleColumnLayout, Source, Table,
)

folder = Path(__file__).resolve().parent
keyword = "refund"
source_files = sorted((folder / "support_notes").glob("*.pdf"))
if not source_files:
    raise ValueError("No PDF files found in support_notes")
