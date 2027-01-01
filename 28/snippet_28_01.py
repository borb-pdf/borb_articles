from pathlib import Path
from borb.pdf import Document, HexColor, Page, Paragraph, PDF, SingleColumnLayout

HERE = Path(__file__).resolve().parent
sections = [
    ("agenda.pdf", "Meeting agenda"),
    ("progress.pdf", "Project progress"),
    ("decisions.pdf", "Decisions to make"),
]
