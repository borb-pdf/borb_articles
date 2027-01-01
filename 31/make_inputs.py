"""Regenerate the fictional supplier invoices used in article 31."""
from pathlib import Path

from borb.pdf import (
    Document, FixedColumnWidthTable, HexColor, Page, Paragraph, PDF,
    SingleColumnLayout, Table,
)

folder = Path(__file__).resolve().parent / "invoices"
folder.mkdir(exist_ok=True)

# These are fictional printed invoice amounts, not extraction results.
invoices = [
    ("cedar-1007.pdf", "CEDAR OFFICE", "397A5E", True, [
        ("Paper A4", "8", "6.50", "52.00"),
        ("Notebooks", "12", "3.25", "39.00"),
        ("Desk trays", "4", "8.00", "32.00"),
    ]),
    ("harbor-1084.pdf", "HARBOR PACKAGING", "456681", True, [
        ("Label rolls", "5", "12.40", "62.00"),
        ("Packing tape", "10", "2.85", "31.50"),  # intentionally wrong
    ]),
    ("lake-1162.pdf", "LAKE STATIONERY", "8A683D", False, [
        ("Marker sets", "5", "9.40", "47.00"),
    ]),
]

for filename, supplier, accent, ruled, items in invoices:
    document = Document()
    page = Page()
    document.append_page(page)
    layout = SingleColumnLayout(page, margin_left=42, margin_right=42,
                                margin_top=48, margin_bottom=42)
    layout.append_layout_element(Paragraph(supplier, font_size=12,
        font="Helvetica-Bold", font_color=HexColor(accent)))
    layout.append_layout_element(Paragraph("Invoice", font_size=32,
        font="Helvetica-Bold", margin_top=10, margin_bottom=10))
    layout.append_layout_element(Paragraph(f"Reference: {filename[:-4]}", font_size=12))
    layout.append_layout_element(Paragraph("Bill to: FIELDNOTE OFFICE / 02 January 2027",
        font_size=11, margin_bottom=20))

    table = FixedColumnWidthTable(number_of_rows=2 + len(items), number_of_columns=4,
                                  column_widths=[5, 2, 3, 3])
    table.append_layout_element(Table.TableCell(
        Paragraph("INVOICE ITEMS", font="Helvetica-Bold", font_color=HexColor("FFFFFF")),
        background_color=HexColor(accent), column_span=4,
    ))
    for heading in ("Item", "Quantity", "Unit EUR", "Amount EUR"):
        table.append_layout_element(Paragraph(heading, font="Helvetica-Bold", font_size=11))
    for row in items:
        for value in row:
            table.append_layout_element(Paragraph(value, font_size=12))
    table.set_padding_on_all_cells(padding_bottom=8, padding_left=8,
                                   padding_right=8, padding_top=8)
    if not ruled:
        table.no_borders()
    layout.append_layout_element(table)
    layout.append_layout_element(Paragraph("All amounts in EUR. Fictional training invoice.",
        font_size=10, font_color=HexColor("657584"), margin_top=16))
    PDF.write(what=document, where_to=folder / filename)
