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
