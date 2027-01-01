from pathlib import Path
import csv
from collections import defaultdict

from borb.pdf import (
    Chunk, Document, FixedColumnWidthTable, HexColor, Image, LayoutElement,
    Page, Paragraph, PDF, SingleColumnLayout, Space, Table,
)

HERE = Path(__file__).resolve().parent
with (HERE / "products.csv").open(newline="", encoding="utf-8") as file:
    products = list(csv.DictReader(file))

groups = defaultdict(list)
for item in products:
    item["price_cents"] = int(item["price_cents"])
    item["in_stock"] = int(item["in_stock"])
    assert item["price_cents"] >= 0 and item["in_stock"] >= 0
    groups[item["category"]].append(item)

for items in groups.values():
    items.sort(key=lambda item: item["sku"])

def price(cents):
    euros, remainder = divmod(cents, 100)
    return f"EUR {euros}.{remainder:02d}"
