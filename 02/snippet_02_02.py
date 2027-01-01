INK, MUTED, ACCENT, LIGHT, PAPER = "1A314B", "687B91", "9C7538", "E9EFEF", "FFFFFF"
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
cover = TableOfContents(width_in_points=W, height_in_points=H,
                        table_of_contents_title="Evidence pack | Contents",
                        table_of_contents_font_color=HexColor(INK),
                        table_of_contents_font_size=24)
checks = Page(width_in_points=W, height_in_points=H)
register = Page(width_in_points=W, height_in_points=H)
pages = [cover, checks, register]
for page in pages:
    document.append_page(page)


def decorate_frame(page, index):
    box(page, 0, 0, W, 73, INK)
    label(page, "NORTHSTAR OPERATIONS   /   INTERNAL REVIEW", 34, 28, 527, 11, "FFFFFF", True)
    box(page, 34, 790, 527, 2, "DFE6EC")
    label(page, "DEMONSTRATION ONLY  |  Fictional company and records", 34, 808, 460, 9, MUTED)
    label(page, f"{index:02} / 03", 515, 808, 46, 9, MUTED)


def section_heading(page, title):
    heading = Heading(title, font_size=27, font_color=HexColor(INK), outline_level=0,
                      padding_top=1, padding_bottom=1)
    _, height = heading.get_size((527, 100))
    heading.paint((34, H - 111 - height, 527, height), page)
