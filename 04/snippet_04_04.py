for start in range(0, len(attendees), 8):
    layout = event_sheet(
        "Name badges", "DEMO EVENT  |  PRINT, CUT AND INSERT INTO BADGE HOLDERS",
    )
    batch = attendees[start:start + 8]
    grid = FixedColumnWidthTable(number_of_rows=(len(batch) + 1) // 2,
                                 number_of_columns=2, margin_top=10)
    for attendee in batch:
        grid.append_layout_element(badge(attendee))
    if len(batch) % 2:
        grid.append_layout_element(Paragraph(" "))

    grid.no_borders().set_padding_on_all_cells(8, 8, 8, 8)
    layout.append_layout_element(grid)
