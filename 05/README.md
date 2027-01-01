# ![borb logo](../logo/borb_square_64_64.png) article 05: Run a warehouse from one inventory file

**Difficulty:** Intermediate  
**Other libraries needed:** `Pillow`, `python-barcode`  
**Time to complete:** 25–35 minutes  
**What you will learn:** CSV input, stock calculations, picking lists, Code 128 barcodes, multipage documents, reusable page styling

## What we are going to build

When an order reaches a warehouse, three teams need the same information: inventory needs to know what is available, pickers need a route through the shelves, and staff need readable labels for bins. Copying numbers from one document to another invites mistakes.

We will read a fictional warehouse inventory and order batch from one CSV. Python calculates what can be picked and where there is a shortage, then borb produces a three-page operations pack: a stock overview, a route-ordered picking checklist and a cut-out barcode label sheet. Change the CSV and run the same program for the next order.

## Preview

![Preview of the PDF created by the example](preview.png)

[Download the finished PDF](output.pdf).

## Before you start

Install borb using the [repository setup instructions](../README.md#get-started).

Install the extra libraries used in this example:

```bash
python -m pip install "Pillow" "python-barcode"
```

All product codes and stock levels are invented. The label sheet is a demonstration; test the barcode size with your own scanner and label printer before using it operationally. This three-page teaching template is sized for up to eight products per batch.

## Build the example step by step

The numbered snippets are consecutive parts of one program. You can paste them into one Python file in order, or run the included `main.py`, which contains all of them.

### Step 1: Read the inventory and the order

Keep one row per item. The shelf location tells us where to look, the available number tells us how much stock exists, and the requested number tells us what the order needs. Reading a CSV makes it easy to repeat the process without changing Python code.

[`snippet_05_01.py`](snippet_05_01.py)

```python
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
```

### Step 2: Create a page style for the entire pack

The three sheets belong together, so we use the same header, colors and footer. A small function lets us place text and colored rectangles using distances from the top of the page, like a familiar design grid. Each page has an obvious title and a clear job.

[`snippet_05_02.py`](snippet_05_02.py)

```python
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
```

### Step 3: Turn stock counts into an overview

The supervisor first wants the overall position. Three large figures answer the basic questions immediately; the detailed table beneath them makes it clear which rows have shortages. The highlighted note shows the outstanding number rather than hiding it in the table.

[`snippet_05_03.py`](snippet_05_03.py)

```python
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
```

### Step 4: Create a route-ordered picking sheet

Rather than asking pickers to follow the original order of the CSV, we sort by shelf and show the actual quantity that can be picked. Empty squares let staff mark each completed stop with a pen. Items with no stock remain visible, so their absence is not mistaken for completion.

[`snippet_05_04.py`](snippet_05_04.py)

```python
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
```

### Step 5: Print shelf labels and save the complete pack

Each label contains the same SKU used in the stock table. Code 128 gives a compact barcode for these letters and numbers; we leave white margins around it so a scanner has room to see its edges. The labels can be printed and cut out. Finally, one call saves the report, checklist and labels together.

[`snippet_05_05.py`](snippet_05_05.py)

```python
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
```

## Run the complete example

From this article’s directory, run:

```bash
python main.py
```

Open `output.pdf`. Page 1 summarizes available and requested stock; page 2 orders the pick tasks by shelf; page 3 shows a label for each SKU. The rows and totals come from `inventory.csv`. The program deliberately separates pickable quantities from shortages and refuses to accept a negative stock or request. Rerunning the example reads the latest CSV and replaces the PDF.

## Take it further

Replace the CSV with an export from your warehouse system. Add a second batch column for multiple orders, or split the picking list by warehouse zone. Do not silently substitute one SKU for another when stock is short. For more than eight products, split each sheet into page-sized batches and update the page totals.

## Want to learn more?

If you want to learn more, check out the [borb examples](https://github.com/borb-pdf/borb_examples), the [borb source code](https://github.com/borb-pdf/borb), and the [other articles in this collection](../README.md).
