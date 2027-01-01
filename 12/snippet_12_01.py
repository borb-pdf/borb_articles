from pathlib import Path
from collections import Counter
import csv

from borb.pdf import (
    Chunk, Document, DropDownList, HexColor, Page, Paragraph,
    PDF, Shape, TextBox,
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
WIDTH, HEIGHT = 595, 842
INK = HexColor("23364B")
VIOLET = HexColor("674CA2")
PALE = HexColor("F0EAF8")
MUTED = HexColor("627082")
WHITE = HexColor("FFFFFF")
GRAY = HexColor("F2F4F7")

def text(page, value, x, top, size=12, color=INK, bold=False, width=515):
    Chunk(value, font="Helvetica-Bold" if bold else "Helvetica",
          font_size=size, font_color=color).paint(
        (x, HEIGHT - top - size - 4, width, size + 4), page)

def block(page, x, top, width, height, color):
    Shape([(0, 0), (width, 0), (width, height), (0, height), (0, 0)],
          fill_color=color, stroke_color=None).paint(
        (x, HEIGHT - top - height, width, height), page)
