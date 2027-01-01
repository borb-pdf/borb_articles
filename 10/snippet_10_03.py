WIDTH, HEIGHT = 1684, 1191
INK = HexColor("15334B")
TEAL = HexColor("197A89")
GOLD = HexColor("D18A36")
PALE = HexColor("EAF4F4")
GRAY = HexColor("536877")
WHITE = HexColor("FFFFFF")
LIGHT = HexColor("F4F6F7")

document = Document()
page = Page(width_in_points=WIDTH, height_in_points=HEIGHT)
document.append_page(page)

def block(x, top, width, height, color):
    Shape([(0, 0), (width, 0), (width, height), (0, height), (0, 0)],
          fill_color=color, stroke_color=None).paint(
        (x, HEIGHT - top - height, width, height), page)

def text(value, x, top, width, size=24, color=INK, bold=False):
    Chunk(value, font="Helvetica-Bold" if bold else "Helvetica",
          font_size=size, font_color=color).paint(
        (x, HEIGHT - top - size - 5, width, size + 5), page)

def paragraph(value, x, top, width, height, size=25):
    Paragraph(value, font_size=size, font_color=INK).paint(
        (x, HEIGHT - top - height, width, height), page)

block(0, 0, WIDTH, 200, INK)
block(44, 35, 140, 6, TEAL)
text("THERMAL SYSTEMS / RESEARCH POSTER", 44, 59, 1400, 23, WHITE, True)
text("How a room changes the cooling of water", 44, 102, 1580, 58, WHITE, True)
text("A reproducible simulation  |  Method, measurements and results", 46, 169, 1500, 21, WHITE)
