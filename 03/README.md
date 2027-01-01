# ![borb logo](../logo/borb_square_64_64.png) article 03: A quotation generator for personalized proposals

**Difficulty:** Intermediate  
**Other libraries needed:** None (Python standard library only)  
**Time to complete:** 25–35 minutes  
**What you will learn:** JSON input, itemized pricing, Decimal arithmetic, reusable document styling, proposals, pricing validation

## What we are going to build

A design studio receives requests for different services and repeatedly makes quotations by hand. Copying an old file is slow and can lead to incorrect quantities, outdated prices and totals that don't match the details.

We'll take a fictional client brief and a separate pricing catalog, calculate the amounts in Python, and use borb to create an elegant quotation. A structured input makes the layout reusable for future clients without changing the report code.

## Preview

![Preview of the PDF created by the example](preview.png)

[Download the finished PDF](output.pdf).

## Before you start

Install borb using the [repository setup instructions](../README.md#get-started).

## Build the example step by step

The numbered snippets are consecutive parts of one program. You can paste them into one Python file in order, or run the included `main.py`, which contains all of them.

### Step 1: Load a client brief and the service catalog

Keep the client request and service catalog separate. Each requested service is identified by its code and quantity. These example files are fictional and use US dollars only for illustration.

[`snippet_03_01.py`](snippet_03_01.py)

```python
import json
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
from borb.pdf import Document, Page, PDF, Chunk, Paragraph, Shape, HexColor, UsageStatistics

UsageStatistics.opt_out()
HERE = Path(__file__).resolve().parent
brief = json.loads((HERE / "request.json").read_text(encoding="utf-8"))
catalog = json.loads((HERE / "catalog.json").read_text(encoding="utf-8"))
```

### Step 2: Calculate the quotation

Use Decimal for the money values rather than using floating-point arithmetic. Each line multiplies a service price by its requested quantity. Then calculate the agreed discount and the final total using the same values that will appear in the report. No tax is included in this fictional demonstration; real quotes must apply the applicable tax rules.

[`snippet_03_02.py`](snippet_03_02.py)

```python
CENT = Decimal("0.01")

def money(value):
    return f"${value:,.2f}"

lines = []
for item in brief["services"]:
    entry = catalog[item["code"]]
    quantity = int(item["quantity"])
    unit_price = Decimal(entry["price"])
    if quantity <= 0 or unit_price < 0:
        raise ValueError("Invalid quantity or price")
    lines.append((entry["name"], quantity, unit_price, unit_price * quantity))
subtotal = sum((line[3] for line in lines), Decimal("0.00"))
rate = Decimal(brief["discount_percent"]) / 100
assert 0 <= rate <= 1
discount = (subtotal * rate).quantize(CENT, rounding=ROUND_HALF_UP)
total = subtotal - discount
```

### Step 3: Design a branded quotation page

Prepare one page with a large, clear title and a restrained color palette. The placement helpers let us reuse the same design for different customers and dates while keeping the report easy to scan.

[`snippet_03_03.py`](snippet_03_03.py)

```python
INK, MUTED, ACCENT, LIGHT, PAPER = "153D35", "586C62", "3B7A58", "EAF4EA", "FBFBF5"
W, H = 595, 842

def box(page, x, top, width, height, color):
    Shape(
        coordinates=[(0, 0), (width, 0), (width, height), (0, height), (0, 0)],
        fill_color=HexColor(color), stroke_color=None,
    ).paint((x, H - top - height, width, height), page)


def label(page, value, x, top, width, size=11, color=INK, bold=False):
    text = Chunk(str(value), font="Helvetica-Bold" if bold else "Helvetica",
                 font_color=HexColor(color), font_size=size)
    text_width, text_height = text.get_size((width, 100))
    assert text_width <= width, f"Text too wide: {value}"
    text.paint((x, H - top - text_height, width, text_height), page)


def paragraph(page, value, x, top, width, size=11, color=INK):
    text = Paragraph(value, font_size=size, font_color=HexColor(color))
    _, height = text.get_size((width, 200))
    text.paint((x, H - top - height, width, height), page)
    return height

document = Document()
page = Page(width_in_points=W, height_in_points=H)
document.append_page(page)
box(page, 0, 0, W, H, PAPER)
box(page, 0, 0, W, 150, INK)
label(page, "STUDIO   /   FIELD & FORM", 34, 23, 527, 11, "B8DCB7", True)
label(page, "Project quotation", 34, 55, 527, 32, "FFFFFF", True)
label(page, f"{brief['reference']}   |   Prepared {brief['date']}", 34, 109, 527, 12, "FFFFFF")
label(page, "PREPARED FOR", 34, 173, 235, 10, ACCENT, True)
label(page, brief["client"], 34, 194, 245, 19, INK, True)
label(page, brief["contact"], 34, 221, 245, 11, MUTED)
label(page, "PROJECT", 310, 173, 250, 10, ACCENT, True)
paragraph(page, brief["project"], 310, 194, 250, 17, INK)
```

### Step 4: Add the itemized scope and prices

Introduce the project in plain language before giving the detailed prices. Each service row shows its quantity, individual price and line total. Alternating row backgrounds make it easier for the reader to follow a line across the page.

[`snippet_03_04.py`](snippet_03_04.py)

```python
paragraph(page, brief["summary"], 34, 264, 527, 12, INK)
label(page, "Scope and investment", 34, 321, 527, 18, INK, True)
box(page, 34, 357, 527, 29, INK)
columns = [34 + 11, 328, 385, 484]
for x, heading, width in zip(columns, ["SERVICE", "QTY", "UNIT", "TOTAL"], [270, 50, 90, 70]):
    label(page, heading, x, 367, width, 9, "FFFFFF", True)
for i, (name, quantity, unit, amount) in enumerate(lines):
    top = 386 + i * 42
    if top + 42 > 565:
        raise ValueError("This single-page example allows at most four services")
    box(page, 34, top, 527, 41, LIGHT if i % 2 == 0 else "FFFFFF")
    for x, value, width in zip(columns, [name, str(quantity), money(unit), money(amount)], [270, 50, 90, 70]):
        label(page, value, x, top + 14, width, 11)
```

### Step 5: Present the total and close the proposal

Make the final amount easy to spot, while still showing the subtotal and discount. Add the expected delivery window and the next step from the original client brief. Saving the quotation is the only file-writing step; changing the input and rerunning generates an updated proposal.

[`snippet_03_05.py`](snippet_03_05.py)

```python
box(page, 34, 582, 527, 121, "FFFFFF")
label(page, "Subtotal", 309, 599, 165, 12, MUTED)
label(page, money(subtotal), 471, 599, 80, 12, INK)
label(page, f"Discount ({brief['discount_percent']}%)", 309, 623, 165, 12, MUTED)
label(page, "-" + money(discount), 471, 623, 80, 12, INK)
label(page, "QUOTATION TOTAL", 48, 651, 250, 11, ACCENT, True)
label(page, money(total), 309, 649, 240, 26, INK, True)
label(page, "No tax included in this demonstration.", 48, 682, 250, 9, MUTED)
label(page, f"Delivery window: {brief['delivery']}", 34, 735, 527, 12, INK, True)
paragraph(page, brief["next_step"], 34, 759, 527, 11, MUTED)
box(page, 34, 812, 527, 2, ACCENT)
output = HERE / "output.pdf"
PDF.write(what=document, where_to=output)
print(f"Saved {brief['reference']}: {money(total)}")
```

## Run the complete example

From this article’s directory, run:

```bash
python main.py
```

Open `output.pdf` and compare the service amounts against the catalog and request. The synthetic quote totals $4,608.00 after its 4% discount. To prepare another quotation, change `request.json` and run the script again.

## Take it further

Extend the data files with a quotation expiration date, a currency field or delivery milestones. To accommodate long proposals, use a separate page for detailed service descriptions or design a flow layout.

## Want to learn more?

If you want to learn more, check out the [borb examples](https://github.com/borb-pdf/borb_examples), the [borb source code](https://github.com/borb-pdf/borb), and the [other articles in this collection](../README.md).
