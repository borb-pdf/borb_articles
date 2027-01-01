def add_details(layout, listing):
    # The description and nearby facilities sit in two columns.
    description = FixedColumnWidthTable(
        number_of_rows=2 + len(listing["features"]), number_of_columns=1,
    )
    description.append_layout_element(Table.TableCell(
        paragraph("Inside the home", 17, FOREST, True), padding_top=4, padding_bottom=4,
    ))
    description.append_layout_element(Table.TableCell(
        paragraph(listing["description"], 11), padding_bottom=4, padding_top=4,
    ))
    for feature in listing["features"]:
        description.append_layout_element(Table.TableCell(
            paragraph(f"- {feature}", 11), padding_top=3, padding_bottom=3,
        ))

    nearby = FixedColumnWidthTable(
        number_of_rows=len(listing["nearby"]) + 2,
        number_of_columns=2, column_widths=[3, 1],
    )
    nearby.append_layout_element(Table.TableCell(
        paragraph("Around the corner", 17, FOREST, True),
        column_span=2, padding_top=4, padding_bottom=4,
    ))
    nearby.append_layout_element(Table.TableCell(
        paragraph("Example walking distances", 9, MUTED), column_span=2,
        padding_top=6, padding_bottom=6,
    ))
    for place, distance in listing["nearby"]:
        for value in (place, distance):
            nearby.append_layout_element(Table.TableCell(
                paragraph(value, 10),
                background_color=HexColor(CREAM),
                padding_left=5, padding_right=5, padding_top=7, padding_bottom=7,
            ))

    details = FixedColumnWidthTable(
        number_of_rows=1, number_of_columns=2, column_widths=[3, 2],
        margin_bottom=14,
    )
    details.append_layout_element(Table.TableCell(
        description.no_borders(), padding_right=12,
    ))
    details.append_layout_element(Table.TableCell(nearby.no_borders()))
    layout.append_layout_element(details.no_borders())

    viewing = FixedColumnWidthTable(
        number_of_rows=2, number_of_columns=2, column_widths=[3, 2],
    )
    for value, size, bold in [
        ("Arrange a viewing", 17, True),
        (f"Listing reference: {listing['reference']}", 10, False),
    ]:
        text = Table.TableCell(
            paragraph(value, size, "FFFFFF", bold),
            background_color=HexColor(FOREST), padding_left=12, padding_right=12,
            padding_top=7, padding_bottom=7,
        )
        viewing.append_layout_element(text)
        if bold:
            viewing.append_layout_element(Table.TableCell(
                ChunkWithURL(
                    "VIEW SAMPLE LISTING", listing["url"],
                    font="Helvetica-Bold", font_size=11,
                    font_color=HexColor("F1D9B3"),
                    vertical_alignment=LayoutElement.VerticalAlignment.MIDDLE,
                ),
                row_span=2, background_color=HexColor(FOREST),
                padding_top=10, padding_bottom=10,
                padding_left=12, padding_right=12,
            ))
    layout.append_layout_element(viewing.no_borders())
    layout.append_layout_element(paragraph(
        "Illustrative data only. The link is a demo address.", 9, MUTED,
    ))
