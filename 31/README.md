# ![borb logo](../logo/borb_square_64_64.png) article 31: Turn supplier PDF invoices into an exception report

**Difficulty:** Intermediate  
**Other libraries needed:** None (Python standard library only)  
**Time to complete:** 25–35 minutes  
**What you will learn:** table detection, merged cells, PDF reading, decimal arithmetic, CSV export, exception reporting

## What we are going to build

An accounts-payable team receives supplier invoices as PDFs. Copying each printed line into a spreadsheet takes time, and it is surprisingly easy to miss an amount that does not agree with the quantity and unit price. Instead of assuming that the printed figures are correct, we can extract the invoice rows and check their arithmetic.

We will process three fictional supplier invoices. Two contain bordered tables, each with a merged heading across four columns. One of those invoices includes a deliberately incorrect line amount. The third uses a borderless layout, which our program should flag for manual review rather than silently accepting it. Our finished workflow creates a review PDF and two CSV files; the source invoices remain unchanged.

## Preview

![Preview of the PDF created by the example](preview.png)

[Download the finished PDF](output.pdf).

## Before you start

Install borb using the [repository setup instructions](../README.md#get-started).

Open the three supplied invoices in [invoices/](invoices/): [Cedar Office](invoices/cedar-1007.pdf), [Harbor Packaging](invoices/harbor-1084.pdf), and [Lake Stationery](invoices/lake-1162.pdf). The optional [make_inputs.py](make_inputs.py) recreates the fictional inputs with borb. The main program reads those PDF files rather than importing the original invoice data. No network access or additional package is needed.

This tutorial uses the new `GetTables` collector, which recognizes grids made of visible horizontal and vertical rules. It identifies intersections, joins closely aligned segments, detects the smallest grid cells, and combines adjoining cells where their intervening borders are missing. It then associates the printed text with the cells. This is not a scanner or OCR tool, and it cannot reliably infer every table from every PDF: borderless, incomplete, ambiguous or non-axis-aligned grids need a different approach. Our particular invoice layout has a shared four-column heading and simple unmerged body rows. We do not try to guess the meaning of arbitrary supplier layouts.

## Build the example step by step

The numbered snippets are consecutive parts of one program. You can paste them into one Python file in order, or run the included `main.py`, which contains all of them.

### Step 1: Find the input invoices

`Path` helps Python work with filenames. `Path(__file__).resolve().parent` gives us the directory containing the program, so it can find the provided `invoices` folder even when you start the script elsewhere. `glob("*.pdf")` selects the files ending in .pdf, and `sorted` makes the order predictable. If no files are present, we stop with a clear message instead of reporting an empty success.

We define the four labels printed on our sample invoices in the exact order they appear. We will use those labels later to identify a matching table. `Decimal` is Python's decimal number type. It is suitable here because we want to compare money in cents without rounding differences introduced by binary floating-point numbers. We set `cent` to the number 0.01 for later checks. The remaining borb imports will help us both read existing documents and create the final review sheet.

[`snippet_31_01.py`](snippet_31_01.py)

```python
from pathlib import Path
from decimal import Decimal, InvalidOperation
import csv

from borb.pdf import (
    Document, FixedColumnWidthTable, GetTables, HexColor, Page,
    Paragraph, PDF, Pipeline, SingleColumnLayout, Source, Table,
)

folder = Path(__file__).resolve().parent
invoice_paths = sorted((folder / "invoices").glob("*.pdf"))
if not invoice_paths:
    raise ValueError("No PDF invoices found in invoices/")

expected_headers = ("Item", "Quantity", "Unit EUR", "Amount EUR")
cent = Decimal("0.01")
```

### Step 2: Recognize a table and keep merged cells intact

When `GetTables` detects a grid, it returns a dictionary with `number_of_rows`, `number_of_columns`, `bounding_box`, and `cells`. Its bounding box describes the area the table occupies; we do not need to use those coordinates. Each cell has its own area, row and column index, text, and how many rows and columns it occupies. The first row and first column are numbered zero. A merged cell is returned **once**, at its upper-left position, with `row_span` and `column_span` describing the area it covers.

Our helper first checks that the table has four columns and enough rows for the title, headings and at least one product. It turns the cells into a dictionary keyed by `(row, column)` so we can retrieve a particular cell directly. `cells.get((0, 0))` retrieves the title; it must contain INVOICE ITEMS and span one row and all four columns. This is how we make use of the merged-cell information instead of treating the heading as four separate values.

Each remaining row must contain four separate cells, with no gaps or extra merges. We gather the text of those cells in column order. Finally, we compare the first gathered row with the labels we defined earlier and return only the product rows. Returning `None` means the grid does not match the layout that our application understands. It does not mean the PDF is invalid. The checks deliberately reject unexpected layouts rather than guessing which numbers are prices.

[`snippet_31_02.py`](snippet_31_02.py)

```python
def invoice_rows(table):
    # The first row is a single merged title covering all four columns.
    if table["number_of_columns"] != 4 or table["number_of_rows"] < 3:
        return None
    cells = {(cell["row"], cell["column"]): cell for cell in table["cells"]}
    heading = cells.get((0, 0))
    if (heading is None or heading["text"] != "INVOICE ITEMS"
            or heading["row_span"] != 1 or heading["column_span"] != 4):
        return None

    row_count = table["number_of_rows"]
    if len(cells) != 1 + (row_count - 1) * 4:
        return None
    rows = []
    for row in range(1, row_count):
        values = []
        for column in range(4):
            cell = cells.get((row, column))
            if cell is None or cell["row_span"] != 1 or cell["column_span"] != 1:
                return None
            values.append(cell["text"])
        rows.append(tuple(values))
    if rows[0] != expected_headers:
        return None
    return rows[1:]
```

### Step 3: Read the tables and recalculate each amount

For each input filename, `PDF.read` opens the document. If an ordinary file-opening or unsupported-format error occurs, we add the file to the review queue instead of pretending it contained no data. An unexpected parser error stops the program so you can investigate rather than silently dropping an invoice. This is a sample review workflow, not a fully fault-tolerant importer. `Pipeline([Source(), GetTables()])` asks borb to read the page content, find tables made of rules, and collect their cells and text. Calling `process(document)` then gives us a dictionary keyed by zero-based page index, with a list of detected grids for each page. We create a fresh pipeline for each incoming invoice so results never carry over from earlier files.

We visit every detected grid and pass it to `invoice_rows`. If the result is not `None`, the grid uses our known invoice layout. We need exactly one such grid per file in this example. If there are none or several, we record the filename and reason in `reviews` and skip automatic extraction for that invoice. That is why the borderless Lake invoice will appear in the review queue instead of being mistaken for an invoice worth zero. We add one to the page index to use the page number a person sees in their PDF reader. `enumerate(rows, start=3)` gives each product row a human-readable reference: row 1 is the merged heading and row 2 is the column labels.

All detected cell values start as strings. We convert the quantity to an integer, and the two amounts to decimals. We reject empty item names, nonpositive quantities, non-finite or negative amounts, and amounts that have a fraction smaller than one cent. Multiplying the quantity by the unit price gives the expected line amount. Subtracting that expected amount from the printed amount produces the difference: zero is an exact match and a positive value means the printed amount is higher. We retain both numbers instead of replacing the supplier's original amount.

We build a temporary list for the current invoice. If a number cannot be read or fails the checks, the whole invoice goes to manual review; no partially extracted rows from it enter the final list. For readable invoices, we retain every detected line, including lines with mismatches, and add an entry to the review queue when any difference is nonzero.

[`snippet_31_03.py`](snippet_31_03.py)

```python
line_items = []
reviews = []
for path in invoice_paths:
    try:
        document = PDF.read(where_from=path)
    except (OSError, ValueError, NotImplementedError, ImportError):
        reviews.append((path.name, "Unreadable or unsupported PDF"))
        continue
    if document is None:
        reviews.append((path.name, "Unreadable PDF"))
        continue

    tables = Pipeline([Source(), GetTables()]).process(document)
    matches = []
    for page_index, page_tables in tables.items():
        for table in page_tables:
            rows = invoice_rows(table)
            if rows is not None:
                matches.append((page_index + 1, rows))
    if len(matches) != 1:
        reviews.append((path.name, "No matching grid" if not matches else "Multiple matching grids"))
        continue

    page_number, rows = matches[0]
    invoice_items = []
    try:
        for source_row, (item, quantity, unit, amount) in enumerate(rows, start=3):
            count, unit_price, printed = int(quantity), Decimal(unit), Decimal(amount)
            if (not item or count <= 0 or not unit_price.is_finite() or not printed.is_finite()
                    or unit_price < 0 or printed < 0
                    or unit_price != unit_price.quantize(cent)
                    or printed != printed.quantize(cent)):
                raise ValueError("Invalid invoice values")
            calculated = (count * unit_price).quantize(cent)
            difference = printed - calculated
            invoice_items.append({
                "file": path.name, "page": page_number, "source_row": source_row, "item": item,
                "quantity": count, "unit_eur": unit_price, "printed_eur": printed,
                "calculated_eur": calculated, "difference_eur": difference,
            })
    except (ValueError, InvalidOperation):
        reviews.append((path.name, "Invalid line item values"))
        continue
    line_items.extend(invoice_items)
    if any(line["difference_eur"] != 0 for line in invoice_items):
        reviews.append((path.name, "Amount mismatch"))
```

### Step 4: Create a spreadsheet-friendly audit trail

The list of dictionaries `line_items` now holds the original PDF filename, its page number and table row, the product description, quantity, printed values and independently calculated values. Python's built-in `csv.DictWriter` writes each dictionary as a spreadsheet row. `writeheader()` adds the labels first, and `writerows()` writes all extracted items. Opening the file with `newline=""` allows Python's CSV writer to handle line breaks consistently.

We also write `review_queue.csv`, with one row per invoice that needs manual review. Separating this queue from the line-item export makes it possible to spot a file that produced no rows at all. The original source documents remain available for follow-up.

The two `sum` expressions total only the line items we successfully extracted. By starting with `Decimal("0")`, the result stays a decimal even if there were no rows. The difference between the two totals is useful as a quick check, but individual rows are still compared because opposing errors could cancel each other out. Finally, a set of filenames gives us the number of distinct documents needing review.

[`snippet_31_04.py`](snippet_31_04.py)

```python
fields = ["file", "page", "source_row", "item", "quantity", "unit_eur", "printed_eur",
          "calculated_eur", "difference_eur"]
with (folder / "line_items.csv").open("w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()
    writer.writerows(line_items)

with (folder / "review_queue.csv").open("w", encoding="utf-8", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["file", "reason"])
    writer.writerows(reviews)

printed_total = sum((line["printed_eur"] for line in line_items), Decimal("0"))
calculated_total = sum((line["calculated_eur"] for line in line_items), Decimal("0"))
difference_total = printed_total - calculated_total
review_files = {filename for filename, _ in reviews}
```

### Step 5: Build the summary and highlight discrepancies

We create a new `Document` and add a `Page`. `SingleColumnLayout` places headings, tables and notices one after another from top to bottom. The margins leave blank space around the edge of the page, so we never have to calculate where to draw each item. We use a muted green for document labels, dark navy for important text, and warm orange for exceptions.

A table with two rows and three columns acts as a compact overview: the number of files received, rows extracted, and files in the queue. `FixedColumnWidthTable` divides the available space among its columns; when no proportions are supplied, those three columns have equal widths. We add the labels in the first row and then the large counts in the second row, so each card stays aligned. Padding leaves space inside a cell between its content and its edges. A margin leaves space outside an entire element, such as between our overview and the detail section.

Next we create a six-column table for the detected line items. The proportions `[5, 5, 2, 3, 3, 3]` allocate more width to the filename and item description, less to the short numeric values. We add one heading cell for each of the six columns, then fill the table left to right with each item's values. The conditional background colour makes a row with a discrepancy immediately recognizable. The `:.2f` format displays money with two decimal places. The `:+.2f` format additionally shows the sign on a difference, so a charge three euros above the calculated amount appears as `+3.00`.

The shaded line below the table gives the printed total, calculated total, and difference for the detected rows only. This is deliberately not the total of all three invoices, because one of the files could not be processed automatically.

[`snippet_31_05.py`](snippet_31_05.py)

```python
report = Document()
page = Page()
report.append_page(page)
layout = SingleColumnLayout(page, margin_left=36, margin_right=36,
                            margin_top=42, margin_bottom=42)
navy = HexColor("233749")
teal = HexColor("146D69")
muted = HexColor("596D7F")
white = HexColor("FFFFFF")
warning = HexColor("9E471C")

layout.append_layout_element(Paragraph("FIELDNOTE OFFICE  /  ACCOUNTS PAYABLE",
    font_size=10, font_color=teal, font="Helvetica-Bold"))
layout.append_layout_element(Paragraph("Invoice intake review",
    font_size=30, font_color=navy, font="Helvetica-Bold", margin_top=6))
layout.append_layout_element(Paragraph("Extract the table. Check the arithmetic. Review exceptions.",
    font_size=12, font_color=muted, margin_bottom=18))

cards = FixedColumnWidthTable(number_of_rows=2, number_of_columns=3, margin_bottom=18)
for title in ("FILES RECEIVED", "ROWS EXTRACTED", "FILES TO REVIEW"):
    cards.append_layout_element(Table.TableCell(Paragraph(title,
        font_size=10, font_color=teal, font="Helvetica-Bold"),
        background_color=HexColor("DFEEEB"), border_color=white,
        border_width_bottom=0, padding_top=10, padding_left=10, padding_right=10))
for value in (len(invoice_paths), len(line_items), len(review_files)):
    cards.append_layout_element(Table.TableCell(Paragraph(str(value),
        font_size=26, font_color=navy, font="Helvetica-Bold"),
        background_color=HexColor("DFEEEB"), border_color=white,
        border_width_top=0, padding_bottom=8, padding_left=10, padding_right=10))
layout.append_layout_element(cards)

layout.append_layout_element(Paragraph("Detected line items", font_size=17,
    font="Helvetica-Bold", font_color=navy, margin_bottom=8))
items_table = FixedColumnWidthTable(number_of_rows=1 + len(line_items),
    number_of_columns=6, column_widths=[5, 5, 2, 3, 3, 3], margin_bottom=14)
for heading in ("Invoice / page", "Item", "Qty", "Printed", "Expected", "Difference"):
    items_table.append_layout_element(Table.TableCell(Paragraph(
        heading, font_size=9, font="Helvetica-Bold", font_color=white),
        background_color=navy))
for line in line_items:
    mismatch = line["difference_eur"] != 0
    values = (f"{line['file'][:-4]} / {line['page']}", line["item"], str(line["quantity"]),
              f"{line['printed_eur']:.2f}", f"{line['calculated_eur']:.2f}",
              f"{line['difference_eur']:+.2f}" if mismatch else "0.00")
    for value in values:
        items_table.append_layout_element(Table.TableCell(Paragraph(value,
            font_size=9, font_color=warning if mismatch else navy),
            background_color=HexColor("FDF0E4" if mismatch else "F0F5F6")))
items_table.set_padding_on_all_cells(padding_bottom=8, padding_left=5,
                                   padding_right=5, padding_top=8)
layout.append_layout_element(items_table.no_borders())

layout.append_layout_element(Paragraph(
    f"Detected rows only  |  Printed EUR {printed_total:.2f}  |  "
    f"Expected EUR {calculated_total:.2f}  |  Difference EUR {difference_total:+.2f}",
    font_size=11, font="Helvetica-Bold", font_color=navy,
    background_color=HexColor("DFEEEB"), padding_top=10, padding_bottom=10,
    padding_left=10, padding_right=10, margin_bottom=18))
```

### Step 6: Put the unprocessed files in a manual review queue

The last part of the one-page report displays the same follow-up list as the CSV file. One column identifies the invoice and the other explains why it requires attention. We use the same style as the earlier table, with a warm background for exceptions. If no review entries exist, the table instead shows a friendly message; it never creates a table with no content rows.

The footnote reminds the accounts-payable reader that the report is a screening tool, not a payment approval. An arithmetic match does not prove that the supplier, prices, quantities or delivery details are correct, and a document may still be missing rows. `PDF.write` saves the new report in the article folder. The program also prints the number of rows and files needing manual review so you can quickly check the run from the terminal.

[`snippet_31_06.py`](snippet_31_06.py)

```python
layout.append_layout_element(Paragraph("Manual review queue", font_size=17,
    font="Helvetica-Bold", font_color=navy, margin_bottom=8))
queue = FixedColumnWidthTable(number_of_rows=1 + max(1, len(reviews)),
    number_of_columns=2, column_widths=[4, 6], margin_bottom=18)
for heading in ("Invoice", "Reason to review"):
    queue.append_layout_element(Table.TableCell(Paragraph(
        heading, font_size=10, font="Helvetica-Bold", font_color=white),
        background_color=navy))
for filename, reason in reviews or [("None", "All detected rows passed the checks")]:
    for value in (filename, reason):
        queue.append_layout_element(Table.TableCell(Paragraph(
            value, font_size=11, font_color=warning if reviews else teal),
            background_color=HexColor("FDF0E4" if reviews else "DFEEEB")))
queue.set_padding_on_all_cells(padding_bottom=10, padding_left=8,
                              padding_right=8, padding_top=10)
layout.append_layout_element(queue.no_borders())
layout.append_layout_element(Paragraph(
    "Keep the source invoices. Use line_items.csv to inspect the detected rows "
    "and review_queue.csv to follow up. Do not treat this arithmetic check as payment approval.",
    font_size=10, font_color=muted, margin_bottom=8))
layout.append_layout_element(Paragraph("TRAINING DATA ONLY  /  All amounts in EUR",
    font_size=9, font_color=teal, font="Helvetica-Bold"))
PDF.write(what=report, where_to=folder / "output.pdf")
print(f"Saved {len(line_items)} detected rows; {len(review_files)} files need review.")
```

## Run the complete example

From this article’s directory, run:

```bash
python main.py
```

Open [output.pdf](output.pdf), [line_items.csv](line_items.csv) and [review_queue.csv](review_queue.csv). You should see five detected product rows from Cedar and Harbor. The printed total of those rows is EUR 216.50; the recalculated total is EUR 213.50. Packing tape on Harbor's invoice is printed as EUR 31.50, but 10 × EUR 2.85 equals EUR 28.50. Both Harbor's mismatch and Lake's borderless table are listed for manual review. Cedar's rows agree with the printed amounts. Lake's EUR 47.00 is not part of the detected-row totals.

Run the program again whenever you want: it replaces the two generated CSV files and summary PDF without modifying the input invoices.

## Take it further

Try including a second bordered invoice with different quantities but the same four-column layout. Check that the new rows appear in the CSV. For a real workflow, add explicitly recognized layouts from other suppliers, compare accepted rows with the corresponding purchase orders, and have a person review documents with no matching grid or any conflicting data. Keep the original PDFs with each review record. Borderless and image-based invoices require separate methods; do not silently treat them as zero-value documents.

## Want to learn more?

If you want to learn more, check out the [borb examples](https://github.com/borb-pdf/borb_examples), the [borb source code](https://github.com/borb-pdf/borb), and the [other articles in this collection](../README.md).
