from pathlib import Path
import csv
import re

from borb.pdf import (
    Document, FixedColumnWidthTable, HexColor, Paragraph, Page, PDF,
    SingleColumnLayout, Table,
)
from borb.pdf.toolkit.pipeline import Pipeline
from borb.pdf.toolkit.source.operator.source import Source
from borb.pdf.toolkit.sink.get_text import GetText

HERE = Path(__file__).resolve().parent
QUOTE_DIR = HERE / "quotes"
QUOTE_DIR.mkdir(exist_ok=True)

# The buyer needs 24 docking stations within 10 working days.
quantity = 24
budget = 3600
deadline = 10
minimum_warranty = 24
offers = [
    dict(name="Northstar Supply", reference="NS-1042", unit=129,
         shipping=45, lead=7, warranty=36),
    dict(name="Beacon Office", reference="BO-3081", unit=118,
         shipping=20, lead=14, warranty=24),
    dict(name="Harbor Systems", reference="HS-5520", unit=136,
         shipping=0, lead=5, warranty=36),
]

NAVY = "162B40"
TEAL = "007F80"
GRAY = "64788A"
PALE = "EAF4F3"
WHITE = "FFFFFF"
INK = "263847"
