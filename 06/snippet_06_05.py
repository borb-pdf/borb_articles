page_number = 0
for category, items in sorted(groups.items()):
    for start in range(0, len(items), 4):
        page_number += 1
        layout = collection_page(category)
        batch = items[start:start + 4]
        grid = FixedColumnWidthTable(number_of_rows=(len(batch) + 1) // 2,
                                     number_of_columns=2)
        for item in batch:
            grid.append_layout_element(Table.TableCell(
                product_card(item), padding_left=6, padding_right=6,
                padding_top=7, padding_bottom=7))
        if len(batch) % 2:
            grid.append_layout_element(Space(size=(1, 1)))
        layout.append_layout_element(grid.no_borders())
        layout.append_layout_element(text(
            f"Sample photos and fictional prices / Stock subject to change / PAGE {page_number:02d}",
            9, MUTED))

PDF.write(what=document, where_to=HERE / "output.pdf")
assert document.get_number_of_pages() == page_number
