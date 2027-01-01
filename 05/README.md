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

CSV values are converted to integers before the script calculates anything. `min(available, requested)` is the number we can actually pick, and subtracting that number from requested gives the shortage. For example, a shelf with 3 units when 5 are ordered contributes 3 picks and a shortage of 2. Sorting by location produces the walking order; the totals are sums across all the records. The checks reject negative counts, duplicate product codes and batches bigger than this one-page-per-section template can fit.

[`snippet_05_01.py`](snippet_05_01.py)

```python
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
```

### Step 2: Create a page style for the entire pack

The three sheets use the same colors and title block. SingleColumnLayout places each element below the last, and the header is a one-column table with a colored background. Padding keeps the labels away from the table edges. No page positions need to be calculated.

`text` and `cell` are small styling shortcuts: they return ordinary borb Paragraph and TableCell objects with a common font and spacing. The optional bold switch selects the typeface, and `**style` passes through extra paragraph options. `new_page` appends a page and returns the layout after putting three lines inside its colored header. The footer helper adds a printed page label. All three report sections call the same helpers, so a style change in one place applies throughout.

[`snippet_05_02.py`](snippet_05_02.py)

```python
INK = HexColor("18313B")
TEAL = HexColor("007C78")
PALE = HexColor("E7F5F1")
LIGHT = HexColor("F3F6F7")
AMBER = HexColor("AA4E16")
WHITE = HexColor("FFFFFF")
CENTER = LayoutElement.HorizontalAlignment.MIDDLE
document = Document()


def text(value, size=11, color=INK, bold=False, **style):
    return Paragraph(str(value), font_size=size, font_color=color,
                     font="Helvetica-Bold" if bold else "Helvetica", **style)


def cell(element, shade=None, padding=8):
    return Table.TableCell(
        element, background_color=shade, padding_left=padding,
        padding_right=padding, padding_top=padding, padding_bottom=padding,
    )


def new_page(title, subtitle):
    page = Page()
    document.append_page(page)
    layout = SingleColumnLayout(page, margin_left=40, margin_right=40,
                                margin_top=40, margin_bottom=40)
    header = FixedColumnWidthTable(number_of_rows=3, number_of_columns=1,
                                   background_color=INK)
    header.append_layout_element(cell(text("NORTHLINE / FULFILMENT", 10, HexColor("A5DCD4"), True), padding=12))
    header.append_layout_element(cell(text(title, 28, WHITE, True), padding=12))
    header.append_layout_element(cell(text(subtitle, 11, WHITE), padding=12))
    layout.append_layout_element(header.no_borders())
    return layout


def footer(layout, number):
    layout.append_layout_element(text(f"DEMO DATA / BATCH NL-2401 / PAGE {number} OF 3", 9, TEAL))
```

### Step 3: Turn stock counts into an overview

The supervisor first wants the overall position. A three-column table shows the totals, and another table lists the stock and picking quantities for each shelf. Alternating row colors and a highlighted shortage note make the data easy to scan.

The metrics table has two rows and three columns, with its labels followed by the calculated amounts. Below it, the stock table reserves a row for each shelf plus the header. Each row uses six named keys from the same item dictionary, keeping the counts aligned with the right product. `index % 2` chooses alternating backgrounds, and the alert is true only for the picking cell when that item has a shortage. The summary paragraph explains the shortage total instead of asking the supervisor to calculate it manually.

[`snippet_05_03.py`](snippet_05_03.py)

```python
layout = new_page("Inventory overview", "One source of truth for today's dispatch")
metrics = FixedColumnWidthTable(number_of_rows=2, number_of_columns=3)
for label in ("UNITS AVAILABLE", "ORDERED UNITS", "READY TO PICK"):
    metrics.append_layout_element(cell(text(label, 9, TEAL, True), PALE, 10))
for amount in (available, requested, pickable):
    metrics.append_layout_element(cell(text(amount, 30, TEAL, True), PALE, 10))
layout.append_layout_element(metrics.no_borders())

layout.append_layout_element(text("Stock by shelf location", 18, INK, True))
stock = FixedColumnWidthTable(number_of_rows=len(route) + 1, number_of_columns=6,
                              column_widths=[12, 19, 30, 13, 13, 13])
for label in ("SHELF", "SKU", "PRODUCT", "STOCK", "NEED", "PICK"):
    stock.append_layout_element(cell(text(label, 9, WHITE, True), INK))
for i, item in enumerate(route):
    shade = LIGHT if i % 2 == 0 else WHITE
    for key in ("location", "sku", "product", "available", "requested", "pick"):
        alert = key == "pick" and item["shortage"] > 0
        stock.append_layout_element(cell(text(item[key], 10, AMBER if alert else INK, alert), shade))
layout.append_layout_element(stock.no_borders())

layout.append_layout_element(text(
    f"{shortage} unit(s) require follow-up", 17, AMBER if shortage else TEAL,
    True, background_color=HexColor("FFF0DE") if shortage else PALE,
    padding_left=12, padding_right=12, padding_top=12, padding_bottom=12))
layout.append_layout_element(text("Shortages are excluded from the picking quantity. Use page 2 for the picking route and page 3 for shelf labels."))
footer(layout, 1)
```

