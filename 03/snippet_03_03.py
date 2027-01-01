INK, MUTED, ACCENT, LIGHT, PAPER = "153D35", "586C62", "3B7A58", "EAF4EA", "FBFBF5"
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
box(page, 0, 0, W, 150, INK)
label(page, "STUDIO   /   FIELD & FORM", 34, 23, 527, 11, "B8DCB7", True)
label(page, "Project quotation", 34, 55, 527, 32, "FFFFFF", True)
label(page, f"{brief['reference']}   |   Prepared {brief['date']}", 34, 109, 527, 12, "FFFFFF")
label(page, "PREPARED FOR", 34, 173, 235, 10, ACCENT, True)
label(page, brief["client"], 34, 194, 245, 19, INK, True)
label(page, brief["contact"], 34, 221, 245, 11, MUTED)
label(page, "PROJECT", 310, 173, 250, 10, ACCENT, True)
paragraph(page, brief["project"], 310, 194, 250, 17, INK)
