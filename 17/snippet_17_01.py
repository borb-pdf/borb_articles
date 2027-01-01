from pathlib import Path
from borb.pdf import (
    Chunk, ChunkWithURL, Document, FixedColumnWidthTable, HexColor, Image,
    LayoutElement, Page, Paragraph, PDF, SingleColumnLayout, Table, ThreeDAnnotation,
)

folder = Path(__file__).resolve().parent
model = folder / "borb-logo.u3d"
poster = folder / "borb-logo-poster.png"
output = folder / "output.pdf"

# A fictional exhibition, using borb's own published mascot model.
exhibit = {
    "name": "Borb in the round",
    "number": "DT-017",
    "collection": "Design & digital craft",
    "description": (
        "A bright, rounded character built from a handful of expressive shapes. "
        "Seen from another angle, the little wings, tail and feet give the "
        "familiar flat logo an unexpected sense of volume."
    ),
}
