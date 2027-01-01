def paragraph(value, size=12, color=INK, bold=False, **style):
    return Paragraph(
        str(value), font_size=size, font_color=HexColor(color),
        font="Helvetica-Bold" if bold else "Helvetica", **style,
    )


def new_layout(document, margin_top=40):
    page = Page()
    document.append_page(page)
    return SingleColumnLayout(
        page, margin_left=40, margin_right=40,
        margin_top=margin_top, margin_bottom=40,
    )


def branded_header(layout, section):
    layout.append_layout_element(paragraph(
        "R I D G E W A Y   /   B O A R D", 10, INK, True,
        border_color=HexColor(INK), border_width_top=3,
        padding_top=10, margin_bottom=5,
    ))
    layout.append_layout_element(paragraph(
        section, 10, MUTED, margin_top=5, margin_bottom=15,
    ))


def section_heading(layout, title):
    layout.append_layout_element(Heading(
        title, outline_level=0, font_size=25,
        font_color=HexColor(INK), margin_top=12, margin_bottom=20,
    ))


def footer(layout, number):
    layout.append_layout_element(paragraph(
        f"FICTIONAL BOARD MATERIAL   |   {meeting_date}   |   {number}",
        9, MUTED, margin_top=24, padding_top=8,
        border_color=HexColor(ACCENT), border_width_top=1,
    ))


def table(headers, rows, widths):
    result = FixedColumnWidthTable(
        number_of_rows=len(rows) + 1, number_of_columns=len(headers),
        column_widths=widths, margin_bottom=20,
    )
    for index, row in enumerate([headers] + rows):
        for value in row:
            result.append_layout_element(Table.TableCell(
                paragraph(value, 11, WHITE if index == 0 else INK, index == 0),
                background_color=HexColor(
                    INK if index == 0 else "F0F3F4" if index % 2 else WHITE
                ),
                padding_left=9, padding_right=9, padding_top=9, padding_bottom=9,
            ))
    return result.no_borders()


def panel(lines, background=PALE, padding=8):
    """Build a full-width panel with one row per line of text."""
    result = FixedColumnWidthTable(number_of_rows=len(lines), number_of_columns=1)
    for line in lines:
        result.append_layout_element(Table.TableCell(
            line, background_color=HexColor(background),
            padding_left=16, padding_right=16, padding_top=padding, padding_bottom=padding,
        ))
    return result.no_borders()
