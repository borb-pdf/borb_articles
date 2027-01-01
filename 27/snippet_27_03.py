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
