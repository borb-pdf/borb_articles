contents = TableOfContents(
    table_of_contents_title="Session index",
    table_of_contents_font_color=BLUE,
    table_of_contents_font_size=26,
)
document.append_page(contents)

for day in days:
    page = Page()
    document.append_page(page)
    layout = SingleColumnLayout(page, margin_top=40, margin_bottom=40)
    layout.append_layout_element(Paragraph(
        "SIGNAL  /  SESSION PROGRAM", font_size=11,
        font="Helvetica-Bold", font_color=BLUE, margin_bottom=8,
    ))
    layout.append_layout_element(Heading(
        day, outline_level=0, font_size=26, font_color=INK,
        margin_top=8, margin_bottom=16,
    ))

    for session in (s for s in sessions if s["day"] == day):
        card = FixedColumnWidthTable(5, 1, background_color=PALE, margin_bottom=16)
        card.append_layout_element(cell(Paragraph(
            f'{session["time"]}  /  {session["track"].upper()}',
            font_color=BLUE, font="Helvetica-Bold", font_size=11,
        ), padding=10))
        card.append_layout_element(cell(Heading(
            session["title"], outline_level=1, font_size=20,
            font=Standard14Fonts.get("Helvetica-Bold"), font_color=INK,
        ), padding=8))
        card.append_layout_element(cell(Paragraph(
            f'{session["speaker"]}  |  {session["room"]}',
            font_size=12, font_color=MUTED,
        ), padding=8))
        card.append_layout_element(cell(Paragraph(
            session["details"], font_size=13, font_color=INK,
        ), padding=8))
        card.append_layout_element(cell(ChunkWithURL(
            "Example session resource", "https://example.org/",
            font_color=BLUE, font_size=11,
        ), padding=8))
        layout.append_layout_element(card.no_borders())
