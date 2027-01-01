def block(page, x, top, width, height, color):
    Shape(
        coordinates=[(0, 0), (width, 0), (width, height),
                     (0, height), (0, 0)],
        fill_color=HexColor(color),
        stroke_color=None,
    ).paint((x, H - top - height, width, height), page)


def text(page, value, x, top, width, size=12, color=INK, bold=False,
         font=None):
    item = Paragraph(
        value, font_size=size, font_color=HexColor(color),
        font=font or ("Helvetica-Bold" if bold else "Helvetica"),
        multiplied_leading=1.35,
    )
    _, height = item.get_size((width, 500))
    item.paint((x, H - top - height, width, height), page)


def place(page, element, x, top, width):
    _, height = element.get_size((width, 500))
    element.paint((x, H - top - height, width, height), page)
    return top + height


def table(headers, rows, widths):
    result = FixedColumnWidthTable(
        number_of_rows=len(rows) + 1,
        number_of_columns=len(headers),
        column_widths=widths,
    )
    for index, row in enumerate([headers] + rows):
        for value in row:
            result.append_layout_element(Table.TableCell(
                Paragraph(
                    str(value), font_size=11,
                    font="Helvetica-Bold" if index == 0 else "Helvetica",
                    font_color=HexColor(WHITE if index == 0 else INK),
                ),
                background_color=HexColor(
                    DARK if index == 0 else "EDF3F4" if index % 2 else WHITE
                ),
                padding_top=7, padding_bottom=7,
                padding_left=7, padding_right=7,
            ))
    return result.no_borders()


def footer(page, number):
    block(page, 40, 785, 515, 1, TEAL)
    text(page, f"{spec['name'].upper()}  /  v{spec['version']}  /  DEMO ONLY  /  {number:02}",
         40, 797, 515, 9, MUTED)
