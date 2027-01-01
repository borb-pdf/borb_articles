WIDTH, HEIGHT = 842, 595
NAVY = "233A54"
GOLD = "AF8C4B"
CREAM = "F9F6EE"
WHITE = "FFFFFF"
MUTED = "627080"
document = Document()

def box(top, x, w, h):
    return (x, HEIGHT - top - h, w, h)

def rect(page, x, top, w, h, color):
    Shape(
        coordinates=[(0, 0), (w, 0), (w, h), (0, h), (0, 0)],
        fill_color=HexColor(color), stroke_color=HexColor(color),
    ).paint(box(top, x, w, h), page)

def text(page, value, x, top, w, size, color=NAVY, font="Helvetica", center=True):
    element = Chunk(
        str(value), font=font, font_size=size, font_color=HexColor(color),
        horizontal_alignment=LayoutElement.HorizontalAlignment.MIDDLE
        if center else LayoutElement.HorizontalAlignment.LEFT,
    )
    element.paint(box(top, x, w, size + 8), page)

def template():
    page = Page(width_in_points=WIDTH, height_in_points=HEIGHT)
    document.append_page(page)
    rect(page, 0, 0, WIDTH, HEIGHT, CREAM)
    rect(page, 18, 18, WIDTH - 36, HEIGHT - 36, NAVY)
    rect(page, 23, 23, WIDTH - 46, HEIGHT - 46, CREAM)
    rect(page, 30, 30, WIDTH - 60, HEIGHT - 60, GOLD)
    rect(page, 32, 32, WIDTH - 64, HEIGHT - 64, CREAM)
    for x in (47, WIDTH - 55):
        for y in (47, HEIGHT - 55):
            rect(page, x, y, 8, 8, GOLD)
    text(page, "N O R T H L I N E   /   S T U D I O   A C A D E M Y",
         60, 65, 722, 12, NAVY, "Helvetica-Bold")
    text(page, "Certificate of completion", 60, 104, 722, 35, NAVY, "Times-Roman")
    rect(page, 315, 156, 212, 2, GOLD)
    return page