### Step 4: Create a route-ordered picking sheet

Rather than following the original order of the CSV, the picking table sorts by shelf, with an empty box for marking each stop and separate columns for quantities and shortages. The table gives the product description more room than the count columns.

The sheet uses the previously sorted `route`, not another separate copy of the input. The first cell is a printable check mark space (not an interactive form field). The next cells show location, product and SKU together, quantity to pick and the shortage. The expression `item["shortage"] or "-"` displays a dash when there is no shortage. A signature and time line at the bottom let a worker record the completed check.

[`snippet_05_04.py`](snippet_05_04.py)

```python
layout = new_page("Picking route", "Walk the shelves in order; record shortages before dispatch")
layout.append_layout_element(text(
    f"READY TO PICK / {pickable} units across {sum(i['pick'] > 0 for i in rows)} shelves",
    13, TEAL, True, background_color=PALE, padding_left=12,
    padding_right=12, padding_top=12, padding_bottom=12))

picking = FixedColumnWidthTable(number_of_rows=len(route) + 1, number_of_columns=5,
                                column_widths=[10, 15, 43, 16, 16])
for label in ("DONE", "SHELF", "PRODUCT / SKU", "TO PICK", "SHORT"):
    picking.append_layout_element(cell(text(label, 9, WHITE, True), INK, 5))
for i, item in enumerate(route):
    shade = LIGHT if i % 2 == 0 else WHITE
    picking.append_layout_element(cell(Chunk("[  ]", font_size=16), shade, 11))
    picking.append_layout_element(cell(text(item["location"], 13, INK, True), shade, 11))
    picking.append_layout_element(cell(text(f'{item["product"]} / {item["sku"]}', 11), shade, 11))
    picking.append_layout_element(cell(text(item["pick"], 18, TEAL, True), shade, 11))
    picking.append_layout_element(cell(text(item["shortage"] or "-", 11, AMBER, True), shade, 11))
layout.append_layout_element(picking.no_borders())
layout.append_layout_element(text("Checked by: _______________________  Time: __________"))
footer(layout, 2)
```

### Step 5: Print shelf labels and save the complete pack

Each label contains a shelf location, product name and Code 128 barcode in a small table. A two-column table groups the labels and draws cut lines. The barcode keeps a white margin for the scanner. Finally, one call saves the report, checklist and labels together.

The built-in `Barcode` element turns each SKU into a Code 128 barcode; it uses the same string that appears on the inventory and picking sheets. The inner label table groups the identifier and barcode, and the outer table puts two labels next to each other. An odd-sized batch gets a final blank cell. Printing is deliberately separate from scanning: a scanner or warehouse system still needs to interpret the code and update stock. Saving the document once produces the three sheets together.

[`snippet_05_05.py`](snippet_05_05.py)

```python
layout = new_page("Shelf labels", "Cut along the pale boundaries and place on the matching shelf")
labels = FixedColumnWidthTable(number_of_rows=(len(route) + 1) // 2, number_of_columns=2)
for item in route:
    label = FixedColumnWidthTable(number_of_rows=4, number_of_columns=1)
    label.append_layout_element(cell(text(item["location"], 15, TEAL, True), padding=3))
    label.append_layout_element(cell(text(item["product"], 11, INK, True), padding=3))
    label.append_layout_element(cell(Barcode(
        barcode_data=item["sku"], barcode_type=Barcode.BarcodeType.CODE_128,
        size=(196, 46), horizontal_alignment=CENTER), padding=5))
    label.append_layout_element(cell(Chunk(item["sku"], font_size=11,
                                           horizontal_alignment=CENTER), padding=3))
    labels.append_layout_element(Table.TableCell(
        label.no_borders(), border_color=HexColor("C8D4D7"),
        padding_left=10, padding_right=10, padding_top=10, padding_bottom=10))
# Complete the grid if the batch has an odd number of products.
if len(route) % 2:
    labels.append_layout_element(Table.TableCell(Space(size=(1, 1)), border_color=None))
layout.append_layout_element(labels)
footer(layout, 3)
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
