INK = HexColor("15283F")
BLUE = HexColor("0A7A86")
PALE = HexColor("EAF4F4")
SOFT = HexColor("F1F4F7")
WHITE = HexColor("FFFFFF")
MUTED = HexColor("526273")


def cell(element, background=None, span=1, padding=12):
    return Table.TableCell(
        element, background_color=background, column_span=span,
        padding_top=padding, padding_bottom=padding,
        padding_left=12, padding_right=12,
    )


document = Document()
