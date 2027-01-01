page = new_page(3, "Shelf labels", "Cut along the pale boundaries and place on the matching shelf")
for i, item in enumerate(route):
    x = 40 + (i % 2) * 260
    y = 142 + (i // 2) * 149
    rect(page, x, y, 255, 140, "C8D4D7")
    rect(page, x + 1, y + 1, 253, 138, WHITE)
    text(page, item["location"], x + 14, y + 10, 90, 15, TEAL, True)
    text(page, item["product"], x + 14, y + 34, 222, 11, INK, True)
    Barcode(
        barcode_data=item["sku"],
        barcode_type=Barcode.BarcodeType.CODE_128,
        size=(196, 46),
    ).paint(box(y + 59, x + 29, 196, 46), page)
    text(page, item["sku"], x + 82, y + 112, 150, 11, INK, True)

PDF.write(what=document, where_to=HERE / "output.pdf")
assert document.get_number_of_pages() == 3
