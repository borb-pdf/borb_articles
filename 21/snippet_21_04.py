document = Document()
page = Page()
document.append_page(page)
layout = SingleColumnLayout(page, margin_top=36, margin_bottom=36,
                            margin_left=48, margin_right=48)
layout.append_layout_element(Paragraph("FIELDNOTES / COMMERCIAL INTELLIGENCE",
    font_size=10, font="Helvetica-Bold", font_color=TEAL, margin_bottom=6))
layout.append_layout_element(Paragraph("US sales pulse", font_size=30,
    font="Helvetica-Bold", font_color=NAVY, margin_top=5, margin_bottom=5))
layout.append_layout_element(Paragraph("Q2 2026  |  Fictional sales dataset",
    font_color=MUTED, font_size=11, margin_bottom=16))

metrics = FixedColumnWidthTable(number_of_rows=2, number_of_columns=3,
                                margin_bottom=18)
for label in ("REVENUE", "QUARTERLY CHANGE", "STATES TRACKED"):
    metrics.append_layout_element(Table.TableCell(
        Paragraph(label, font="Helvetica-Bold", font_size=9, font_color=MUTED),
        background_color=PALE, padding_left=10, padding_top=5, padding_bottom=5,
        border_color=WHITE))
for value in (f"USD {current_total:,}k", f"{growth:+.1f}%", str(len(sales))):
    metrics.append_layout_element(Table.TableCell(
        Paragraph(value, font="Helvetica-Bold", font_size=21, font_color=NAVY),
        background_color=PALE, padding_left=10, padding_top=5, padding_bottom=5,
        border_color=WHITE))
layout.append_layout_element(metrics)

layout.append_layout_element(Paragraph("Where revenue is concentrated",
    font_size=18, font="Helvetica-Bold", font_color=NAVY, margin_bottom=8))
layout.append_layout_element(region_map)
legend = FixedColumnWidthTable(number_of_rows=1, number_of_columns=8,
                               column_widths=[1, 5] * 4, margin_top=8)
for _, color, label in bands:
    legend.append_layout_element(Table.TableCell(Space((12, 12)),
        background_color=color, border_color=WHITE))
    legend.append_layout_element(Table.TableCell(
        Paragraph(label, font_size=9, font_color=MUTED),
        padding_left=4, border_color=WHITE))
layout.append_layout_element(legend)
layout.append_layout_element(Paragraph("Grey = no data   |   Amounts in USD thousands",
    font_size=9, font_color=MUTED, margin_top=4, margin_bottom=14))
