totals = FixedColumnWidthTable(number_of_rows=3, number_of_columns=2,
                               column_widths=[3, 2], margin_top=10)
for label, amount in (("Subtotal", money(subtotal)),
                      (f"Discount ({brief['discount_percent']}%)", "-" + money(discount))):
    totals.append_layout_element(Paragraph(label, font_color=MUTED))
    totals.append_layout_element(Paragraph(
        amount, font_color=INK, horizontal_alignment=LayoutElement.HorizontalAlignment.RIGHT,
    ))
totals.append_layout_element(Table.TableCell(
    Paragraph("QUOTATION TOTAL", font="Helvetica-Bold", font_size=13,
              font_color=WHITE, vertical_alignment=LayoutElement.VerticalAlignment.MIDDLE),
    background_color=INK,
))
totals.append_layout_element(Table.TableCell(
    Paragraph(money(total), font="Helvetica-Bold", font_size=26, font_color=WHITE,
              horizontal_alignment=LayoutElement.HorizontalAlignment.RIGHT),
    background_color=INK,
))
totals.no_borders().set_padding_on_all_cells(8, 12, 12, 8)
layout.append_layout_element(totals)
layout.append_layout_element(Paragraph(
    "No tax included in this demonstration.", font_size=10, font_color=MUTED,
))
layout.append_layout_element(Paragraph(
    brief["next_step"], font_color=INK, border_color=ACCENT, border_width_top=1,
    padding_top=10,
))
output = HERE / "output.pdf"
PDF.write(what=document, where_to=output)
assert document.get_number_of_pages() == 1
print(f"Saved {brief['reference']}: {money(total)}")
