from pathlib import Path
from PIL import Image as PILImage, ImageDraw

from borb.pdf import ChunkWithURL, Document, HexColor, Image, Page, Paragraph, PDF, Shape

HERE = Path(__file__).resolve().parent
W, H = 595, 842
listings = [
    {
        "reference": "HL-021",
        "name": "The Linden House",
        "area": "Westwood Gardens",
        "price": 385000,
        "size": 142,
        "beds": 3,
        "baths": 2,
        "description": (
            "A compact contemporary home with an open-plan kitchen and living "
            "room, a separate study and a sheltered rear terrace. Large "
            "windows overlook the garden."
        ),
        "features": ["Open-plan living", "Dedicated study", "Private garden"],
        "nearby": [("Rail station", "0.8 km"), ("Local shops", "0.4 km"),
                   ("Park entrance", "0.3 km")],
        "wall": "#DFD5BD",
        "roof": "#3A4B44",
        "url": "https://example.org/properties/HL-021",
    },
    {
        "reference": "HL-022",
        "name": "Alder Court",
        "area": "Riverside Quarter",
        "price": 420000,
        "size": 158,
        "beds": 4,
        "baths": 2,
        "description": (
            "A two-storey family home with a generous living area, a utility "
            "room and a quiet upstairs workspace. A covered entrance opens "
            "onto a planted courtyard."
        ),
        "features": ["Four bedrooms", "Upstairs workspace", "Covered entrance"],
        "nearby": [("Rail station", "1.1 km"), ("Local shops", "0.2 km"),
                   ("Park entrance", "0.6 km")],
        "wall": "#E1C0A2",
        "roof": "#46556A",
        "url": "https://example.org/properties/HL-022",
    },
]
CREAM = "F8F5EC"
FOREST = "24413C"
INK = "2E403D"
MUTED = "62736B"
BRASS = "B5844F"
