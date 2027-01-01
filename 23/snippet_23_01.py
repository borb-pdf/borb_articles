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
