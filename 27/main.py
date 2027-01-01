import csv
from pathlib import Path
from borb.pdf import (
    Document, Page, PDF, SingleColumnLayout, Paragraph,
    FixedColumnWidthTable, Table, HexColor,
)

folder = Path(__file__).resolve().parent
with (folder / "contacts.csv").open(newline="", encoding="utf-8") as file:
    contacts = list(csv.DictReader(file))

navy = HexColor("233C46")
teal = HexColor("176F70")

document = Document()
page = Page()
document.append_page(page)
layout = SingleColumnLayout(
    page, margin_top=48, margin_bottom=48,
    margin_left=42, margin_right=42,
)
layout.append_layout_element(Paragraph(
    "MERIDIAN STUDIO  /  PEOPLE", font="Helvetica-Bold",
    font_size=11, font_color=teal, margin_bottom=8,
))
layout.append_layout_element(Paragraph(
    "Team contact directory", font="Helvetica-Bold",
    font_size=29, font_color=navy, margin_bottom=6,
))
layout.append_layout_element(Paragraph(
    f"{len(contacts)} contacts  |  Fictional example",
    font_size=12, font_color=teal, margin_bottom=20,
))

columns = ["Name", "Team", "Email"]
table = FixedColumnWidthTable(
    number_of_rows=len(contacts) + 1,
    number_of_columns=len(columns), column_widths=[3, 2, 5],
)
for column in columns:
    table.append_layout_element(Table.TableCell(
        Paragraph(column, font="Helvetica-Bold", font_size=12,
                  font_color=HexColor("FFFFFF")),
        background_color=navy,
    ))

for index, contact in enumerate(contacts):
    background = HexColor("EEF5F4") if index % 2 == 0 else HexColor("FFFFFF")
    for column in columns:
        table.append_layout_element(Table.TableCell(
            Paragraph(contact[column], font_size=11, font_color=navy),
            background_color=background,
        ))

table.no_borders().set_padding_on_all_cells(
    padding_bottom=12, padding_left=9, padding_right=9, padding_top=12,
)
layout.append_layout_element(table)

layout.append_layout_element(Paragraph(
    "To update this directory, edit contacts.csv and run the program again.",
    font_size=10, font_color=teal, margin_top=15,
))
PDF.write(what=document, where_to=folder / "output.pdf")
