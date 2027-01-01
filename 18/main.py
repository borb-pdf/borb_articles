from pathlib import Path
import csv
from borb.pdf import Chunk, Document, HexColor, Page, Paragraph, PDF, Shape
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

def write_sample(filename, headline, heading_style, body_style):
    document = Document()
    page = Page()
    document.append_page(page)
    for value, box, style in [
        (headline, (48, 720, 499, 42), heading_style),
        ("Practical information for Northline customers.", (48, 660, 499, 24), body_style),
        ("Contact your team for additional details.", (48, 630, 499, 24), body_style),
    ]:
        font, size, color = style
        Chunk(
            value, font=font, font_size=size, font_color=HexColor(color)
        ).paint(box, page)
    PDF.write(what=document, where_to=sample_dir / filename)


for sample in samples:
    write_sample(*sample)

class TextStyles(Sink):
    """Collect the appearance of each printed line."""

    def __init__(self):
        super().__init__()
        self.lines = []

    def process(self, event):
        if not isinstance(event, TextEvent) or not event.get_text().strip():
            return
        color = event.get_font_color()
        if color is None:
            return

        self.lines.append({
            "text": event.get_text(),
            "top": event.get_y(),
            "font": str(event.get_font().get("BaseFont", "")),
            "size": round(event.get_font_size()),
            "color": color.to_rgb_color().to_hex_str().lstrip("#").upper(),
        })

    def get_output(self):
        return self.lines


findings = []
for filename, *_ in samples:
    document = PDF.read(sample_dir / filename)
    if document is None:
        raise ValueError(f"Cannot open {filename}")
    lines = Pipeline([Source(), TextStyles()]).process(document)
    if not lines:
        raise ValueError(f"No text found in {filename}")

    # In Northline's template, the uppermost printed line is the heading.
    heading_top = max(line["top"] for line in lines)
    issues = set()
    for line in lines:
        role = "heading" if line["top"] > heading_top - 4 else "body"
        for key, expected in zip(("font", "size", "color"), brand[role]):
            # PDF colour channels can be rounded by one or two RGB levels.
            if key == "color":
                difference = max(
                    abs(int(line[key][i:i+2], 16) - int(expected[i:i+2], 16))
                    for i in (0, 2, 4)
                )
                matches = difference <= 2
            else:
                matches = line[key] == expected
            if not matches:
                issues.add(f"{role.title()} {key}: {line[key]} (expected {expected})")
    findings.append((filename, sorted(issues)))

report = Document()
page = Page()
report.append_page(page)

ink = HexColor("233C46")
muted = HexColor("526871")
teal = HexColor("174E67")
paper = HexColor("F4F7F7")
green = HexColor("1E7860")
orange = HexColor("AB492D")


def rectangle(x, y, w, h, color):
    Shape(
        coordinates=[(0, 0), (w, 0), (w, h), (0, h), (0, 0)],
        fill_color=color,
    ).paint((x, y, w, h), page)


def text(value, x, y, w, size=12, color=ink, bold=False):
    Chunk(
        value, font_size=size, font_color=color,
        font="Helvetica-Bold" if bold else "Helvetica",
    ).paint((x, y, w, size + 8), page)


rectangle(0, 0, 595, 842, paper)
rectangle(0, 701, 595, 141, teal)
text("NORTHLINE     /     DESIGN OPERATIONS", 42, 789, 515, 11, HexColor("C6E2E9"), True)
text("Brand health check", 42, 737, 515, 34, HexColor("FFFFFF"), True)
text("A four-document sample audit", 42, 712, 515, 12, HexColor("FFFFFF"))

passed = sum(not issues for _, issues in findings)
for x, number, label in [
    (42, len(findings), "FILES CHECKED"),
    (217, passed, "ON BRAND"),
    (392, len(findings) - passed, "NEED REVIEW"),
]:
    rectangle(x, 580, 161, 98, HexColor("FFFFFF"))
    text(str(number), x + 14, 622, 130, 35, teal, True)
    text(label, x + 14, 592, 145, 10, muted, True)

text("What needs fixing?", 42, 537, 515, 22, ink, True)
for index, (filename, issues) in enumerate(findings):
    y = 436 - index * 84
    rectangle(42, y, 511, 73, HexColor("FFFFFF"))
    status_color = orange if issues else green
    rectangle(42, y, 5, 73, status_color)
    text(filename, 56, y + 42, 365, 12, ink, True)
    text("REVIEW" if issues else "PASS", 470, y + 42, 78, 10, status_color, True)
    Paragraph(
        "; ".join(issues) if issues else "All checked text matches the style guide.",
        font_size=11, font_color=muted, multiplied_leading=1.2,
    ).paint((56, y + 5, 482, 34), page)

text("Approved heading", 42, 158, 250, 11, ink, True)
rectangle(42, 116, 35, 35, teal)
text("Helvetica-Bold 24 / #174E67", 86, 126, 205, 10, muted)
text("Approved body", 311, 158, 250, 11, ink, True)
rectangle(311, 116, 35, 35, HexColor("303B44"))
text("Helvetica 12 / #303B44", 355, 126, 198, 10, muted)
Paragraph(
    "Scope: checks printed text in the known company template. "
    "Photographs, diagrams and logos are outside this review.",
    font_size=10, font_color=muted, multiplied_leading=1.2,
).paint((42, 40, 511, 48), page)

with (folder / "findings.csv").open("w", newline="", encoding="utf-8") as handle:
    writer = csv.writer(handle)
    writer.writerow(["filename", "result", "issues"])
    for filename, issues in findings:
        writer.writerow([filename, "review" if issues else "pass", "; ".join(issues)])

report.append_file("findings.csv", (folder / "findings.csv").read_bytes())
PDF.write(what=report, where_to=folder / "output.pdf")

# Three controlled examples each violate a different rule.
assert [len(issues) for _, issues in findings] == [0, 1, 1, 1], findings
print(f"Reviewed {len(findings)} files: {passed} passed.")
