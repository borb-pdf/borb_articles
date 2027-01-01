def paragraph(value, size=12, color=INK, bold=False, **style):
    return Paragraph(
        str(value), font_size=size, font_color=HexColor(color),
        font="Helvetica-Bold" if bold else "Helvetica", **style,
    )


def new_layout(document):
    page = Page()
    document.append_page(page)
    return SingleColumnLayout(
        page, margin_left=40, margin_right=40, margin_top=36, margin_bottom=36,
    )


def table(headers, rows, widths):
    result = FixedColumnWidthTable(
        number_of_rows=len(rows) + 1,
        number_of_columns=len(headers),
        column_widths=widths,
    )
    for index, row in enumerate([headers] + rows):
        for value in row:
            result.append_layout_element(Table.TableCell(
                paragraph(value, 11, WHITE if index == 0 else INK, index == 0),
                background_color=HexColor(
                    DARK if index == 0 else "EDF3F4" if index % 2 else WHITE
                ),
                padding_top=7, padding_bottom=7,
                padding_left=7, padding_right=7,
            ))
    return result.no_borders()


def footer(layout, number):
    layout.append_layout_element(paragraph(
        f"{spec['name'].upper()}  /  v{spec['version']}  /  DEMO ONLY  /  {number:02}",
        9, MUTED, margin_top=22, padding_top=8,
        border_color=HexColor(TEAL), border_width_top=1,
    ))
