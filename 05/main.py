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
