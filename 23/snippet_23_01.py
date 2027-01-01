import json
from pathlib import Path

import numpy as np
from PIL import Image as PILImage, ImageDraw, ImageFilter
from borb.pdf import Chunk, Document, HexColor, Image, Page, Paragraph, PDF, Shape

HERE = Path(__file__).resolve().parent
ASSETS = HERE / "gallery"
ASSETS.mkdir(exist_ok=True)
manifest = ASSETS / "collection.json"
collection = [
    {"file": "dawn.jpg", "title": "Before the world wakes", "location": "Fictional alpine lake", "caption": "A band of golden light over blue ridges. An exercise in quiet composition and negative space.", "seed": 13, "sky": [245, 180, 122], "water": [46, 88, 112]},
    {"file": "mist.jpg", "title": "A thousand shades of blue", "location": "Fictional coastal range", "caption": "Layers of distant peaks dissolve into the morning mist, giving the foreground a sense of scale.", "seed": 29, "sky": [177, 205, 215], "water": [49, 104, 119]},
    {"file": "dusk.jpg", "title": "The last light", "location": "Fictional highland valley", "caption": "A copper sunset and dark ridges reflected in the water. A study in warm and cool colour contrast.", "seed": 41, "sky": [223, 130, 113], "water": [63, 66, 104]},
]
if not manifest.exists():
    manifest.write_text(json.dumps(collection, indent=2), encoding="utf-8")
