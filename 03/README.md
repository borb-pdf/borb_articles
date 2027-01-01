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

The two JSON files have different jobs. The brief says what this client wants, while the catalog says which services exist and how much they cost. `json.loads` turns their file contents into ordinary Python dictionaries and lists. The matching service code is the link between them; changing a price in the catalog will affect any quotation that uses it when the script runs again.

[`snippet_03_01.py`](snippet_03_01.py)

```python
import json
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
from borb.pdf import (
    Document, Page, PDF, Paragraph, HexColor, LayoutElement,
    SingleColumnLayout, FixedColumnWidthTable, Table,
)

HERE = Path(__file__).resolve().parent
brief = json.loads((HERE / "request.json").read_text(encoding="utf-8"))
catalog = json.loads((HERE / "catalog.json").read_text(encoding="utf-8"))
```

### Step 2: Calculate the quotation

Use Decimal for the money values rather than using floating-point arithmetic. Each line multiplies a service price by its requested quantity. Then calculate the agreed discount and the final total using the same values that will appear in the report. No tax is included in this fictional demonstration; real quotes must apply the applicable tax rules.

`Decimal` keeps decimal money values exact. We look up the catalog entry for each requested code, convert quantity and unit price, reject invalid values, and store the description, quantity, unit price and line total together. `line[3]` is the fourth item in that tuple, so summing it produces the subtotal. Dividing the discount percentage by 100 gives the multiplier; `quantize(CENT, rounding=ROUND_HALF_UP)` explicitly rounds the discount to cents before subtracting it. Formatting happens in `money`, after the calculation, so all later tables use the same amounts.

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

Prepare a page layout and append the title, reference and date. A two-column table keeps the client and project details together. Borb places each item automatically; the margins and padding give the quotation a consistent look.

A `SingleColumnLayout` is attached to the new page. The three top paragraphs establish the order, size and color of the headings; the formatted string inserts the actual reference and date from the brief. The client-details table uses two columns and three rows. Adding elements in order fills a row from left to right, then starts the next row. By putting client and project side by side we avoid calculating their positions or widths separately.

[`snippet_03_03.py`](snippet_03_03.py)

```python
INK = HexColor("153D35")
MUTED = HexColor("586C62")
ACCENT = HexColor("3B7A58")
LIGHT = HexColor("EAF4EA")
WHITE = HexColor("FFFFFF")

document = Document()
page = Page()
document.append_page(page)
layout = SingleColumnLayout(page, margin_top=40, margin_bottom=38,
                            margin_left=34, margin_right=34)
layout.append_layout_element(Paragraph(
    "STUDIO   /   FIELD & FORM", font="Helvetica-Bold", font_size=11,
    font_color=ACCENT, margin_bottom=5,
))
layout.append_layout_element(Paragraph(
    "Project quotation", font="Helvetica-Bold", font_size=32,
    font_color=INK, margin_top=5, margin_bottom=5,
))
layout.append_layout_element(Paragraph(
    f"{brief['reference']}   |   Prepared {brief['date']}",
    font_color=MUTED, margin_top=5, margin_bottom=18,
))

details = FixedColumnWidthTable(number_of_rows=3, number_of_columns=2,
                                background_color=LIGHT)
for label in ("PREPARED FOR", "PROJECT"):
    details.append_layout_element(Paragraph(
        label, font="Helvetica-Bold", font_size=10, font_color=ACCENT,
    ))
for value in (brief["client"], brief["project"]):
    details.append_layout_element(Paragraph(
        value, font="Helvetica-Bold", font_size=17, font_color=INK,
    ))
details.append_layout_element(Paragraph(brief["contact"], font_size=11, font_color=MUTED))
details.append_layout_element(Paragraph(f"Delivery: {brief['delivery']}", font_size=11, font_color=MUTED))
details.no_borders().set_padding_on_all_cells(5, 12, 12, 5)
layout.append_layout_element(details)
```

### Step 4: Add the itemized scope and prices

Introduce the project in plain language before giving the detailed prices. Use a table with one column for each of the description, quantity, unit price and line total. The column proportions and alternating row backgrounds help the reader follow each item across the page.

The table reserves `len(lines) + 1` rows, including one header row. The relative widths give the service description six parts while quantity gets one and the prices get two each. `enumerate` provides the column number; the first column stays left aligned and the numeric columns align right. The two nested loops create one cell per value, and each cell can have a background different from its text. `no_borders` removes the grid and padding leaves space inside each cell.

