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
