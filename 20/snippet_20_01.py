from pathlib import Path
from dataclasses import dataclass
import csv
import subprocess
from tempfile import TemporaryDirectory
from PIL import Image as PILImage
from borb.pdf import (
    Chunk, Document, FixedColumnWidthTable, GetText, HexColor, Image,
    Page, Paragraph, PDF, Pipeline, SingleColumnLayout, Source, Table,
)

folder = Path(__file__).resolve().parent
reference_dir = folder / "reference"
candidate_dir = folder / "candidate"
reference_dir.mkdir(exist_ok=True)
candidate_dir.mkdir(exist_ok=True)

# This modest, fully synthetic corpus represents three document layouts.
@dataclass(frozen=True)
class Case:
    slug: str
    title: str
    detail: str
    value: str


cases = [
    Case("statement", "Service statement", "Reference ST-1002", "EUR 1,250.00"),
    Case("delivery", "Delivery note", "Reference DN-1003", "24 units"),
    Case("certificate", "Training certificate", "Reference TR-1004", "Completed"),
]
