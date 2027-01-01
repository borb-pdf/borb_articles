INK = HexColor("211E3B")
MUTED = HexColor("6A638A")
ACCENT = HexColor("6357C3")
LIGHT = HexColor("EFECFD")
WHITE = HexColor("FFFFFF")


def registration_qr(registration_id):
    png = BytesIO()
    segno.make_qr(registration_id).save(
        png, kind="png", scale=8, border=4, dark="black", light="white",
    )
    return Image(png.getvalue(), size=(97, 97),
                 horizontal_alignment=LayoutElement.HorizontalAlignment.MIDDLE,
                 vertical_alignment=LayoutElement.VerticalAlignment.MIDDLE)


def ticket(attendee):
    details = FixedColumnWidthTable(number_of_rows=5, number_of_columns=1)
    details.append_layout_element(Paragraph(
        "PYTHON COMMUNITY DAY  /  ADMISSION", font_size=10,
        font="Helvetica-Bold", font_color=ACCENT,
    ))
    details.append_layout_element(Paragraph(
        attendee["name"], font_size=22, font="Helvetica-Bold", font_color=INK,
    ))
    details.append_layout_element(Paragraph(
        attendee["organization"], font_size=11, font_color=MUTED,
    ))
    details.append_layout_element(Paragraph(
        "16 January 2027  |  09:00  |  Main hall", font_size=11, font_color=INK,
    ))
    details.append_layout_element(Paragraph(
        "Registration: " + attendee["registration_id"], font_size=10,
        font="Helvetica-Bold", font_color=ACCENT,
    ))
    details.no_borders().set_padding_on_all_cells(2, 0, 0, 2)

    card = FixedColumnWidthTable(
        number_of_rows=1, number_of_columns=2, column_widths=[3, 1],
        border_color=ACCENT, border_width_left=4, background_color=LIGHT,
        margin_top=10, margin_bottom=10,
    )
    card.append_layout_element(details)
    card.append_layout_element(registration_qr(attendee["registration_id"]))
    return card.no_borders().set_padding_on_all_cells(10, 10, 10, 10)


def badge(attendee):
    card = FixedColumnWidthTable(
        number_of_rows=4, number_of_columns=1, background_color=LIGHT,
        padding_top=10, padding_bottom=10, padding_left=10, padding_right=10,
    )
    card.append_layout_element(Paragraph(
        "PYTHON COMMUNITY DAY", font_size=10, font="Helvetica-Bold", font_color=ACCENT,
    ))
    card.append_layout_element(Paragraph(
        attendee["name"], font_size=22, font="Helvetica-Bold", font_color=INK,
    ))
    card.append_layout_element(Paragraph(
        attendee["organization"], font_size=11, font_color=MUTED,
    ))
    card.append_layout_element(Paragraph(
        "ATTENDEE  |  " + attendee["registration_id"], font_size=9,
        font="Helvetica-Bold", font_color=ACCENT,
    ))
    return card.no_borders().set_padding_on_all_cells(5, 0, 0, 5)
