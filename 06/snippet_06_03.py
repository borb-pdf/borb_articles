WIDTH, HEIGHT = 595, 842
INK = "233F39"
MUTED = "62756F"
PALE = "F4F4ED"
WHITE = "FFFFFF"
document = Document()

def box(top, x, w, h):
    return (x, HEIGHT - top - h, w, h)

def rect(page, x, top, w, h, color):
    Shape(
        coordinates=[(0, 0), (w, 0), (w, h), (0, h), (0, 0)],
        fill_color=HexColor(color), stroke_color=HexColor(color),
    ).paint(box(top, x, w, h), page)

def text(page, value, x, top, w, size=11, color=INK, bold=False):
    Chunk(
        str(value), font="Helvetica-Bold" if bold else "Helvetica",
        font_size=size, font_color=HexColor(color),
    ).paint(box(top, x, w, size + 8), page)

def collection_page(category, page_number):
    page = Page(width_in_points=WIDTH, height_in_points=HEIGHT)
    document.append_page(page)
    rect(page, 0, 0, WIDTH, 125, INK)
    text(page, "A L D E R   &   C O A S T", 38, 21, 500, 12, "D4DFCC", True)
    text(page, f"{category} collection", 38, 48, 510, 30, WHITE, True)
    text(page, "TRADE CATALOG   /   JANUARY 2027 EDITION", 38, 96, 510, 10, WHITE)
    rect(page, 38, 793, 519, 1, INK)
    text(page, "Illustrative products and prices  /  Stock subject to change", 38, 806, 470, 9, MUTED)
    text(page, f"{page_number:02d}", 531, 805, 35, 10, INK, True)
    return page
