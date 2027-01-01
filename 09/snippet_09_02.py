WIDTH, HEIGHT = 595, 842
INK = HexColor("15283F")
BLUE = HexColor("0A7A86")
PALE = HexColor("EAF4F4")
SOFT = HexColor("F1F4F7")
WHITE = HexColor("FFFFFF")
MUTED = HexColor("526273")

def label(page, text, x, top, size=12, color=INK, bold=False, width=510):
    Chunk(text, font="Helvetica-Bold" if bold else "Helvetica",
          font_size=size, font_color=color).paint(
        (x, HEIGHT - top - size - 4, width, size + 4), page
    )

def block(page, x, top, width, height, color):
    Shape([(0, 0), (width, 0), (width, height), (0, height), (0, 0)],
          fill_color=color, stroke_color=None).paint(
        (x, HEIGHT - top - height, width, height), page
    )

def body(page, text, x, top, width, height, size=13):
    Paragraph(text, font_size=size, font_color=INK).paint(
        (x, HEIGHT - top - height, width, height), page
    )

def footer(page, number):
    block(page, 40, 790, 515, 2, BLUE)
    label(page, "SIGNAL / 2026     TECH CONFERENCE", 40, 805, 10, MUTED)
    label(page, f"{number:02}", 530, 805, 10, MUTED, True, 25)

document = Document()
