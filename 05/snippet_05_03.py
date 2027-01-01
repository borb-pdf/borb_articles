layout = new_page("Inventory overview", "One source of truth for today's dispatch")
metrics = FixedColumnWidthTable(number_of_rows=2, number_of_columns=3)
for label in ("UNITS AVAILABLE", "ORDERED UNITS", "READY TO PICK"):
    metrics.append_layout_element(cell(text(label, 9, TEAL, True), PALE, 10))
for amount in (available, requested, pickable):
    metrics.append_layout_element(cell(text(amount, 30, TEAL, True), PALE, 10))
layout.append_layout_element(metrics.no_borders())

layout.append_layout_element(text("Stock by shelf location", 18, INK, True))
stock = FixedColumnWidthTable(number_of_rows=len(route) + 1, number_of_columns=6,
                              column_widths=[12, 19, 30, 13, 13, 13])
for label in ("SHELF", "SKU", "PRODUCT", "STOCK", "NEED", "PICK"):
    stock.append_layout_element(cell(text(label, 9, WHITE, True), INK))
for i, item in enumerate(route):
    shade = LIGHT if i % 2 == 0 else WHITE
    for key in ("location", "sku", "product", "available", "requested", "pick"):
        alert = key == "pick" and item["shortage"] > 0
        stock.append_layout_element(cell(text(item[key], 10, AMBER if alert else INK, alert), shade))
layout.append_layout_element(stock.no_borders())

layout.append_layout_element(text(
    f"{shortage} unit(s) require follow-up", 17, AMBER if shortage else TEAL,
    True, background_color=HexColor("FFF0DE") if shortage else PALE,
    padding_left=12, padding_right=12, padding_top=12, padding_bottom=12))
layout.append_layout_element(text("Shortages are excluded from the picking quantity. Use page 2 for the picking route and page 3 for shelf labels."))
footer(layout, 1)
