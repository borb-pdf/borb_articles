INK = HexColor("3C3A2D")
OLIVE = HexColor("52634E")
BRICK = HexColor("A44F3B")
GREEN = HexColor("E2E7D4")
CREAM = HexColor("FFF9ED")


def amount_for_servings(amount, base):
    return f"{amount * SERVINGS / base:g}"


def section_title(value):
    return Paragraph(value, font="Times-Bold", font_size=21, font_color=BRICK)
