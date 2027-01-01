import csv
from pathlib import Path
from borb.pdf import (
    Document, Page, PDF, SingleColumnLayout, Paragraph,
    FixedColumnWidthTable, Table, HexColor,
)

folder = Path(__file__).resolve().parent
with (folder / "contacts.csv").open(newline="", encoding="utf-8") as file:
    contacts = list(csv.DictReader(file))
