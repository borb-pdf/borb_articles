    # A borderless table keeps the three thumbnails side by side.
    contact_strip = FixedColumnWidthTable(number_of_rows=1,
        number_of_columns=min(3, len(items)), margin_bottom=8)
    for other in items[:3]:
        contact_strip.append_layout_element(Table.TableCell(photo(other, 151, 94),
            background_color=PALE, padding_left=4, padding_right=4,
            padding_top=4, padding_bottom=4))
    layout.append_layout_element(contact_strip.no_borders())
    layout.append_layout_element(Paragraph(
        f"DEMO COLLECTION  /  {number:02d} of {len(items):02d}",
        font_size=9, font_color=MUTED))

PDF.write(what=portfolio, where_to=HERE / "output.pdf")
assert portfolio.get_number_of_pages() == len(items)
print(f"Built a {len(items)}-page portfolio from {manifest.name}.")
