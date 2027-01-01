contents = TableOfContents(
    table_of_contents_title="Session index",
    table_of_contents_font_color=BLUE,
    table_of_contents_font_size=26,
)
document.append_page(contents)

for i, day in enumerate(days):
    page = Page(width_in_points=WIDTH, height_in_points=HEIGHT)
    document.append_page(page)
    block(page, 0, 0, WIDTH, 16, BLUE)
    label(page, "SIGNAL / SESSION PROGRAM", 40, 35, 11, MUTED, True)
    Heading(day, outline_level=0, font_size=26, font_color=INK).paint(
        (40, HEIGHT - 110, 515, 48), page
    )
    for row, session in enumerate(s for s in sessions if s["day"] == day):
        top = 140 + row * 194
        block(page, 40, top, 515, 175, PALE)
        block(page, 40, top, 7, 175, BLUE)
        label(page, f'{session["time"]}  /  {session["track"].upper()}',
              60, top + 15, 11, BLUE, True)
        Heading(session["title"], outline_level=1, font_size=20,
                font=Standard14Fonts.get("Helvetica-Bold"),
                font_color=INK, padding_top=1, padding_bottom=1).paint(
            (60, HEIGHT - top - 69, 485, 32), page
        )
        label(page, f'{session["speaker"]}  |  {session["room"]}',
              60, top + 72, 12, MUTED, True)
        body(page, session["details"], 60, top + 97, 470, 43)
        ChunkWithURL("Example session resource", "https://example.org/",
                     font_color=BLUE, font_size=11).paint(
            (60, HEIGHT - top - 160, 400, 18), page
        )
    footer(page, i + 3)

# Decorate the index after all headings have been collected.
block(contents, 0, 0, WIDTH, 16, BLUE)
label(contents, "SIGNAL / FIND YOUR SESSION", 40, 35, 11, MUTED, True)
body(contents, "Select a title to open its day\'s program, or browse using the navigation panel.",
     60, 390, 475, 76, 15)
footer(contents, 2)
