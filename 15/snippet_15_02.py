def block(page, x, top, width, height, color):
    Shape(
        coordinates=[(0, 0), (width, 0), (width, height),
                     (0, height), (0, 0)],
        fill_color=HexColor(color),
        stroke_color=None,
    ).paint((x, H - top - height, width, height), page)


def text(page, value, x, top, width, size=12, color=INK, bold=False,
         font=None):
    item = Paragraph(
        value, font_size=size, font_color=HexColor(color),
        font=font or ("Helvetica-Bold" if bold else "Helvetica"),
        multiplied_leading=1.35,
    )
    _, height = item.get_size((width, 500))
    item.paint((x, H - top - height, width, height), page)


def new_page(document):
    page = Page(width_in_points=W, height_in_points=H)
    document.append_page(page)
    return page


def branded_header(page, section, number):
    block(page, 0, 0, W, 9, INK)
    text(page, "R I D G E W A Y   /   B O A R D", 40, 24, 515, 10, INK, True)
    text(page, section, 40, 46, 515, 10, MUTED)
    block(page, 40, 779, 515, 1, ACCENT)
    text(page, f"FICTIONAL BOARD MATERIAL   |   {meeting_date}   |   {number}",
         40, 790, 515, 9, MUTED)


def section_heading(page, title, top=85):
    Heading(
        title, outline_level=0, font_size=25,
        font_color=HexColor(INK),
    ).paint((40, H - top - 48, 515, 48), page)


def show_rows(page, headers, rows, x_positions, widths, top):
    block(page, 40, top, 515, 31, INK)
    for x, width, value in zip(x_positions, widths, headers):
        text(page, str(value), x, top + 8, width, 10, WHITE, True)
    for i, row in enumerate(rows):
        y = top + 31 + 34 * i
        block(page, 40, y, 515, 34, "F0F3F4" if i % 2 == 0 else WHITE)
        for x, width, value in zip(x_positions, widths, row):
            text(page, str(value), x, y + 9, width, 11)
