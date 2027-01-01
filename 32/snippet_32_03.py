layout.append_layout_element(Paragraph(
    "Goods received", font="Helvetica-Bold", font_size=20,
    font_color=INK, margin_bottom=8,
))
table = FixedColumnWidthTable(
    number_of_rows=len(items) + 1, number_of_columns=3,
    column_widths=[6, 2, 2], margin_bottom=16,
)
for label in ("ITEM", "ORDERED", "RECEIVED"):
    table.append_layout_element(Table.TableCell(
        Paragraph(label, font="Helvetica-Bold", font_size=11, font_color=WHITE),
        background_color=INK,
    ))
for index, (description, expected, actual) in enumerate(items):
    for value in (description, str(expected), str(actual)):
        table.append_layout_element(Table.TableCell(
            Paragraph(value, font_size=12, font_color=INK),
            background_color=HexColor("F3F7F8") if index % 2 == 0 else WHITE,
        ))
table.no_borders()
table.set_padding_on_all_cells(
    padding_bottom=9, padding_left=10, padding_right=10, padding_top=9,
)
layout.append_layout_element(table)

layout.append_layout_element(Paragraph(
    f"{received}/{ordered} units received    |    {status}",
    font="Helvetica-Bold", font_size=16,
    font_color=WHITE, background_color=TEAL if complete else HexColor("A65326"),
    padding_bottom=12, padding_left=12, padding_right=12, padding_top=12,
    margin_bottom=22,
))
layout.append_layout_element(Paragraph(
    "Acceptance statement", font="Helvetica-Bold", font_size=18,
    font_color=INK, margin_bottom=3,
))
layout.append_layout_element(Paragraph(
    "The quantities above are the recorded delivery counts. "
    "This document records the receiving team's review of those counts.",
    font_color=INK, font_size=12, margin_bottom=20,
))
layout.append_layout_element(Paragraph(
    "DIGITAL SIGNATURE", font="Helvetica-Bold", font_size=10,
    font_color=TEAL, margin_bottom=3,
))
layout.append_layout_element(Paragraph(
    "The signed version includes a digital signature in the PDF itself. "
    "Inspect it in a PDF reader that supports signature validation.",
    font_color=INK, font_size=11, margin_bottom=18,
))
layout.append_layout_element(Paragraph(
    "FICTIONAL TRAINING DOCUMENT  /  NOT A REAL DELIVERY",
    font="Helvetica-Bold", font_size=9, font_color=MUTED,
    border_color=HexColor("D5E1E3"), border_width_top=1, padding_top=10,
))
