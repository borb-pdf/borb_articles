from pathlib import Path
from borb.pdf import (
    Document, FixedColumnWidthTable, GetText, HexColor, Page, Paragraph,
    PDF, Pipeline, SingleColumnLayout, Source, Table,
)

HERE = Path(__file__).resolve().parent
reference = "DEL-1042"
supplier = "Harbor & Pine"
recipient = "Juniper Works"
delivery_date = "01 January 2027"

items = [
    ("Desk organizers", 24, 24),
    ("Cable trays", 12, 12),
    ("Monitor stands", 8, 8),
]
ordered = sum(item[1] for item in items)
received = sum(item[2] for item in items)
complete = all(expected == actual for _, expected, actual in items)
status = "COMPLETE" if complete else "REVIEW REQUIRED"
