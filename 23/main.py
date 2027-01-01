import json
from pathlib import Path

from PIL import Image as PILImage
from borb.pdf import (Document, FixedColumnWidthTable, HexColor, Image,
    LayoutElement, Page, Paragraph, PDF, SingleColumnLayout, Table)

HERE = Path(__file__).resolve().parent
ASSETS = HERE / "gallery"
manifest = ASSETS / "collection.json"

items = json.loads(manifest.read_text(encoding="utf-8"))
if not items:
    raise ValueError("The portfolio needs at least one entry.")

# Keep images in proportion, even when portrait and landscape photos are mixed.
def photo(item, max_width, max_height):
    path = ASSETS / item["file"]
    with PILImage.open(path) as original:
        ratio = min(max_width / original.width, max_height / original.height)
        size = (max(1, round(original.width * ratio)),
                max(1, round(original.height * ratio)))
    return Image(path, size=size,
                 horizontal_alignment=LayoutElement.HorizontalAlignment.MIDDLE)

INK = HexColor("16323A")
MUTED = HexColor("63736F")
ACCENT = HexColor("A86C44")
PALE = HexColor("F7F2E9")

portfolio = Document()
for number, item in enumerate(items, 1):
    page = Page()
    portfolio.append_page(page)
    layout = SingleColumnLayout(page, margin_top=40, margin_bottom=40,
                                margin_left=48, margin_right=48)
    layout.append_layout_element(Paragraph("SOLSTICE  /  VISUAL STUDIES",
        font_size=10, font="Helvetica-Bold", font_color=ACCENT, margin_bottom=6))
    layout.append_layout_element(Paragraph("Light & landscape", font_size=34,
        font="Times-Roman", font_color=INK, margin_top=6, margin_bottom=6))
    layout.append_layout_element(Paragraph("Portfolio demonstration  |  Unsplash sample photographs",
        font_size=10, font_color=MUTED, margin_bottom=16))

    layout.append_layout_element(photo(item, 499, 345))
    layout.append_layout_element(Paragraph(f"STUDY {number:02d}", font_size=10,
        font="Helvetica-Bold", font_color=ACCENT, margin_top=16, margin_bottom=4))
    layout.append_layout_element(Paragraph(item["title"], font_size=26,
        font="Times-Roman", font_color=INK, margin_top=4, margin_bottom=5))
    layout.append_layout_element(Paragraph(item["caption"], font_size=13,
        font_color=INK, margin_bottom=6))
    layout.append_layout_element(Paragraph(
        f"Photograph by {item['photographer']} / Unsplash", font_size=10,
        font_color=MUTED, margin_bottom=14))

    # A borderless table keeps the three thumbnails side by side.
    contact_strip = FixedColumnWidthTable(number_of_rows=1,
        number_of_columns=min(3, len(items)), margin_bottom=8)
    for other in items[:3]:
        contact_strip.append_layout_element(Table.TableCell(photo(other, 151, 94),
            background_color=PALE, padding_left=4, padding_right=4,
            padding_top=4, padding_bottom=4))
    layout.append_layout_element(contact_strip.no_borders())
    layout.append_layout_element(Paragraph(
        f"DEMO COLLECTION  /  {number:02d} of {len(items):02d}",
        font_size=9, font_color=MUTED))

PDF.write(what=portfolio, where_to=HERE / "output.pdf")
assert portfolio.get_number_of_pages() == len(items)
print(f"Built a {len(items)}-page portfolio from {manifest.name}.")
