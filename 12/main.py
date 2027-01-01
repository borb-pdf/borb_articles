from pathlib import Path
from collections import Counter
import csv

from borb.pdf import (
    Document, DropDownList, HexColor, Page, Paragraph,
    PDF, TextBox, FixedColumnWidthTable, SingleColumnLayout, Table, ProgressBar,
)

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

INK = HexColor("23364B")
VIOLET = HexColor("674CA2")
PALE = HexColor("F0EAF8")
MUTED = HexColor("627082")
WHITE = HexColor("FFFFFF")
GRAY = HexColor("F2F4F7")


def title_banner(title, subtitle):
    table = FixedColumnWidthTable(3, 1, background_color=INK)
    for value, size, bold in [
        ("NORTHSTAR / LEARNING WEEK", 12, True),
        (title, 30, True),
        (subtitle, 11, False),
    ]:
        table.append_layout_element(Table.TableCell(
            Paragraph(value, font_size=size, font_color=WHITE,
                      font="Helvetica-Bold" if bold else "Helvetica"),
            padding_top=10, padding_bottom=10, padding_left=16, padding_right=16,
        ))
    return table.no_borders()

def add_application(document, answers=None):
    answers = answers or {}
    page = Page()
    document.append_page(page)
    layout = SingleColumnLayout(page, margin_top=40, margin_bottom=40)
    layout.append_layout_element(title_banner(
        "Workshop application", "INTERNAL TRAINING / FICTIONAL EXAMPLE",
    ))
    layout.append_layout_element(Paragraph(
        "Please enter your name and team, select one workshop and tell us whether "
        "you are available for the full session.",
        font_size=14, font_color=INK, margin_bottom=16,
    ))

    # Each field takes the width of the layout, with no positioning calculations.
    fields = [
        ("PARTICIPANT NAME", TextBox(
            field_name="name", value=answers.get("name", ""), font_size=15, border_color=VIOLET,
            padding_top=12, padding_bottom=12,
        )),
        ("TEAM", TextBox(
            field_name="team", value=answers.get("team", ""), font_size=15, border_color=VIOLET,
            padding_top=12, padding_bottom=12,
        )),
        ("PREFERRED WORKSHOP", DropDownList(
            field_name="workshop", options=choices, font_size=15,
            default_value=choices[0], value=answers.get("workshop", choices[0]),
            border_color=VIOLET, padding_top=12, padding_bottom=12,
        )),
        ("AVAILABLE FOR THE FULL WORKSHOP?", DropDownList(
            field_name="available", options=["Select", "Yes", "No"],
            default_value=answers.get("available", "Select"), font_size=15, border_color=VIOLET,
            value=answers.get("available", "Select"),
            padding_top=12, padding_bottom=12,
        )),
    ]
    for label, field in fields:
        layout.append_layout_element(Paragraph(
            label, font_size=13, font="Helvetica-Bold", font_color=VIOLET,
            margin_top=20, margin_bottom=6,
        ))
        layout.append_layout_element(field)

    layout.append_layout_element(Paragraph(
        "Save your completed form and send it back to the training organizer. "
        "Your selection is a request, not a confirmed booking.",
        font_size=12, font_color=MUTED, margin_top=24,
    ))
    layout.append_layout_element(Paragraph(
        "FICTIONAL DATA / Generated with borb", font_size=10, font_color=MUTED,
        border_width_top=1, border_color=VIOLET, padding_top=8,
    ))
    return page

blank = Document()
add_application(blank)
PDF.write(what=blank, where_to=OUTPUT / "application.pdf")

for i, response in enumerate(samples, 1):
    answers = {**response, "available": "Yes" if response["available"] else "No"}
    completed = Document()
    add_application(completed, answers)
    PDF.write(what=completed, where_to=RESPONSES / f"response-{i:02}.pdf")

rows = []
for path in sorted(RESPONSES.glob("response-*.pdf")):
    document = PDF.read(path)
    if document is None:
        raise ValueError(f"Cannot read {path.name}")
    # Our own template has a flat list of named fields on its first page.
    fields = {
        str(field["T"]): str(field.get("V", ""))
        for field in document.get_page(0).get("Annots", [])
        if field.get("Subtype") == "Widget" and "T" in field
    }
    row = {
        key: fields[key]
        for key in ["name", "team", "workshop"]
    }
    selected = fields["available"]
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
page = Page()
report.append_page(page)
layout = SingleColumnLayout(page, margin_top=40, margin_bottom=40)
layout.append_layout_element(title_banner(
    "Application dashboard", "JUNE 2026  /  DEMO RESPONSES",
))

metrics = FixedColumnWidthTable(2, 3)
for title in ("APPLICATIONS", "AVAILABLE", "FOLLOW UP"):
    metrics.append_layout_element(Table.TableCell(
        Paragraph(title, font_size=11, font="Helvetica-Bold", font_color=VIOLET),
        background_color=PALE, padding_left=12, padding_top=9, padding_bottom=9,
    ))
for value in (len(rows), ready, len(rows) - ready):
    metrics.append_layout_element(Table.TableCell(
        Paragraph(str(value), font_size=32, font="Helvetica-Bold", font_color=INK),
        background_color=PALE, padding_left=12, padding_top=9, padding_bottom=9,
    ))
layout.append_layout_element(metrics.no_borders())

layout.append_layout_element(Paragraph(
    "Who can attend?", font_size=22, font="Helvetica-Bold", font_color=INK,
    margin_bottom=8,
))
table = FixedColumnWidthTable(len(rows) + 1, 3, column_widths=[37, 39, 24])
for title in ("Name / team", "Requested workshop", "Availability"):
    table.append_layout_element(Table.TableCell(
        Paragraph(title, font_size=11, font="Helvetica-Bold", font_color=WHITE),
        background_color=VIOLET,
    ))
for row in rows:
    for value in (f'{row["name"]} / {row["team"]}', row["workshop"],
                  "Yes" if row["available"] else "Follow up"):
        table.append_layout_element(Table.TableCell(
            Paragraph(value, font_size=11, font_color=INK), background_color=GRAY,
        ))
layout.append_layout_element(table.no_borders().set_padding_on_all_cells(10, 10, 10, 10))

layout.append_layout_element(Paragraph(
    "Confirmed availability by workshop", font_size=20,
    font="Helvetica-Bold", font_color=INK, margin_bottom=6,
))
demand_table = FixedColumnWidthTable(3, 3, column_widths=[38, 50, 12])
for workshop in choices[1:]:
    demand_table.append_layout_element(Paragraph(workshop, font_color=INK, font_size=12))
    demand_table.append_layout_element(ProgressBar(
        value=demand[workshop], max_value=max(ready, 1), size=(195, 13),
        stroke_color=VIOLET, fill_color=GRAY,
    ))
    demand_table.append_layout_element(Paragraph(
        str(demand[workshop]), font_color=VIOLET, font_size=12, font="Helvetica-Bold",
    ))
layout.append_layout_element(demand_table.no_borders().set_padding_on_all_cells(6, 6, 6, 6))
layout.append_layout_element(Paragraph(
    "The blank form is on the next page. / CSV attached.",
    font_color=MUTED, font_size=10,
))
add_application(report)
report.append_file("applications.csv", (OUTPUT / "applications.csv").read_bytes())
PDF.write(what=report, where_to=OUTPUT / "output.pdf")
assert report.get_number_of_pages() == 2
print(f"{len(rows)} responses collected; {ready} available.")
