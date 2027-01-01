from pathlib import Path
import csv
from io import BytesIO
import segno
from urllib.parse import quote

from borb.pdf import Chunk, Document, HexColor, Image, LayoutElement, Page, PDF, Shape

HERE = Path(__file__).resolve().parent
with (HERE / "roster.csv").open(newline="", encoding="utf-8") as file:
    roster = list(csv.DictReader(file))

ids = [row["certificate_id"] for row in roster]
if len(ids) != len(set(ids)) or not all(ids):
    raise ValueError("Certificate IDs must be present and unique")

base_url = "https://verify.example.invalid/certificate/"
for row in roster:
    row["verification_url"] = base_url + quote(row["certificate_id"], safe="")

WIDTH, HEIGHT = 842, 595
NAVY = "233A54"
GOLD = "AF8C4B"
CREAM = "F9F6EE"
WHITE = "FFFFFF"
MUTED = "627080"
document = Document()

def box(top, x, w, h):
    return (x, HEIGHT - top - h, w, h)

def rect(page, x, top, w, h, color):
    Shape(
        coordinates=[(0, 0), (w, 0), (w, h), (0, h), (0, 0)],
        fill_color=HexColor(color), stroke_color=HexColor(color),
    ).paint(box(top, x, w, h), page)

def text(page, value, x, top, w, size, color=NAVY, font="Helvetica", center=True):
    element = Chunk(
        str(value), font=font, font_size=size, font_color=HexColor(color),
        horizontal_alignment=LayoutElement.HorizontalAlignment.MIDDLE
        if center else LayoutElement.HorizontalAlignment.LEFT,
    )
    element.paint(box(top, x, w, size + 8), page)

def template():
    page = Page(width_in_points=WIDTH, height_in_points=HEIGHT)
    document.append_page(page)
    rect(page, 0, 0, WIDTH, HEIGHT, CREAM)
    rect(page, 18, 18, WIDTH - 36, HEIGHT - 36, NAVY)
    rect(page, 23, 23, WIDTH - 46, HEIGHT - 46, CREAM)
    rect(page, 30, 30, WIDTH - 60, HEIGHT - 60, GOLD)
    rect(page, 32, 32, WIDTH - 64, HEIGHT - 64, CREAM)
    for x in (47, WIDTH - 55):
        for y in (47, HEIGHT - 55):
            rect(page, x, y, 8, 8, GOLD)
    text(page, "N O R T H L I N E   /   S T U D I O   A C A D E M Y",
         60, 65, 722, 12, NAVY, "Helvetica-Bold")
    text(page, "Certificate of completion", 60, 104, 722, 35, NAVY, "Times-Roman")
    rect(page, 315, 156, 212, 2, GOLD)
    return page

def certificate(row):
    page = template()
    text(page, "This example recognizes", 60, 190, 722, 13, MUTED)
    text(page, row["name"], 60, 218, 722, 43, NAVY, "Times-Bold")
    rect(page, 188, 280, 466, 1, GOLD)
    text(page, "for completing the course", 60, 301, 722, 13, MUTED)
    text(page, row["course"], 60, 325, 722, 23, NAVY, "Helvetica-Bold")
    text(page, f'{row["hours"]} learning hours  |  Completed {row["date"]}',
         60, 368, 722, 13)
    text(page, "ACADEMY RECORD", 66, 438, 215, 10, MUTED, "Helvetica-Bold", False)
    text(page, row["certificate_id"], 66, 460, 250, 16, NAVY, "Helvetica-Bold", False)
    text(page, "Demo reference only", 66, 487, 250, 10, MUTED, center=False)
    rect(page, 668, 418, 106, 106, WHITE)
    qr_image = BytesIO()
    segno.make_qr(row["verification_url"]).save(qr_image, kind="png", scale=8, border=4)
    Image(qr_image.getvalue(), size=(106, 106)).paint(box(418, 668, 106, 106), page)
    text(page, "DEMO QR LINK", 655, 529, 132, 9, MUTED, "Helvetica-Bold")
    text(page, "FICTIONAL SAMPLE  /  NOT AN OFFICIAL CREDENTIAL",
         140, 542, 500, 10, MUTED, "Helvetica-Bold")

for row in roster:
    certificate(row)

PDF.write(what=document, where_to=HERE / "output.pdf")
assert document.get_number_of_pages() == len(roster)

fields = ["certificate_id", "name", "course", "hours", "date", "verification_url"]
with (HERE / "manifest.csv").open("w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()
    writer.writerows(roster)

print(f"Created {len(roster)} certificates and the matching manifest.")
