layout = new_page("Shelf labels", "Cut along the pale boundaries and place on the matching shelf")
labels = FixedColumnWidthTable(number_of_rows=(len(route) + 1) // 2, number_of_columns=2)
for item in route:
    label = FixedColumnWidthTable(number_of_rows=4, number_of_columns=1)
    label.append_layout_element(cell(text(item["location"], 15, TEAL, True), padding=3))
    label.append_layout_element(cell(text(item["product"], 11, INK, True), padding=3))
    label.append_layout_element(cell(Barcode(
        barcode_data=item["sku"], barcode_type=Barcode.BarcodeType.CODE_128,
        size=(196, 46), horizontal_alignment=CENTER), padding=5))
    label.append_layout_element(cell(Chunk(item["sku"], font_size=11,
                                           horizontal_alignment=CENTER), padding=3))
    labels.append_layout_element(Table.TableCell(
        label.no_borders(), border_color=HexColor("C8D4D7"),
        padding_left=10, padding_right=10, padding_top=10, padding_bottom=10))
# Complete the grid if the batch has an odd number of products.
if len(route) % 2:
    labels.append_layout_element(Table.TableCell(Space(size=(1, 1)), border_color=None))
layout.append_layout_element(labels)
footer(layout, 3)
PDF.write(what=document, where_to=HERE / "output.pdf")
assert document.get_number_of_pages() == 3
