WIDTH, HEIGHT = 595, 842
INK = "18313B"
TEAL = "007C78"
PALE = "E7F5F1"
LIGHT = "F3F6F7"
AMBER = "AA4E16"
WHITE = "FFFFFF"

document = Document()

def box(top, left, width, height):
    return (left, HEIGHT - top - height, width, height)

def rect(page, x, top, w, h, color):
    Shape(
        coordinates=[(0, 0), (w, 0), (w, h), (0, h), (0, 0)],
        fill_color=HexColor(color),
        stroke_color=HexColor(color),
    ).paint(box(top, x, w, h), page)

def text(page, value, x, top, w, size=11, color=INK, bold=False):
    Chunk(
        str(value),
        font="Helvetica-Bold" if bold else "Helvetica",
        font_size=size, font_color=HexColor(color),
    ).paint(box(top, x, w, size + 8), page)

def new_page(number, title, subtitle):
    page = Page(width_in_points=WIDTH, height_in_points=HEIGHT)
    document.append_page(page)
    rect(page, 0, 0, WIDTH, 115, INK)
    text(page, "NORTHLINE  /  FULFILMENT", 40, 22, 400, 10, "A5DCD4", True)
    text(page, title, 40, 44, 515, 28, WHITE, True)
    text(page, subtitle, 40, 83, 515, 11, WHITE)
    rect(page, 40, 795, 515, 2, TEAL)
    text(page, "DEMO DATA   /   BATCH NL-2401", 40, 804, 420, 9)
    text(page, f"{number} / 3", 505, 804, 50, 9, INK, True)
    return page
