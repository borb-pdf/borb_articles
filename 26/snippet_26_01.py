from pathlib import Path
from borb.pdf import (
    Document, Page, PDF, Paragraph, SingleColumnLayout,
    FixedColumnWidthTable, HexColor, LayoutElement,
)

client = "Maple Lane Studio"
invoice_number = "INV-001"
services = [
    ("Website consultation", 3, 80),
    ("Content review", 2, 65),
    ("Training session", 1, 120),
]
