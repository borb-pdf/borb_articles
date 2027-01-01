table = FixedColumnWidthTable(1 + len(results), 3, column_widths=[5, 2, 3])
for heading in ("DOCUMENT", "TOTAL PAGES", "MATCHING PAGES"):
    table.append_layout_element(Table.TableCell(
        Paragraph(heading, font_size=10, font="Helvetica-Bold",
                  font_color=HexColor("FFFFFF")), background_color=ink))
for filename, page_count, hits in results:
    matching = ", ".join(str(number) for number in hits) if hits else "No match"
    for value in (filename, str(page_count), matching):
        table.append_layout_element(Paragraph(value, font_size=12))
table.set_padding_on_all_cells(10, 10, 10, 10)
layout.append_layout_element(table)
