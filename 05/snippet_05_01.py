from pathlib import Path
import csv

from borb.pdf import (
    Barcode, Chunk, Document, FixedColumnWidthTable, HexColor, LayoutElement,
    Page, Paragraph, PDF, SingleColumnLayout, Space, Table,
)

HERE = Path(__file__).resolve().parent
with (HERE / "inventory.csv").open(newline="", encoding="utf-8") as file:
    rows = list(csv.DictReader(file))

if not 1 <= len(rows) <= 8:
    raise ValueError("This page template fits one to eight products per batch")

for item in rows:
    item["available"] = int(item["available"])
    item["requested"] = int(item["requested"])
    if min(item["available"], item["requested"]) < 0:
        raise ValueError(f"Negative quantity for {item['sku']}")
    item["pick"] = min(item["available"], item["requested"])
    item["shortage"] = item["requested"] - item["pick"]

assert len({item["sku"] for item in rows}) == len(rows)
route = sorted(rows, key=lambda item: item["location"])
available = sum(item["available"] for item in rows)
requested = sum(item["requested"] for item in rows)
pickable = sum(item["pick"] for item in rows)
shortage = sum(item["shortage"] for item in rows)
assert requested == pickable + shortage
