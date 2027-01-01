from pathlib import Path
from borb.pdf import (
    Document, Page, PDF, Paragraph, SingleColumnLayout,
    FixedColumnWidthTable, HexColor, LayoutElement,
)

client = "Maple Lane Studio"
invoice_number = "INV-001"
services = [
    ("Website consultation", 3, 80),
    ("Content review", 2, 65),
    ("Training session", 1, 120),
]

document = Document()
page = Page()
document.append_page(page)
layout = SingleColumnLayout(page)
navy = HexColor("17394D")
teal = HexColor("177D7C")

layout.append_layout_element(Paragraph(
    "NORTHSTAR CONSULTING", font="Helvetica-Bold", font_size=12,
    font_color=teal, margin_bottom=10,
))
layout.append_layout_element(Paragraph(
    "Invoice", font="Helvetica-Bold", font_size=36, font_color=navy,
))
layout.append_layout_element(Paragraph(
    f"{invoice_number}   |   01 January 2027", font_size=11, margin_bottom=24,
))
layout.append_layout_element(Paragraph(
    f"Bill to: {client}", font_size=16, font_color=navy, margin_bottom=18,
))

table = FixedColumnWidthTable(
    number_of_rows=len(services) + 1, number_of_columns=4,
    column_widths=[10, 3, 4, 5], margin_bottom=20,
)
for title in ("Service", "Hours", "Rate (EUR)", "Amount (EUR)"):
    table.append_layout_element(Paragraph(title, font="Helvetica-Bold", font_color=navy))

total = 0
for service, hours, rate in services:
    amount = hours * rate
    total += amount
    for value in (service, str(hours), f"{rate:.2f}", f"{amount:.2f}"):
        table.append_layout_element(Paragraph(value))

table.no_borders().striped(even_row_color=HexColor("EDF4F5"))
table.set_padding_on_all_cells(
    padding_bottom=10, padding_left=8, padding_right=8, padding_top=10,
)
layout.append_layout_element(table)

layout.append_layout_element(Paragraph(
    f"Amount due: EUR {total:.2f}", font="Helvetica-Bold", font_size=24,
    font_color=navy, horizontal_alignment=LayoutElement.HorizontalAlignment.RIGHT,
    margin_bottom=30,
))
layout.append_layout_element(Paragraph(
    "Thank you for working with Northstar Consulting!", font_color=teal,
))
layout.append_layout_element(Paragraph(
    "Fictional example. No tax calculation is included.", font_size=10,
    margin_top=12, font_color=HexColor("667784"),
))
output = Path(__file__).resolve().parent / "output.pdf"
PDF.write(what=document, where_to=output)
print(f"Saved {invoice_number}: EUR {total:.2f}")
