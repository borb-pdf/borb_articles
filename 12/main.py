from pathlib import Path
from collections import Counter
import csv

from borb.pdf import (
    Chunk, Document, DropDownList, HexColor, Page, Paragraph,
    PDF, Shape, TextBox,
)
from pypdf import PdfReader, PdfWriter

OUTPUT = Path(__file__).resolve().parent
RESPONSES = OUTPUT / "responses"
RESPONSES.mkdir(exist_ok=True)
choices = ["Select a workshop", "Python basics", "Data visualization", "Testing"]
samples = [
    dict(name="Avery Stone", team="Operations", workshop="Python basics", available=True),
    dict(name="Riley Brooks", team="Engineering", workshop="Testing", available=True),
    dict(name="Morgan Chen", team="Analytics", workshop="Data visualization", available=True),
    dict(name="Sam Patel", team="Operations", workshop="Python basics", available=False),
]
WIDTH, HEIGHT = 595, 842
INK = HexColor("23364B")
VIOLET = HexColor("674CA2")
PALE = HexColor("F0EAF8")
MUTED = HexColor("627082")
WHITE = HexColor("FFFFFF")
GRAY = HexColor("F2F4F7")

def text(page, value, x, top, size=12, color=INK, bold=False, width=515):
    Chunk(value, font="Helvetica-Bold" if bold else "Helvetica",
          font_size=size, font_color=color).paint(
        (x, HEIGHT - top - size - 4, width, size + 4), page)

def block(page, x, top, width, height, color):
    Shape([(0, 0), (width, 0), (width, height), (0, height), (0, 0)],
          fill_color=color, stroke_color=None).paint(
        (x, HEIGHT - top - height, width, height), page)

def add_application(document, answers):
    page = Page(width_in_points=WIDTH, height_in_points=HEIGHT)
    document.append_page(page)
    block(page, 0, 0, WIDTH, 144, INK)
    text(page, "NORTHSTAR / LEARNING WEEK", 40, 24, 13, WHITE, True)
    text(page, "Workshop application", 40, 51, 34, WHITE, True)
    text(page, "INTERNAL TRAINING / FICTIONAL EXAMPLE", 40, 110, 11, WHITE)
    Paragraph("Please enter your name and team, select one workshop and tell us whether you are available for the full session.",
              font_size=14, font_color=INK).paint((40, HEIGHT - 232, 515, 60), page)

    for label, field, top in [
        ("PARTICIPANT NAME", "name", 256), ("TEAM", "team", 346)
    ]:
        text(page, label, 40, top, 13, VIOLET, True)
        TextBox(field_name=field, font_size=15, border_color=VIOLET,
                padding_top=10, padding_bottom=10,
                value=str(answers.get(field, ""))).paint(
            (40, HEIGHT - top - 69, 515, 48), page
        )
    text(page, "PREFERRED WORKSHOP", 40, 436, 13, VIOLET, True)
    DropDownList(field_name="workshop", options=choices, font_size=15,
                 default_value=choices[0], value=str(answers.get("workshop", choices[0])),
                 border_color=VIOLET, padding_top=10, padding_bottom=10).paint(
        (40, HEIGHT - 505, 515, 48), page
    )
    block(page, 40, 551, 515, 75, PALE)
    text(page, "AVAILABLE FOR THE FULL WORKSHOP?", 54, 558, 12, VIOLET, True)
    availability = "Yes" if answers.get("available") else "No" if answers else "Select"
    DropDownList(field_name="available", options=["Select", "Yes", "No"],
                 default_value="Select", value=availability, font_size=13,
                 border_color=VIOLET, padding_top=5, padding_bottom=5).paint(
        (54, HEIGHT - 614, 487, 32), page
    )
    Paragraph("Save your completed form and send it back to the training organizer. Your selection is a request, not a confirmed booking.",
              font_size=12, font_color=MUTED).paint((40, HEIGHT - 718, 515, 65), page)
    text(page, "FICTIONAL DATA / Generated with borb", 40, 790, 10, MUTED)
    return page

blank = Document()
add_application(blank, {})
PDF.write(what=blank, where_to=OUTPUT / "application.pdf")

for i, response in enumerate(samples, 1):
    writer = PdfWriter(clone_from=OUTPUT / "application.pdf")
    answers = {**response, "available": "Yes" if response["available"] else "No"}
    writer.update_page_form_field_values(writer.pages[0], answers, auto_regenerate=False)
    with (RESPONSES / f"response-{i:02}.pdf").open("wb") as file:
        writer.write(file)

rows = []
for path in sorted(RESPONSES.glob("response-*.pdf")):
    fields = PdfReader(path).get_fields()
    assert fields is not None
    row = {
        key: str(fields[key].value)
        for key in ["name", "team", "workshop"]
    }
    selected = str(fields["available"].value)
    if selected not in ("Yes", "No"):
        raise ValueError(f"Missing availability answer in {path.name}")
    row["available"] = selected == "Yes"
    rows.append(row)

with (OUTPUT / "applications.csv").open("w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["name", "team", "workshop", "available"])
    writer.writeheader()
    writer.writerows(rows)

ready = sum(row["available"] for row in rows)
demand = Counter(row["workshop"] for row in rows if row["available"])
assert rows == samples

report = Document()
page = Page(width_in_points=WIDTH, height_in_points=HEIGHT)
report.append_page(page)
block(page, 0, 0, WIDTH, 144, INK)
text(page, "NORTHSTAR / LEARNING WEEK", 40, 27, 13, WHITE, True)
text(page, "Application dashboard", 40, 53, 32, WHITE, True)
text(page, "JUNE 2026  /  DEMO RESPONSES", 40, 108, 11, WHITE)

for i, (title, value) in enumerate([
    ("APPLICATIONS", len(rows)), ("AVAILABLE", ready), ("FOLLOW UP", len(rows) - ready)
]):
    x = 40 + 174 * i
    block(page, x, 172, 164, 95, PALE)
    text(page, title, x + 12, 185, 11, VIOLET, True)
    text(page, str(value), x + 12, 214, 30, INK, True)

text(page, "Who can attend?", 40, 302, 22, INK, True)
block(page, 40, 344, 515, 34, VIOLET)
for label, x in [("Name / team", 52), ("Requested workshop", 253), ("Availability", 450)]:
    text(page, label, x, 354, 10, WHITE, True)
for i, row in enumerate(rows):
    top = 384 + i * 55
    block(page, 40, top, 515, 49, GRAY)
    text(page, row["name"], 52, top + 6, 14, INK, True)
    text(page, row["team"], 52, top + 27, 10, MUTED)
    text(page, row["workshop"], 253, top + 15, 13)
    text(page, "Yes" if row["available"] else "Follow up", 450, top + 15,
         11, VIOLET, True, 95)

text(page, "Confirmed availability by workshop", 40, 628, 20, INK, True)
for i, workshop in enumerate(choices[1:]):
    top = 672 + i * 30
    text(page, workshop, 40, top, 12, INK, False, 180)
    block(page, 225, top + 3, 250, 13, GRAY)
    if demand[workshop]:
        block(page, 225, top + 3, int(250 * demand[workshop] / max(ready, 1)), 13, VIOLET)
    text(page, str(demand[workshop]), 493, top, 12, VIOLET, True, 45)

text(page, "The blank form is on the next page. / CSV attached.", 40, 790, 10, MUTED)
add_application(report, {})
report.append_file("applications.csv", (OUTPUT / "applications.csv").read_bytes())
PDF.write(what=report, where_to=OUTPUT / "output.pdf")
print(f"{len(rows)} responses collected; {ready} available.")
