from pathlib import Path
from collections import Counter
import csv

from borb.pdf import (
    Document, DropDownList, HexColor, Page, Paragraph,
    PDF, TextBox, FixedColumnWidthTable, SingleColumnLayout, Table, ProgressBar,
)
from pypdf import PdfReader, PdfWriter

OUTPUT = Path(__file__).resolve().parent
RESPONSES = OUTPUT / "responses"
RESPONSES.mkdir(exist_ok=True)
choices = ["Select a workshop", "Python basics", "Data visualization", "Testing"]
samples = [
    dict(name="Avery Stone", team="Operations", workshop="Python basics", available=True),
    dict(name="Riley Brooks", team="Engineering", workshop="Testing", available=True),
    dict(name="Morgan Chen", team="Analytics", workshop="Data visualization", available=True),
    dict(name="Sam Patel", team="Operations", workshop="Python basics", available=False),
]

INK = HexColor("23364B")
VIOLET = HexColor("674CA2")
PALE = HexColor("F0EAF8")
MUTED = HexColor("627082")
WHITE = HexColor("FFFFFF")
GRAY = HexColor("F2F4F7")


def title_banner(title, subtitle):
    table = FixedColumnWidthTable(3, 1, background_color=INK)
    for value, size, bold in [
        ("NORTHSTAR / LEARNING WEEK", 12, True),
        (title, 30, True),
        (subtitle, 11, False),
    ]:
        table.append_layout_element(Table.TableCell(
            Paragraph(value, font_size=size, font_color=WHITE,
                      font="Helvetica-Bold" if bold else "Helvetica"),
            padding_top=10, padding_bottom=10, padding_left=16, padding_right=16,
        ))
    return table.no_borders()
