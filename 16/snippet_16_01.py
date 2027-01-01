from pathlib import Path
import json
from pprint import pformat

from borb.pdf import (
    CodeSnippet, Document, FixedColumnWidthTable, Heading, HexColor,
    Mermaid, Page, Paragraph, PDF, Shape, Table,
)

HERE = Path(__file__).resolve().parent
specification_file = HERE / "api_spec.json"
spec = json.loads(specification_file.read_text(encoding="utf-8"))
endpoints = spec["endpoints"]

W, H = 595, 842
DARK = "16283A"
INK = "263848"
MUTED = "627485"
TEAL = "14877C"
PALE = "E7F4F0"
WHITE = "FFFFFF"
