INK, MUTED, ACCENT, LIGHT, PAPER = "211E3B", "6A638A", "6357C3", "EFECFD", "F8F7FD"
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

def registration_qr(registration_id):
    png = BytesIO()
    segno.make_qr(registration_id).save(png, kind="png", scale=8, border=4,
                                        dark="black", light="white")
    return Image(png.getvalue(), size=(97, 97))


def ticket(page, attendee, top):
    box(page, 34, top, 527, 150, "FFFFFF")
    box(page, 34, top, 10, 150, ACCENT)
    label(page, "PYTHON COMMUNITY DAY   /   ADMISSION", 52, top + 16, 375, 10, ACCENT, True)
    label(page, attendee["name"], 52, top + 37, 365, 23, INK, True)
    label(page, attendee["organization"], 52, top + 67, 365, 11, MUTED)
    label(page, "16 January 2027  |  09:00  |  Main hall", 52, top + 94, 365, 11, INK)
    label(page, "Registration: " + attendee["registration_id"], 52, top + 119, 365, 10, ACCENT, True)
    registration_qr(attendee["registration_id"]).paint(
        (445, H - top - 119, 97, 97), page)


def badge(page, attendee, x, top):
    box(page, x, top, 250, 132, "FFFFFF")
    box(page, x, top, 250, 30, ACCENT)
    label(page, "PYTHON COMMUNITY DAY", x + 12, top + 10, 226, 10, "FFFFFF", True)
    label(page, attendee["name"], x + 12, top + 47, 226, 22, INK, True)
    label(page, attendee["organization"], x + 12, top + 79, 226, 11, MUTED)
    label(page, "ATTENDEE  |  " + attendee["registration_id"], x + 12, top + 107, 226, 9, ACCENT, True)
