layout.append_layout_element(Paragraph(brief["summary"], font_color=INK))
layout.append_layout_element(Paragraph(
    "Scope and investment", font_size=18, font="Helvetica-Bold",
    font_color=INK, margin_bottom=5,
))

table = FixedColumnWidthTable(
    number_of_rows=len(lines) + 1, number_of_columns=4,
    column_widths=[6, 1, 2, 2], margin_top=5, margin_bottom=10,
)
for column, title in enumerate(("SERVICE", "QTY", "UNIT", "TOTAL")):
    table.append_layout_element(Table.TableCell(
        Paragraph(
            title, font_size=10, font="Helvetica-Bold", font_color=WHITE,
            horizontal_alignment=(LayoutElement.HorizontalAlignment.LEFT if column == 0
                                  else LayoutElement.HorizontalAlignment.RIGHT),
        ),
        background_color=INK,
    ))
for index, (name, quantity, unit, amount) in enumerate(lines):
    for column, value in enumerate((name, str(quantity), money(unit), money(amount))):
        table.append_layout_element(Table.TableCell(
            Paragraph(
                value, font_size=11, font_color=INK,
                horizontal_alignment=(LayoutElement.HorizontalAlignment.LEFT if column == 0
                                      else LayoutElement.HorizontalAlignment.RIGHT),
            ),
            background_color=LIGHT if index % 2 == 0 else HexColor("F8FAF7"),
        ))
table.no_borders().set_padding_on_all_cells(10, 8, 8, 10)
layout.append_layout_element(table)
