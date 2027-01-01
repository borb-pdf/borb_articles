layout.append_layout_element(Paragraph("State ranking", font_size=18,
    font="Helvetica-Bold", font_color=NAVY, margin_bottom=8))
ranking = FixedColumnWidthTable(number_of_rows=len(ranked) + 1,
    number_of_columns=4, column_widths=[25, 40, 15, 20], margin_bottom=6)
for label in ("MARKET", "Q2 REVENUE", "USD k", "CHANGE"):
    ranking.append_layout_element(Paragraph(label, font_size=9,
        font="Helvetica-Bold", font_color=MUTED))
maximum = max(current for previous, current in sales.values())
for state in ranked:
    previous, current = sales[state]
    ranking.append_layout_element(Paragraph(state, font_size=10, font_color=NAVY))
    ranking.append_layout_element(ProgressBar(value=current,
        max_value=maximum, size=(176, 10), stroke_color=TEAL, fill_color=PALE))
    ranking.append_layout_element(Paragraph(str(current), font_size=10,
        font="Helvetica-Bold", font_color=NAVY))
    ranking.append_layout_element(Paragraph(f"{100*(current/previous-1):+.1f}%",
        font_size=10, font_color=MUTED))
layout.append_layout_element(ranking.set_padding_on_all_cells(4, 4, 3, 3).no_borders())
layout.append_layout_element(Paragraph("Q2 regional operations review",
    font_size=9, font_color=MUTED))

PDF.write(what=document, where_to=HERE / "output.pdf")
assert document.get_number_of_pages() == 1
print(f"Q2 revenue: USD {current_total:,}k ({growth:+.1f}%).")
