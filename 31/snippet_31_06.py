layout.append_layout_element(Paragraph("Manual review queue", font_size=17,
    font="Helvetica-Bold", font_color=navy, margin_bottom=8))
queue = FixedColumnWidthTable(number_of_rows=1 + max(1, len(reviews)),
    number_of_columns=2, column_widths=[4, 6], margin_bottom=18)
for heading in ("Invoice", "Reason to review"):
    queue.append_layout_element(Table.TableCell(Paragraph(
        heading, font_size=10, font="Helvetica-Bold", font_color=white),
        background_color=navy))
for filename, reason in reviews or [("None", "All detected rows passed the checks")]:
    for value in (filename, reason):
        queue.append_layout_element(Table.TableCell(Paragraph(
            value, font_size=11, font_color=warning if reviews else teal),
            background_color=HexColor("FDF0E4" if reviews else "DFEEEB")))
queue.set_padding_on_all_cells(padding_bottom=10, padding_left=8,
                              padding_right=8, padding_top=10)
layout.append_layout_element(queue.no_borders())
layout.append_layout_element(Paragraph(
    "Keep the source invoices. Use line_items.csv to inspect the detected rows "
    "and review_queue.csv to follow up. Do not treat this arithmetic check as payment approval.",
    font_size=10, font_color=muted, margin_bottom=8))
layout.append_layout_element(Paragraph("TRAINING DATA ONLY  /  All amounts in EUR",
    font_size=9, font_color=teal, font="Helvetica-Bold"))
PDF.write(what=report, where_to=folder / "output.pdf")
print(f"Saved {len(line_items)} detected rows; {len(review_files)} files need review.")
