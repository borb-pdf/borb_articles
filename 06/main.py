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

def product_photo(item):
    # The CSV identifies a real photograph bundled with this example.
    return Image(HERE / item["photo"], size=(220, 133),
                 horizontal_alignment=LayoutElement.HorizontalAlignment.MIDDLE)

INK = HexColor("233F39")
MUTED = HexColor("62756F")
PALE = HexColor("F4F4ED")
WHITE = HexColor("FFFFFF")
document = Document()


def text(value, size=11, color=INK, bold=False, **style):
    return Paragraph(str(value), font_size=size, font_color=color,
                     font="Helvetica-Bold" if bold else "Helvetica", **style)


def collection_page(category):
    page = Page()
    document.append_page(page)
    layout = SingleColumnLayout(page, margin_left=38, margin_right=38,
                                margin_top=38, margin_bottom=38)
    layout.append_layout_element(text("A L D E R   &   C O A S T", 13, MUTED, True))
    layout.append_layout_element(text(f"{category} collection", 32, INK, True))
    layout.append_layout_element(text("TRADE CATALOG / JANUARY 2027 EDITION", 10, MUTED,
                                      margin_top=4, margin_bottom=10))
    return layout

def product_card(item):
    # One row for the image and a short row for each piece of product information.
    card = FixedColumnWidthTable(number_of_rows=5, number_of_columns=2,
                                 background_color=PALE)
    for element in (product_photo(item), text(item["sku"], 9, MUTED, True),
                    text(item["name"], 16, INK, True), text(item["description"], 11, MUTED)):
        card.append_layout_element(Table.TableCell(
            element, column_span=2, padding_left=8, padding_right=8,
            padding_top=5, padding_bottom=5))
    available = item["in_stock"] > 0
    status = f'{item["in_stock"]} IN STOCK' if available else "OUT OF STOCK"
    card.append_layout_element(Table.TableCell(
        text(status, 9, INK, True), background_color=HexColor("DCEBDF" if available else "F3DFD2"),
        padding_left=8, padding_right=8, padding_top=8, padding_bottom=8))
    card.append_layout_element(Table.TableCell(
        text(price(item["price_cents"]), 12, INK, True,
             text_alignment=LayoutElement.TextAlignment.RIGHT),
        padding_left=5, padding_right=8, padding_top=8, padding_bottom=8))
    return card.no_borders()

page_number = 0
for category, items in sorted(groups.items()):
    for start in range(0, len(items), 4):
        page_number += 1
        layout = collection_page(category)
        batch = items[start:start + 4]
        grid = FixedColumnWidthTable(number_of_rows=(len(batch) + 1) // 2,
                                     number_of_columns=2)
        for item in batch:
            grid.append_layout_element(Table.TableCell(
                product_card(item), padding_left=6, padding_right=6,
                padding_top=7, padding_bottom=7))
        if len(batch) % 2:
            grid.append_layout_element(Space(size=(1, 1)))
        layout.append_layout_element(grid.no_borders())
        layout.append_layout_element(text(
            f"Sample photos and fictional prices / Stock subject to change / PAGE {page_number:02d}",
            9, MUTED))

PDF.write(what=document, where_to=HERE / "output.pdf")
assert document.get_number_of_pages() == page_number