[`snippet_03_04.py`](snippet_03_04.py)

```python
layout.append_layout_element(Paragraph(brief["summary"], font_color=INK))
layout.append_layout_element(Paragraph(
    "Scope and investment", font_size=18, font="Helvetica-Bold",
    font_color=INK, margin_bottom=5,
))

table = FixedColumnWidthTable(
    number_of_rows=len(lines) + 1, number_of_columns=4,
    column_widths=[6, 1, 2, 2], margin_top=5, margin_bottom=10,
)
for column, title in enumerate(("SERVICE", "QTY", "UNIT", "TOTAL")):
    table.append_layout_element(Table.TableCell(
        Paragraph(
            title, font_size=10, font="Helvetica-Bold", font_color=WHITE,
            horizontal_alignment=(LayoutElement.HorizontalAlignment.LEFT if column == 0
                                  else LayoutElement.HorizontalAlignment.RIGHT),
        ),
        background_color=INK,
    ))
for index, (name, quantity, unit, amount) in enumerate(lines):
    for column, value in enumerate((name, str(quantity), money(unit), money(amount))):
        table.append_layout_element(Table.TableCell(
            Paragraph(
                value, font_size=11, font_color=INK,
                horizontal_alignment=(LayoutElement.HorizontalAlignment.LEFT if column == 0
                                      else LayoutElement.HorizontalAlignment.RIGHT),
            ),
            background_color=LIGHT if index % 2 == 0 else HexColor("F8FAF7"),
        ))
table.no_borders().set_padding_on_all_cells(10, 8, 8, 10)
layout.append_layout_element(table)
```

### Step 5: Present the total and close the proposal

Use a two-column table for the subtotal, discount and final quotation amount. The dark background draws attention to the total. Add the next step from the original client brief and save the quotation. Changing the input and rerunning generates an updated proposal.

For the first two rows, unpack each label-amount pair and display the value on the right. The last row uses two dark cells and a larger total, with `VerticalAlignment.MIDDLE` keeping the label balanced beside the amount. The discount text uses the same rate that was applied earlier; the tax note and next step are added underneath. `PDF.write` is the only save call needed once all of these elements are in the document.

[`snippet_03_05.py`](snippet_03_05.py)

```python
totals = FixedColumnWidthTable(number_of_rows=3, number_of_columns=2,
                               column_widths=[3, 2], margin_top=10)
for label, amount in (("Subtotal", money(subtotal)),
                      (f"Discount ({brief['discount_percent']}%)", "-" + money(discount))):
    totals.append_layout_element(Paragraph(label, font_color=MUTED))
    totals.append_layout_element(Paragraph(
        amount, font_color=INK, horizontal_alignment=LayoutElement.HorizontalAlignment.RIGHT,
    ))
totals.append_layout_element(Table.TableCell(
    Paragraph("QUOTATION TOTAL", font="Helvetica-Bold", font_size=13,
              font_color=WHITE, vertical_alignment=LayoutElement.VerticalAlignment.MIDDLE),
    background_color=INK,
))
totals.append_layout_element(Table.TableCell(
    Paragraph(money(total), font="Helvetica-Bold", font_size=26, font_color=WHITE,
              horizontal_alignment=LayoutElement.HorizontalAlignment.RIGHT),
    background_color=INK,
))
totals.no_borders().set_padding_on_all_cells(8, 12, 12, 8)
layout.append_layout_element(totals)
layout.append_layout_element(Paragraph(
    "No tax included in this demonstration.", font_size=10, font_color=MUTED,
))
layout.append_layout_element(Paragraph(
    brief["next_step"], font_color=INK, border_color=ACCENT, border_width_top=1,
    padding_top=10,
))
output = HERE / "output.pdf"
PDF.write(what=document, where_to=output)
assert document.get_number_of_pages() == 1
print(f"Saved {brief['reference']}: {money(total)}")
```

## Run the complete example

From this article’s directory, run:

```bash
python main.py
```

Open `output.pdf` and compare the service amounts against the catalog and request. The synthetic quote totals $4,608.00 after its 4% discount. To prepare another quotation, change `request.json` and run the script again.

## Take it further

Extend the data files with a quotation expiration date, a currency field or delivery milestones. To accommodate long proposals, split the service list into several smaller tables so the layout can continue on another page.

## Want to learn more?

If you want to learn more, check out the [borb examples](https://github.com/borb-pdf/borb_examples), the [borb source code](https://github.com/borb-pdf/borb), and the [other articles in this collection](../README.md).
