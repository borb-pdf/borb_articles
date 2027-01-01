import csv
from io import BytesIO
from pathlib import Path
import segno
from borb.pdf import Document, Page, PDF, Chunk, Paragraph, Shape, HexColor, Image, UsageStatistics

UsageStatistics.opt_out()
HERE = Path(__file__).resolve().parent
with (HERE / "attendees.csv").open(newline="", encoding="utf-8") as source:
    attendees = list(csv.DictReader(source))
registration_ids = [row["registration_id"] for row in attendees]
assert len(set(registration_ids)) == len(registration_ids), "Duplicate registration IDs"
assert attendees

INK, MUTED, ACCENT, LIGHT, PAPER = "211E3B", "6A638A", "6357C3", "EFECFD", "F8F7FD"
W, H = 595, 842

def box(page, x, top, width, height, color):
    Shape(
        coordinates=[(0, 0), (width, 0), (width, height), (0, height), (0, 0)],
        fill_color=HexColor(color), stroke_color=None,
    ).paint((x, H - top - height, width, height), page)


def label(page, value, x, top, width, size=11, color=INK, bold=False):
    text = Chunk(str(value), font="Helvetica-Bold" if bold else "Helvetica",
                 font_color=HexColor(color), font_size=size)
    text_width, text_height = text.get_size((width, 100))
    assert text_width <= width, f"Text too wide: {value}"
    text.paint((x, H - top - text_height, width, text_height), page)


def paragraph(page, value, x, top, width, size=11, color=INK):
    text = Paragraph(value, font_size=size, font_color=HexColor(color))
    _, height = text.get_size((width, 200))
    text.paint((x, H - top - height, width, height), page)
    return height

def registration_qr(registration_id):
    png = BytesIO()
    segno.make_qr(registration_id).save(png, kind="png", scale=8, border=4,
                                        dark="black", light="white")
    return Image(png.getvalue(), size=(97, 97))


def ticket(page, attendee, top):
    box(page, 34, top, 527, 150, "FFFFFF")
    box(page, 34, top, 10, 150, ACCENT)
    label(page, "PYTHON COMMUNITY DAY   /   ADMISSION", 52, top + 16, 375, 10, ACCENT, True)
    label(page, attendee["name"], 52, top + 37, 365, 23, INK, True)
    label(page, attendee["organization"], 52, top + 67, 365, 11, MUTED)
    label(page, "16 January 2027  |  09:00  |  Main hall", 52, top + 94, 365, 11, INK)
    label(page, "Registration: " + attendee["registration_id"], 52, top + 119, 365, 10, ACCENT, True)
    registration_qr(attendee["registration_id"]).paint(
        (445, H - top - 119, 97, 97), page)


def badge(page, attendee, x, top):
    box(page, x, top, 250, 132, "FFFFFF")
    box(page, x, top, 250, 30, ACCENT)
    label(page, "PYTHON COMMUNITY DAY", x + 12, top + 10, 226, 10, "FFFFFF", True)
    label(page, attendee["name"], x + 12, top + 47, 226, 22, INK, True)
    label(page, attendee["organization"], x + 12, top + 79, 226, 11, MUTED)
    label(page, "ATTENDEE  |  " + attendee["registration_id"], x + 12, top + 107, 226, 9, ACCENT, True)

document = Document()
for start in range(0, len(attendees), 4):
    page = Page(width_in_points=W, height_in_points=H)
    document.append_page(page)
    box(page, 0, 0, W, H, PAPER)
    box(page, 0, 0, W, 106, INK)
    label(page, "Community Day", 34, 22, 527, 29, "FFFFFF", True)
    label(page, "DEMO EVENT  |  PRINT AND CUT THE TICKETS", 34, 66, 527, 11, "DAD4FF", True)
    for i, attendee in enumerate(attendees[start:start + 4]):
        ticket(page, attendee, 125 + 166 * i)
    label(page, "Scan the ID at check-in and look it up in the attendee register.", 34, 805, 527, 10, MUTED)

for start in range(0, len(attendees), 8):
    page = Page(width_in_points=W, height_in_points=H)
    document.append_page(page)
    box(page, 0, 0, W, H, PAPER)
    box(page, 0, 0, W, 106, INK)
    label(page, "Name badges", 34, 22, 527, 28, "FFFFFF", True)
    label(page, "DEMO EVENT  |  PRINT, CUT AND INSERT INTO BADGE HOLDERS", 34, 66, 527, 10, "DAD4FF", True)
    for i, attendee in enumerate(attendees[start:start + 8]):
        badge(page, attendee, 34 + (i % 2) * 277, 125 + (i // 2) * 153)

for start in range(0, len(attendees), 21):
    page = Page(width_in_points=W, height_in_points=H)
    document.append_page(page)
    box(page, 0, 0, W, H, PAPER)
    box(page, 0, 0, W, 106, INK)
    label(page, "Check-in register", 34, 22, 527, 28, "FFFFFF", True)
    label(page, "16 JANUARY 2027  |  ORGANIZER COPY", 34, 66, 527, 11, "DAD4FF", True)
    box(page, 34, 125, 527, 30, ACCENT)
    for x, heading in [(44, "ATTENDEE"), (246, "ORGANIZATION"), (416, "ID"), (501, "IN")]:
        label(page, heading, x, 135, 95 if x > 400 else 190, 9, "FFFFFF", True)
    for i, attendee in enumerate(sorted(attendees, key=lambda a: a["name"])[start:start + 21]):
        top = 158 + i * 29
        box(page, 34, top, 527, 28, "FFFFFF" if i % 2 == 0 else LIGHT)
        label(page, attendee["name"], 44, top + 8, 193, 10, INK)
        label(page, attendee["organization"], 246, top + 8, 162, 10, MUTED)
        label(page, attendee["registration_id"], 416, top + 8, 80, 10, INK)
        Shape([(0, 0), (13, 0), (13, 13), (0, 13), (0, 0)],
              stroke_color=HexColor(ACCENT), fill_color=None).paint(
                  (501, H - top - 21, 13, 13), page)
    label(page, "Check each attendee in once. This is not a real ticketing or access-control system.",
          34, 805, 527, 10, MUTED)
output = HERE / "output.pdf"
PDF.write(what=document, where_to=output)
expected_pages = (len(attendees) + 3) // 4 + (len(attendees) + 7) // 8 + (len(attendees) + 20) // 21
assert document.get_number_of_pages() == expected_pages
print(f"Created {len(attendees)} tickets, {len(attendees)} badges and a register.")
