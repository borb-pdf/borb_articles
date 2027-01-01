report = Document()
page = Page()
report.append_page(page)
layout = SingleColumnLayout(page, margin_left=36, margin_right=36,
                            margin_top=42, margin_bottom=42)
navy = HexColor("233749")
teal = HexColor("146D69")
muted = HexColor("596D7F")
white = HexColor("FFFFFF")
warning = HexColor("9E471C")

layout.append_layout_element(Paragraph("FIELDNOTE OFFICE  /  ACCOUNTS PAYABLE",
    font_size=10, font_color=teal, font="Helvetica-Bold"))
layout.append_layout_element(Paragraph("Invoice intake review",
    font_size=30, font_color=navy, font="Helvetica-Bold", margin_top=6))
layout.append_layout_element(Paragraph("Extract the table. Check the arithmetic. Review exceptions.",
    font_size=12, font_color=muted, margin_bottom=18))

cards = FixedColumnWidthTable(number_of_rows=2, number_of_columns=3, margin_bottom=18)
for title in ("FILES RECEIVED", "ROWS EXTRACTED", "FILES TO REVIEW"):
    cards.append_layout_element(Table.TableCell(Paragraph(title,
        font_size=10, font_color=teal, font="Helvetica-Bold"),
        background_color=HexColor("DFEEEB"), border_color=white,
        border_width_bottom=0, padding_top=10, padding_left=10, padding_right=10))
for value in (len(invoice_paths), len(line_items), len(review_files)):
    cards.append_layout_element(Table.TableCell(Paragraph(str(value),
        font_size=26, font_color=navy, font="Helvetica-Bold"),
        background_color=HexColor("DFEEEB"), border_color=white,
        border_width_top=0, padding_bottom=8, padding_left=10, padding_right=10))
layout.append_layout_element(cards)

layout.append_layout_element(Paragraph("Detected line items", font_size=17,
    font="Helvetica-Bold", font_color=navy, margin_bottom=8))
items_table = FixedColumnWidthTable(number_of_rows=1 + len(line_items),
    number_of_columns=6, column_widths=[5, 5, 2, 3, 3, 3], margin_bottom=14)
for heading in ("Invoice / page", "Item", "Qty", "Printed", "Expected", "Difference"):
    items_table.append_layout_element(Table.TableCell(Paragraph(
        heading, font_size=9, font="Helvetica-Bold", font_color=white),
        background_color=navy))
for line in line_items:
    mismatch = line["difference_eur"] != 0
    values = (f"{line['file'][:-4]} / {line['page']}", line["item"], str(line["quantity"]),
              f"{line['printed_eur']:.2f}", f"{line['calculated_eur']:.2f}",
              f"{line['difference_eur']:+.2f}" if mismatch else "0.00")
    for value in values:
        items_table.append_layout_element(Table.TableCell(Paragraph(value,
            font_size=9, font_color=warning if mismatch else navy),
            background_color=HexColor("FDF0E4" if mismatch else "F0F5F6")))
items_table.set_padding_on_all_cells(padding_bottom=8, padding_left=5,
                                   padding_right=5, padding_top=8)
layout.append_layout_element(items_table.no_borders())

layout.append_layout_element(Paragraph(
    f"Detected rows only  |  Printed EUR {printed_total:.2f}  |  "
    f"Expected EUR {calculated_total:.2f}  |  Difference EUR {difference_total:+.2f}",
    font_size=11, font="Helvetica-Bold", font_color=navy,
    background_color=HexColor("DFEEEB"), padding_top=10, padding_bottom=10,
    padding_left=10, padding_right=10, margin_bottom=18))
