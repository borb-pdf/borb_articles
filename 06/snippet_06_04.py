def product_card(page, item, x, top):
    w = 250
    rect(page, x, top, w, 300, PALE)
    Image(illustration(item), size=(226, 141)).paint(box(top + 12, x + 12, 226, 141), page)
    text(page, item["sku"], x + 12, top + 164, 220, 9, MUTED, True)
    text(page, item["name"], x + 12, top + 182, 225, 15, INK, True)
    Paragraph(
        item["description"], font_size=10, font_color=HexColor(MUTED),
        multiplied_leading=1.2,
    ).paint(box(top + 207, x + 12, 225, 35), page)
    available = item["in_stock"] > 0
    shade = "DCEBDF" if available else "F3DFD2"
    rect(page, x + 12, top + 259, 108, 25, shade)
    text(page, f'{item["in_stock"]} IN STOCK' if available else "OUT OF STOCK",
         x + 18, top + 265, 100, 9, INK, True)
    text(page, price(item["price_cents"]), x + 132, top + 264, 110, 13, INK, True)
