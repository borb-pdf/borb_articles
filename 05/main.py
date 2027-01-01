from pathlib import Path
import csv

from borb.pdf import Barcode, Chunk, Document, HexColor, Page, PDF, Shape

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

WIDTH, HEIGHT = 595, 842
INK = "18313B"
TEAL = "007C78"
PALE = "E7F5F1"
LIGHT = "F3F6F7"
AMBER = "AA4E16"
WHITE = "FFFFFF"

document = Document()

def box(top, left, width, height):
    return (left, HEIGHT - top - height, width, height)

def rect(page, x, top, w, h, color):
    Shape(
        coordinates=[(0, 0), (w, 0), (w, h), (0, h), (0, 0)],
        fill_color=HexColor(color),
        stroke_color=HexColor(color),
    ).paint(box(top, x, w, h), page)

def text(page, value, x, top, w, size=11, color=INK, bold=False):
    Chunk(
        str(value),
        font="Helvetica-Bold" if bold else "Helvetica",
        font_size=size, font_color=HexColor(color),
    ).paint(box(top, x, w, size + 8), page)

def new_page(number, title, subtitle):
    page = Page(width_in_points=WIDTH, height_in_points=HEIGHT)
    document.append_page(page)
    rect(page, 0, 0, WIDTH, 115, INK)
    text(page, "NORTHLINE  /  FULFILMENT", 40, 22, 400, 10, "A5DCD4", True)
    text(page, title, 40, 44, 515, 28, WHITE, True)
    text(page, subtitle, 40, 83, 515, 11, WHITE)
    rect(page, 40, 795, 515, 2, TEAL)
    text(page, "DEMO DATA   /   BATCH NL-2401", 40, 804, 420, 9)
    text(page, f"{number} / 3", 505, 804, 50, 9, INK, True)
    return page

page = new_page(1, "Inventory overview", "One source of truth for today's dispatch")
for i, (label, amount, shade) in enumerate([
    ("UNITS AVAILABLE", available, TEAL),
    ("ORDERED UNITS", requested, INK),
    ("READY TO PICK", pickable, TEAL),
]):
    x = 40 + i * 174
    rect(page, x, 140, 166, 90, PALE)
    text(page, label, x + 12, 154, 145, 9, TEAL, True)
    text(page, amount, x + 12, 176, 140, 31, shade, True)

text(page, "Stock by shelf location", 40, 258, 515, 20, INK, True)
columns = [52, 124, 234, 376, 445, 500]
labels = ["SHELF", "SKU", "PRODUCT", "STOCK", "NEED", "PICK"]
rect(page, 40, 296, 515, 34, INK)
for x, label in zip(columns, labels):
    text(page, label, x, 306, 130, 9, WHITE, True)

for i, item in enumerate(route):
    y = 330 + i * 35
    rect(page, 40, y, 515, 35, LIGHT if i % 2 == 0 else WHITE)
    values = [item["location"], item["sku"], item["product"],
              item["available"], item["requested"], item["pick"]]
    for j, (x, value) in enumerate(zip(columns, values)):
        alert = j == 5 and item["shortage"] > 0
        text(page, value, x, y + 10, 145, 10, AMBER if alert else INK, alert)

rect(page, 40, 640, 515, 82, "FFF0DE" if shortage else PALE)
text(page, f"{shortage} unit(s) require follow-up", 56, 655, 480, 17,
     AMBER if shortage else TEAL, True)
text(page, "Shortages are excluded from the picking quantity.", 56, 687, 480, 11)
text(page, "Use page 2 for the picking route and page 3 for shelf labels.", 40, 751, 515)

page = new_page(2, "Picking route", "Walk the shelves in order; record shortages before dispatch")
rect(page, 40, 140, 515, 50, PALE)
text(page, f"READY TO PICK  /  {pickable} units across {sum(i['pick'] > 0 for i in rows)} shelves",
     54, 154, 480, 14, TEAL, True)

for i, item in enumerate(route):
    y = 213 + i * 65
    rect(page, 40, y, 515, 57, LIGHT)
    rect(page, 54, y + 15, 20, 20, INK)
    rect(page, 56, y + 17, 16, 16, WHITE)
    text(page, item["location"], 90, y + 9, 80, 14, INK, True)
    text(page, f'{item["sku"]}  /  {item["product"]}', 90, y + 30, 275, 10)
    text(page, str(item["pick"]), 392, y + 7, 62, 23, TEAL, True)
    text(page, "TO PICK", 391, y + 33, 75, 8, TEAL)
    if item["shortage"]:
        text(page, f'SHORT {item["shortage"]}', 475, y + 19, 75, 9, AMBER, True)
text(page, "Checked by: _______________________  Time: __________", 40, 754, 515)

page = new_page(3, "Shelf labels", "Cut along the pale boundaries and place on the matching shelf")
for i, item in enumerate(route):
    x = 40 + (i % 2) * 260
    y = 142 + (i // 2) * 149
    rect(page, x, y, 255, 140, "C8D4D7")
    rect(page, x + 1, y + 1, 253, 138, WHITE)
    text(page, item["location"], x + 14, y + 10, 90, 15, TEAL, True)
    text(page, item["product"], x + 14, y + 34, 222, 11, INK, True)
    Barcode(
        barcode_data=item["sku"],
        barcode_type=Barcode.BarcodeType.CODE_128,
        size=(196, 46),
    ).paint(box(y + 59, x + 29, 196, 46), page)
    text(page, item["sku"], x + 82, y + 112, 150, 11, INK, True)

PDF.write(what=document, where_to=HERE / "output.pdf")
assert document.get_number_of_pages() == 3
