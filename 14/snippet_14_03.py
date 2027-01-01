def property_page(document, listing):
    page = Page()
    document.append_page(page)
    layout = SingleColumnLayout(
        page, margin_left=36, margin_right=36,
        margin_top=30, margin_bottom=30,
    )
    layout.append_layout_element(paragraph(
        "H A R B O R   &   L I N D E N  /  FICTIONAL LISTING", 10, FOREST, True,
        border_color=HexColor(FOREST), border_width_top=3, padding_top=10,
        margin_bottom=8,
    ))
    layout.append_layout_element(Paragraph(
        listing["name"], font="Times-Roman", font_size=34,
        font_color=HexColor(FOREST), margin_top=8, margin_bottom=4,
    ))
    location_and_price = FixedColumnWidthTable(
        number_of_rows=1, number_of_columns=2, column_widths=[3, 2],
        margin_top=4, margin_bottom=10,
    )
    location_and_price.append_layout_element(paragraph(listing["area"], 13, MUTED))
    location_and_price.append_layout_element(paragraph(
        f"EUR {listing['price']:,}", 20, FOREST, True,
        horizontal_alignment=LayoutElement.HorizontalAlignment.RIGHT,
        text_alignment=LayoutElement.TextAlignment.RIGHT,
    ))
    layout.append_layout_element(location_and_price.no_borders())
    layout.append_layout_element(property_photo(listing))
    layout.append_layout_element(paragraph(
        f"Illustrative stock photo by {listing['photographer']} on Unsplash; not this listing.",
        8, MUTED, margin_top=4, margin_bottom=8,
    ))

    # Each fact has a label above its value.
    facts = FixedColumnWidthTable(
        number_of_rows=2, number_of_columns=3, margin_top=8, margin_bottom=14,
    )
    for values, size, color in [
        (("FLOOR AREA", "BEDROOMS", "BATHROOMS"), 9, MUTED),
        ((f"{listing['size']} m2", listing["beds"], listing["baths"]), 19, FOREST),
    ]:
        for value in values:
            facts.append_layout_element(Table.TableCell(
                paragraph(value, size, color, True),
                background_color=HexColor("E8E9DB"),
                border_color=HexColor("FFFFFF"),
                padding_left=10, padding_right=10,
                padding_top=5, padding_bottom=5,
            ))
    layout.append_layout_element(facts)
    return layout
