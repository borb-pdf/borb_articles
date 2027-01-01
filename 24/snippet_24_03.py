INK = HexColor("3C3A2D")
CREAM = HexColor("FFF9ED")
OLIVE = HexColor("52634E")
BRICK = HexColor("A44F3B")
GREEN = HexColor("E2E7D4")


def rect(page, x, top, width, height, color):
    Shape([(0, 0), (width, 0), (width, height), (0, height), (0, 0)],
          fill_color=color, stroke_color=None).paint((x, 842-top-height, width, height), page)


def text(page, value, x, top, width, size=11, color=INK, font="Helvetica"):
    Chunk(str(value), font_size=size, font_color=color, font=font).paint((x, 842-top-size, width, size), page)


def prose(page, value, x, top, width, height, size=12):
    Paragraph(value, font_size=size, font_color=INK).paint((x, 842-top-height, width, height), page)


def amount_for_servings(amount, base):
    return f"{amount * SERVINGS / base:g}"
