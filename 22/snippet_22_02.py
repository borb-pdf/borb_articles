INK = HexColor("182B3A")
TEAL = HexColor("006F73")
PAPER = HexColor("E8F4F2")
SLATE = HexColor("657580")
WHITE = HexColor("FFFFFF")


def box(page, x, top, width, height, color):
    Shape([(0, 0), (width, 0), (width, height), (0, height), (0, 0)],
          fill_color=color, stroke_color=None).paint((x, 842-top-height, width, height), page)


def label(page, value, top, size=12, color=INK, bold=False, x=48, width=499):
    return Chunk(value, font="Helvetica-Bold" if bold else "Helvetica",
                 font_size=size, font_color=color).paint((x, 842-top-size, width, size), page)


def paragraph(page, value, top, height, x=48, width=499):
    Paragraph(value, font_size=12, font_color=INK).paint((x, 842-top-height, width, height), page)


def code(page, value, top, height):
    CodeSnippet(value, font_size=13, padding_left=12, padding_right=12,
                padding_top=10, padding_bottom=10).paint((48, 842-top-height, 499, height), page)
