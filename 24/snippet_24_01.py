import json
from pathlib import Path

from PIL import Image as PILImage, ImageOps
from borb.pdf import (Document, FixedColumnWidthTable, HexColor, Image,
    Page, Paragraph, PDF, SingleColumnLayout, Table)

HERE = Path(__file__).resolve().parent
RECIPES = HERE / "recipes.json"
recipes = json.loads(RECIPES.read_text(encoding="utf-8"))
SERVINGS = 4
