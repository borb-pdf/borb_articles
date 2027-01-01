import csv
from pathlib import Path
from borb.pdf import Document, Page, PDF, Paragraph, HexColor, SingleColumnLayout

folder = Path(__file__).resolve().parent
with (folder / "volunteers.csv").open(encoding="utf-8", newline="") as source:
    volunteers = list(csv.DictReader(source))
