from pathlib import Path
import csv
from collections import defaultdict
from PIL import Image as PillowImage, ImageDraw

from borb.pdf import Chunk, Document, HexColor, Image, Page, Paragraph, PDF, Shape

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

def illustration(item):
    image = PillowImage.new("RGB", (480, 300), "#E9E8E1")
    draw = ImageDraw.Draw(image)
    color = item["color"]
    dark = "#344B47"
    pale = "#F5F2E8"
    draw.ellipse((118, 231, 366, 260), fill="#D1D1C9")
    kind = item["kind"]
    if kind == "mug":
        draw.ellipse((275, 100, 368, 201), fill=dark)
        draw.ellipse((296, 118, 346, 182), fill="#E9E8E1")
        draw.rounded_rectangle((128, 69, 299, 233), radius=25, fill=color)
        draw.ellipse((129, 58, 299, 95), fill=dark)
        draw.ellipse((149, 66, 279, 87), fill="#AE7B59")
    elif kind == "notebook":
        draw.polygon([(139, 55), (339, 65), (328, 239), (128, 225)], fill=dark)
        draw.polygon([(138, 50), (337, 59), (326, 226), (126, 216)], fill=color)
        draw.line((165, 54, 153, 217), fill=pale, width=5)
        draw.rounded_rectangle((191, 99, 289, 133), radius=6, fill=pale)
    elif kind == "lamp":
        draw.ellipse((150, 220, 330, 247), fill=dark)
        draw.rectangle((231, 103, 250, 230), fill=dark)
        draw.polygon([(160, 70), (320, 70), (349, 154), (131, 154)], fill=color)
        draw.ellipse((131, 142, 349, 169), fill="#F4D5A1")
    elif kind == "tray":
        draw.polygon([(103, 130), (327, 83), (374, 178), (150, 225)], fill=dark)
        draw.polygon([(111, 121), (326, 78), (369, 168), (151, 212)], fill=color)
        draw.polygon([(135, 135), (311, 100), (344, 157), (165, 191)], fill="#F6EDDB")
        draw.line((230, 116, 256, 175), fill=color, width=7)
    elif kind == "bottle":
        draw.rounded_rectangle((176, 80, 304, 232), radius=24, fill=color)
        draw.rounded_rectangle((195, 53, 285, 96), radius=10, fill=dark)
        draw.rounded_rectangle((187, 129, 293, 175), radius=5, fill=pale)
        draw.line((202, 144, 278, 144), fill=dark, width=3)
    elif kind == "bag":
        draw.arc((180, 39, 300, 146), 180, 360, fill=dark, width=13)
        draw.rounded_rectangle((121, 93, 359, 239), radius=30, fill=color)
        draw.rounded_rectangle((174, 151, 304, 221), radius=9, fill="#CED0BE")
        draw.line((174, 159, 304, 159), fill=dark, width=4)
    elif kind == "pouch":
        draw.rounded_rectangle((98, 116, 382, 227), radius=32, fill=color)
        draw.line((121, 137, 359, 137), fill=dark, width=8)
        draw.ellipse((330, 140, 350, 163), outline=dark, width=5)
    elif kind == "organizer":
        draw.rounded_rectangle((136, 63, 345, 238), radius=25, fill=color)
        draw.rounded_rectangle((154, 81, 326, 219), radius=12, outline=dark, width=5)
        for y in (119, 160, 201):
            draw.line((176, y, 305, y), fill=pale, width=5)
    else:
        raise ValueError(f"Unknown product kind: {kind}")
    return image

WIDTH, HEIGHT = 595, 842
INK = "233F39"
MUTED = "62756F"
PALE = "F4F4ED"
WHITE = "FFFFFF"
document = Document()

def box(top, x, w, h):
    return (x, HEIGHT - top - h, w, h)

def rect(page, x, top, w, h, color):
    Shape(
        coordinates=[(0, 0), (w, 0), (w, h), (0, h), (0, 0)],
        fill_color=HexColor(color), stroke_color=HexColor(color),
    ).paint(box(top, x, w, h), page)

def text(page, value, x, top, w, size=11, color=INK, bold=False):
    Chunk(
        str(value), font="Helvetica-Bold" if bold else "Helvetica",
        font_size=size, font_color=HexColor(color),
    ).paint(box(top, x, w, size + 8), page)

def collection_page(category, page_number):
    page = Page(width_in_points=WIDTH, height_in_points=HEIGHT)
    document.append_page(page)
    rect(page, 0, 0, WIDTH, 125, INK)
    text(page, "A L D E R   &   C O A S T", 38, 21, 500, 12, "D4DFCC", True)
    text(page, f"{category} collection", 38, 48, 510, 30, WHITE, True)
    text(page, "TRADE CATALOG   /   JANUARY 2027 EDITION", 38, 96, 510, 10, WHITE)
    rect(page, 38, 793, 519, 1, INK)
    text(page, "Illustrative products and prices  /  Stock subject to change", 38, 806, 470, 9, MUTED)
    text(page, f"{page_number:02d}", 531, 805, 35, 10, INK, True)
    return page

def product_card(page, item, x, top):
    w = 250
    rect(page, x, top, w, 300, PALE)
    Image(illustration(item), size=(226, 141)).paint(box(top + 12, x + 12, 226, 141), page)
    text(page, item["sku"], x + 12, top + 164, 220, 9, MUTED, True)
    text(page, item["name"], x + 12, top + 182, 225, 15, INK, True)
    Paragraph(
        item["description"], font_size=10, font_color=HexColor(MUTED),
        multiplied_leading=1.2,
    ).paint(box(top + 207, x + 12, 225, 35), page)
    available = item["in_stock"] > 0
    shade = "DCEBDF" if available else "F3DFD2"
    rect(page, x + 12, top + 259, 108, 25, shade)
    text(page, f'{item["in_stock"]} IN STOCK' if available else "OUT OF STOCK",
         x + 18, top + 265, 100, 9, INK, True)
    text(page, price(item["price_cents"]), x + 132, top + 264, 110, 13, INK, True)

page_number = 0
for category, items in sorted(groups.items()):
    for start in range(0, len(items), 4):
        page_number += 1
        page = collection_page(category, page_number)
        for i, item in enumerate(items[start:start + 4]):
            x = 38 + (i % 2) * 269
            top = 143 + (i // 2) * 315
            product_card(page, item, x, top)

PDF.write(what=document, where_to=HERE / "output.pdf")
assert document.get_number_of_pages() == page_number
