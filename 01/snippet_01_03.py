INK, MUTED, ACCENT, LIGHT, PAPER = "172D3B", "536A78", "137F78", "DDF2ED", "F5F7F9"
W, H = 595, 842

def box(page, x, top, width, height, color):
    Shape(
        coordinates=[(0, 0), (width, 0), (width, height), (0, height), (0, 0)],
        fill_color=HexColor(color), stroke_color=None,
    ).paint((x, H - top - height, width, height), page)


def label(page, value, x, top, width, size=11, color=INK, bold=False):
    text = Chunk(str(value), font="Helvetica-Bold" if bold else "Helvetica",
                 font_color=HexColor(color), font_size=size)
    text_width, text_height = text.get_size((width, 100))
    assert text_width <= width, f"Text too wide: {value}"
    text.paint((x, H - top - text_height, width, text_height), page)


def paragraph(page, value, x, top, width, size=11, color=INK):
    text = Paragraph(value, font_size=size, font_color=HexColor(color))
    _, height = text.get_size((width, 200))
    text.paint((x, H - top - height, width, height), page)
    return height

document = Document()
page = Page(width_in_points=W, height_in_points=H)
document.append_page(page)
box(page, 0, 0, W, H, PAPER)
box(page, 0, 0, W, 136, INK)
label(page, "FIELDNOTE RETAIL  /  MANAGEMENT REPORT", 34, 24, 527, 10, "95DCD1", True)
label(page, "Monthly business review", 34, 52, 527, 28, "FFFFFF", True)
label(page, f"Reporting month: {latest}   |   Fictional data", 34, 98, 527, 11, "FFFFFF")
