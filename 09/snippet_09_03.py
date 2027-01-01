overview = Page()
document.append_page(overview)
layout = SingleColumnLayout(overview, margin_top=40, margin_bottom=40)
banner = FixedColumnWidthTable(3, 1, background_color=INK)
banner.append_layout_element(cell(Paragraph(
    "18-19 JUNE 2026  /  FICTIONAL EVENT",
    font_size=11, font="Helvetica-Bold", font_color=WHITE,
)))
banner.append_layout_element(cell(Paragraph(
    "SIGNAL", font_size=44, font="Helvetica-Bold", font_color=WHITE,
)))
banner.append_layout_element(cell(Paragraph(
    "The human side of software.", font_size=20, font_color=WHITE,
)))
layout.append_layout_element(banner.no_borders())
layout.append_layout_element(Paragraph(
    "At a glance", font_size=25, font="Helvetica-Bold", font_color=INK,
    margin_top=20, margin_bottom=6,
))
layout.append_layout_element(Paragraph(
    "Two days / Six sessions / Three rooms", font_size=12, font_color=MUTED,
))
for day in days:
    agenda = [session for session in sessions if session["day"] == day]
    table = FixedColumnWidthTable(
        len(agenda) + 1, 3, column_widths=[15, 52, 33],
    )
    table.append_layout_element(cell(Paragraph(
        day, font_size=12, font="Helvetica-Bold", font_color=WHITE,
    ), BLUE, span=3))
    for session in agenda:
        table.append_layout_element(cell(Paragraph(
            session["time"], font_size=13, font="Helvetica-Bold", font_color=BLUE,
        ), SOFT, padding=16))
        table.append_layout_element(cell(Paragraph(
            session["title"], font_size=12, font="Helvetica-Bold", font_color=INK,
        ), SOFT, padding=16))
        table.append_layout_element(cell(Paragraph(
            f'{session["speaker"]} / {session["room"]}',
            font_size=10, font_color=MUTED,
        ), SOFT, padding=16))
    layout.append_layout_element(table.no_borders())

layout.append_layout_element(Paragraph(
    "Open the session index on the next page to jump directly to a day's program.",
    font_size=12, font_color=MUTED,
))
