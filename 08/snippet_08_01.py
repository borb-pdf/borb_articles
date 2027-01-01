from pathlib import Path
from borb.pdf import (
    Chunk, Document, DropDownList, Heading, HexColor, Mermaid, Page, Paragraph,
    PDF, Shape, TableOfContents, TextBox,
)

HERE = Path(__file__).resolve().parent
WIDTH, HEIGHT = 595, 842
INK = "203B4C"
TEAL = "087D78"
LIGHT = "E9F4F2"
GREY = "687A83"
WHITE = "FFFFFF"

document = Document()
cover = Page(width_in_points=WIDTH, height_in_points=HEIGHT)
contents = TableOfContents(
    width_in_points=WIDTH, height_in_points=HEIGHT,
    table_of_contents_title="Your first-week handbook",
    table_of_contents_font_color=HexColor(TEAL),
    table_of_contents_font_size=25,
)
plan = Page(width_in_points=WIDTH, height_in_points=HEIGHT)
access = Page(width_in_points=WIDTH, height_in_points=HEIGHT)
checkin = Page(width_in_points=WIDTH, height_in_points=HEIGHT)
for page in (cover, contents, plan, access, checkin):
    document.append_page(page)

def box(top, x, w, h):
    return (x, HEIGHT - top - h, w, h)

def rect(page, x, top, w, h, color):
    Shape(
        coordinates=[(0, 0), (w, 0), (w, h), (0, h), (0, 0)],
        fill_color=HexColor(color), stroke_color=HexColor(color),
    ).paint(box(top, x, w, h), page)

def text(page, value, x, top, w, size=12, color=INK, bold=False):
    Chunk(
        str(value), font="Helvetica-Bold" if bold else "Helvetica",
        font_size=size, font_color=HexColor(color),
    ).paint(box(top, x, w, size + 8), page)

def paragraph(page, value, x, top, w, h, size=11, color=INK):
    Paragraph(value, font_size=size, font_color=HexColor(color),
              multiplied_leading=1.35).paint(box(top, x, w, h), page)

def footer(page, number):
    rect(page, 40, 794, 515, 1, TEAL)
    text(page, "NORTHLINE STUDIO   /   TEAM HANDBOOK   /   FICTIONAL EXAMPLE",
         40, 806, 495, 8, GREY)
    text(page, str(number), 541, 804, 40, 10, INK, True)

def chapter(page, title, subtitle, number):
    rect(page, 0, 0, WIDTH, 117, LIGHT)
    text(page, "NORTHLINE STUDIO   /   START HERE", 40, 20, 515, 10, TEAL, True)
    Heading(title, font_size=26, font_color=HexColor(INK), outline_level=0).paint(
        box(43, 40, 515, 40), page)
    text(page, subtitle, 40, 87, 515, 11, INK)
    rect(page, 0, 115, WIDTH, 2, TEAL)
    footer(page, number)
