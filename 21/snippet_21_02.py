NAVY = HexColor("17324A")
TEAL = HexColor("087E8B")
PALE = HexColor("EAF2F4")
MUTED = HexColor("556C79")
WHITE = HexColor("FFFFFF")


def text(page, value, x, top, width, size=12, color=NAVY, bold=False):
    Chunk(
        str(value), font_size=size, font_color=color,
        font="Helvetica-Bold" if bold else "Helvetica",
    ).paint((x, 842 - top - size, width, size), page)


def block(page, x, top, width, height, color):
    Shape(
        coordinates=[(0, 0), (width, 0), (width, height), (0, height), (0, 0)],
        fill_color=color, stroke_color=None,
    ).paint((x, 842 - top - height, width, height), page)
