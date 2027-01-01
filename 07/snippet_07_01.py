from pathlib import Path
import csv
from io import BytesIO
import segno
from urllib.parse import quote

from borb.pdf import (
    Chunk, Document, FixedColumnWidthTable, HexColor, Image, LayoutElement,
    Page, PDF, SingleColumnLayout, Table,
)

HERE = Path(__file__).resolve().parent
with (HERE / "roster.csv").open(newline="", encoding="utf-8") as file:
    roster = list(csv.DictReader(file))

ids = [row["certificate_id"] for row in roster]
if len(ids) != len(set(ids)) or not all(ids):
    raise ValueError("Certificate IDs must be present and unique")

base_url = "https://verify.example.invalid/certificate/"
for row in roster:
    row["verification_url"] = base_url + quote(row["certificate_id"], safe="")
