from pathlib import Path
import csv
from borb.pdf import (
    Chunk, Document, FixedColumnWidthTable, HexColor, Page, Paragraph, PDF,
    SingleColumnLayout, Table,
)
from borb.pdf import Pipeline, Sink, Source
from borb.pdf.toolkit.source.event.text_event import TextEvent

folder = Path(__file__).resolve().parent
sample_dir = folder / "sample_documents"
sample_dir.mkdir(exist_ok=True)

# The fictional Northline company has a deliberately simple style guide.
brand = {
    "heading": ("Helvetica-Bold", 24, "174E67"),
    "body": ("Helvetica", 12, "303B44"),
}
samples = [
    ("01-welcome.pdf", "Welcome to Northline", brand["heading"], brand["body"]),
    ("02-services.pdf", "Our services", ("Helvetica-Bold", 24, "BD493B"), brand["body"]),
    ("03-pricing.pdf", "Pricing notes", brand["heading"], ("Helvetica", 10, "303B44")),
    ("04-support.pdf", "Support guide", ("Times-Bold", 24, "174E67"), brand["body"]),
]
