def product_card(item):
    # One row for the image and a short row for each piece of product information.
    card = FixedColumnWidthTable(number_of_rows=5, number_of_columns=2,
                                 background_color=PALE)
    for element in (product_photo(item), text(item["sku"], 9, MUTED, True),
                    text(item["name"], 16, INK, True), text(item["description"], 11, MUTED)):
        card.append_layout_element(Table.TableCell(
            element, column_span=2, padding_left=8, padding_right=8,
            padding_top=5, padding_bottom=5))
    available = item["in_stock"] > 0
    status = f'{item["in_stock"]} IN STOCK' if available else "OUT OF STOCK"
    card.append_layout_element(Table.TableCell(
        text(status, 9, INK, True), background_color=HexColor("DCEBDF" if available else "F3DFD2"),
        padding_left=8, padding_right=8, padding_top=8, padding_bottom=8))
    card.append_layout_element(Table.TableCell(
        text(price(item["price_cents"]), 12, INK, True,
             text_alignment=LayoutElement.TextAlignment.RIGHT),
        padding_left=5, padding_right=8, padding_top=8, padding_bottom=8))
    return card.no_borders()
