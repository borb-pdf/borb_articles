layout = new_page("Picking route", "Walk the shelves in order; record shortages before dispatch")
layout.append_layout_element(text(
    f"READY TO PICK / {pickable} units across {sum(i['pick'] > 0 for i in rows)} shelves",
    13, TEAL, True, background_color=PALE, padding_left=12,
    padding_right=12, padding_top=12, padding_bottom=12))

picking = FixedColumnWidthTable(number_of_rows=len(route) + 1, number_of_columns=5,
                                column_widths=[10, 15, 43, 16, 16])
for label in ("DONE", "SHELF", "PRODUCT / SKU", "TO PICK", "SHORT"):
    picking.append_layout_element(cell(text(label, 9, WHITE, True), INK, 5))
for i, item in enumerate(route):
    shade = LIGHT if i % 2 == 0 else WHITE
    picking.append_layout_element(cell(Chunk("[  ]", font_size=16), shade, 11))
    picking.append_layout_element(cell(text(item["location"], 13, INK, True), shade, 11))
    picking.append_layout_element(cell(text(f'{item["product"]} / {item["sku"]}', 11), shade, 11))
    picking.append_layout_element(cell(text(item["pick"], 18, TEAL, True), shade, 11))
    picking.append_layout_element(cell(text(item["shortage"] or "-", 11, AMBER, True), shade, 11))
layout.append_layout_element(picking.no_borders())
layout.append_layout_element(text("Checked by: _______________________  Time: __________"))
footer(layout, 2)
