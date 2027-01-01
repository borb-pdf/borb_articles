page_number = 0
for category, items in sorted(groups.items()):
    for start in range(0, len(items), 4):
        page_number += 1
        page = collection_page(category, page_number)
        for i, item in enumerate(items[start:start + 4]):
            x = 38 + (i % 2) * 269
            top = 143 + (i // 2) * 315
            product_card(page, item, x, top)

PDF.write(what=document, where_to=HERE / "output.pdf")
assert document.get_number_of_pages() == page_number
