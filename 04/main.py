import csv
from io import BytesIO
from pathlib import Path
import segno
from borb.pdf import (
    Document, Page, PDF, Paragraph, HexColor, Image, LayoutElement,
    SingleColumnLayout, FixedColumnWidthTable, Table, UsageStatistics,
)

UsageStatistics.opt_out()
HERE = Path(__file__).resolve().parent
with (HERE / "attendees.csv").open(newline="", encoding="utf-8") as source:
    attendees = list(csv.DictReader(source))
registration_ids = [row["registration_id"] for row in attendees]
assert len(set(registration_ids)) == len(registration_ids), "Duplicate registration IDs"
assert attendees

INK = HexColor("211E3B")
MUTED = HexColor("6A638A")
ACCENT = HexColor("6357C3")
LIGHT = HexColor("EFECFD")
WHITE = HexColor("FFFFFF")


def registration_qr(registration_id):
    png = BytesIO()
    segno.make_qr(registration_id).save(
        png, kind="png", scale=8, border=4, dark="black", light="white",
    )
    return Image(png.getvalue(), size=(97, 97),
                 horizontal_alignment=LayoutElement.HorizontalAlignment.MIDDLE,
                 vertical_alignment=LayoutElement.VerticalAlignment.MIDDLE)


def ticket(attendee):
    details = FixedColumnWidthTable(number_of_rows=5, number_of_columns=1)
    details.append_layout_element(Paragraph(
        "PYTHON COMMUNITY DAY  /  ADMISSION", font_size=10,
        font="Helvetica-Bold", font_color=ACCENT,
    ))
    details.append_layout_element(Paragraph(
        attendee["name"], font_size=22, font="Helvetica-Bold", font_color=INK,
    ))
    details.append_layout_element(Paragraph(
        attendee["organization"], font_size=11, font_color=MUTED,
    ))
    details.append_layout_element(Paragraph(
        "16 January 2027  |  09:00  |  Main hall", font_size=11, font_color=INK,
    ))
    details.append_layout_element(Paragraph(
        "Registration: " + attendee["registration_id"], font_size=10,
        font="Helvetica-Bold", font_color=ACCENT,
    ))
    details.no_borders().set_padding_on_all_cells(2, 0, 0, 2)

    card = FixedColumnWidthTable(
        number_of_rows=1, number_of_columns=2, column_widths=[3, 1],
        border_color=ACCENT, border_width_left=4, background_color=LIGHT,
        margin_top=10, margin_bottom=10,
    )
    card.append_layout_element(details)
    card.append_layout_element(registration_qr(attendee["registration_id"]))
    return card.no_borders().set_padding_on_all_cells(10, 10, 10, 10)


def badge(attendee):
    card = FixedColumnWidthTable(
        number_of_rows=4, number_of_columns=1, background_color=LIGHT,
        padding_top=10, padding_bottom=10, padding_left=10, padding_right=10,
    )
    card.append_layout_element(Paragraph(
        "PYTHON COMMUNITY DAY", font_size=10, font="Helvetica-Bold", font_color=ACCENT,
    ))
    card.append_layout_element(Paragraph(
        attendee["name"], font_size=22, font="Helvetica-Bold", font_color=INK,
    ))
    card.append_layout_element(Paragraph(
        attendee["organization"], font_size=11, font_color=MUTED,
    ))
    card.append_layout_element(Paragraph(
        "ATTENDEE  |  " + attendee["registration_id"], font_size=9,
        font="Helvetica-Bold", font_color=ACCENT,
    ))
    return card.no_borders().set_padding_on_all_cells(5, 0, 0, 5)

document = Document()


def event_sheet(title, subtitle):
    page = Page()
    document.append_page(page)
    layout = SingleColumnLayout(page, margin_top=32, margin_bottom=30,
                               margin_left=34, margin_right=34)
    layout.append_layout_element(Paragraph(
        title, font="Helvetica-Bold", font_size=30, font_color=INK,
        margin_bottom=5,
    ))
    layout.append_layout_element(Paragraph(
        subtitle, font="Helvetica-Bold", font_size=10, font_color=ACCENT,
        margin_top=5, margin_bottom=10,
    ))
    return layout


for start in range(0, len(attendees), 4):
    layout = event_sheet("Community Day", "DEMO EVENT  |  PRINT AND CUT THE TICKETS")
    for attendee in attendees[start:start + 4]:
        layout.append_layout_element(ticket(attendee))
    layout.append_layout_element(Paragraph(
        "Scan the ID at check-in and look it up in the attendee register.",
        font_size=10, font_color=MUTED, margin_top=8,
    ))

for start in range(0, len(attendees), 8):
    layout = event_sheet(
        "Name badges", "DEMO EVENT  |  PRINT, CUT AND INSERT INTO BADGE HOLDERS",
    )
    batch = attendees[start:start + 8]
    grid = FixedColumnWidthTable(number_of_rows=(len(batch) + 1) // 2,
                                 number_of_columns=2, margin_top=10)
    for attendee in batch:
        grid.append_layout_element(badge(attendee))
    if len(batch) % 2:
        grid.append_layout_element(Paragraph(" "))

    grid.no_borders().set_padding_on_all_cells(8, 8, 8, 8)
    layout.append_layout_element(grid)

ordered = sorted(attendees, key=lambda a: a["name"])
for start in range(0, len(ordered), 21):
    layout = event_sheet("Check-in register", "16 JANUARY 2027  |  ORGANIZER COPY")
    batch = ordered[start:start + 21]
    register = FixedColumnWidthTable(
        number_of_rows=len(batch) + 1, number_of_columns=4,
        column_widths=[4, 4, 2, 1],
    )
    for title in ("ATTENDEE", "ORGANIZATION", "ID", "IN"):
        register.append_layout_element(Table.TableCell(
            Paragraph(title, font_size=9, font="Helvetica-Bold", font_color=WHITE),
            background_color=ACCENT,
        ))
    for index, attendee in enumerate(batch):
        values = (attendee["name"], attendee["organization"],
                  attendee["registration_id"], "[  ]")
        for value in values:
            register.append_layout_element(Table.TableCell(
                Paragraph(value, font_size=10, font_color=INK),
                background_color=LIGHT if index % 2 == 0 else HexColor("F8F7FD"),
            ))
    register.no_borders().set_padding_on_all_cells(6, 8, 8, 6)
    layout.append_layout_element(register)
    layout.append_layout_element(Paragraph(
        "Check each attendee in once. This is not a real ticketing or access-control system.",
        font_size=10, font_color=MUTED,
    ))

output = HERE / "output.pdf"
PDF.write(what=document, where_to=output)
expected_pages = (len(attendees) + 3) // 4 + (len(attendees) + 7) // 8 + (len(attendees) + 20) // 21
assert document.get_number_of_pages() == expected_pages
print(f"Created {len(attendees)} tickets, {len(attendees)} badges and a register.")
