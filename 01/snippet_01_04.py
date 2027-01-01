cards = [
    ("REVENUE", f"${revenue[-1]:,}", revenue, f"{change:+.1f}% vs. last month"),
    ("ORDERS", f"{orders[-1]:,}", orders, "Orders in latest month"),
    ("GROSS MARGIN", f"{margin[-1]:.1f}%", margin, "Revenue after listed costs"),
]

dashboard = FixedColumnWidthTable(number_of_rows=1, number_of_columns=3)
for title, value, trend, note in cards:
    card = FixedColumnWidthTable(
        number_of_rows=4, number_of_columns=1, background_color=LIGHT,
        padding_left=10, padding_right=10, padding_top=10, padding_bottom=10,
    )
    card.append_layout_element(Paragraph(
        title, font="Helvetica-Bold", font_size=10, font_color=MUTED,
    ))
    card.append_layout_element(Paragraph(
        value, font="Helvetica-Bold", font_size=23, font_color=INK,
    ))
    card.append_layout_element(Sparkline(
        trend, size=(128, 31), stroke_color=ACCENT, line_width=2,
    ))
    card.append_layout_element(Paragraph(note, font_size=9, font_color=MUTED))
    card.no_borders().set_padding_on_all_cells(2, 0, 0, 2)
    dashboard.append_layout_element(card)

dashboard.no_borders().set_padding_on_all_cells(0, 3, 3, 0)
layout.append_layout_element(dashboard)
