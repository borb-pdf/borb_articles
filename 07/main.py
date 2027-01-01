from pathlib import Path
import csv
from io import BytesIO
import segno
from urllib.parse import quote

from borb.pdf import (
    Chunk, Document, FixedColumnWidthTable, HexColor, Image, LayoutElement,
    Page, PDF, SingleColumnLayout, Table,
)

HERE = Path(__file__).resolve().parent
with (HERE / "roster.csv").open(newline="", encoding="utf-8") as file:
    roster = list(csv.DictReader(file))

ids = [row["certificate_id"] for row in roster]
if len(ids) != len(set(ids)) or not all(ids):
    raise ValueError("Certificate IDs must be present and unique")

base_url = "https://verify.example.invalid/certificate/"
for row in roster:
    row["verification_url"] = base_url + quote(row["certificate_id"], safe="")

NAVY = HexColor("233A54")
GOLD = HexColor("AF8C4B")
CREAM = HexColor("F9F6EE")
MUTED = HexColor("627080")
CENTER = LayoutElement.HorizontalAlignment.MIDDLE
document = Document()


def text(value, size, color=NAVY, font="Helvetica", alignment=CENTER):
    return Chunk(str(value), font=font, font_size=size, font_color=color,
                 horizontal_alignment=alignment)


def centered_row(element, padding=6):
    return Table.TableCell(element, padding_top=padding, padding_bottom=padding,
                           padding_left=12, padding_right=12)


def template():
    # A landscape page with a framed table that holds the complete certificate.
    page = Page(width_in_points=842, height_in_points=595)
    document.append_page(page)
    layout = SingleColumnLayout(page, margin_top=32, margin_bottom=32,
                                margin_left=32, margin_right=32)
    frame = FixedColumnWidthTable(
        number_of_rows=9, number_of_columns=1, background_color=CREAM,
        border_color=GOLD, border_width_top=3, border_width_bottom=3,
        border_width_left=3, border_width_right=3,
        padding_top=42, padding_bottom=42, padding_left=28, padding_right=28,
    )
    frame.append_layout_element(centered_row(text(
        "N O R T H L I N E   /   S T U D I O   A C A D E M Y", 12, NAVY, "Helvetica-Bold")))
    frame.append_layout_element(centered_row(text("Certificate of completion", 35, NAVY, "Times-Roman"), 14))
    return layout, frame

def certificate(row):
    layout, frame = template()
    for element in (text("This example recognizes", 13, MUTED),
                    text(row["name"], 43, NAVY, "Times-Bold"),
                    text("for completing the course", 13, MUTED),
                    text(row["course"], 23, NAVY, "Helvetica-Bold"),
                    text(f'{row["hours"]} learning hours  |  Completed {row["date"]}', 13)):
        frame.append_layout_element(centered_row(element))

    qr_image = BytesIO()
    segno.make_qr(row["verification_url"]).save(qr_image, kind="png", scale=8, border=4)
    record = FixedColumnWidthTable(number_of_rows=3, number_of_columns=1)
    left = LayoutElement.HorizontalAlignment.LEFT
    for label, size, color, font in (("ACADEMY RECORD", 10, MUTED, "Helvetica-Bold"),
                                     (row["certificate_id"], 16, NAVY, "Helvetica-Bold"),
                                     ("Demo reference only", 10, MUTED, "Helvetica")):
        record.append_layout_element(centered_row(text(label, size, color, font, left), 4))

    code = FixedColumnWidthTable(number_of_rows=2, number_of_columns=1)
    code.append_layout_element(centered_row(Image(qr_image.getvalue(), size=(100, 100),
                                                  horizontal_alignment=CENTER), 2))
    code.append_layout_element(centered_row(text("DEMO QR LINK", 9, MUTED, "Helvetica-Bold"), 2))
    details = FixedColumnWidthTable(number_of_rows=1, number_of_columns=2,
                                    column_widths=[75, 25])
    details.append_layout_element(centered_row(record.no_borders(), 4))
    details.append_layout_element(centered_row(code.no_borders(), 4))
    frame.append_layout_element(centered_row(details.no_borders(), 10))
    frame.append_layout_element(centered_row(text(
        "FICTIONAL SAMPLE / NOT AN OFFICIAL CREDENTIAL", 10, MUTED, "Helvetica-Bold")))
    layout.append_layout_element(frame.no_borders())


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
