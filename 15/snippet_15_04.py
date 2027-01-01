pack = Document()
cover = new_page(pack)
block(cover, 0, 0, W, 390, INK)
block(cover, 40, 45, 80, 5, "D9A675")
text(cover, "R I D G E W A Y   L O G I S T I C S", 40, 70, 515, 12, WHITE, True)
text(cover, "February", 40, 113, 515, 34, WHITE, font="Times-Roman")
text(cover, "Board meeting pack", 40, 165, 515, 43, WHITE, font="Times-Roman")
text(cover, meeting_date, 40, 265, 515, 16, "C5D3DF")
text(cover, "Board discussion copy  /  Fictional example", 40, 305, 515, 11,
     "C5D3DF")

text(cover, "Decision at a glance", 40, 422, 515, 22, INK, True)
block(cover, 40, 468, 515, 116, PALE)
text(cover, "CAPACITY PROPOSAL", 56, 483, 483, 10, ACCENT, True)
text(cover, f"EUR {requested_budget:,}", 56, 507, 220, 28, INK, True)
text(cover, "Requested investment in one additional packing station.",
     56, 550, 483, 12)
text(cover, "What to read before the meeting", 40, 613, 515, 17, INK, True)
for index, value in enumerate([
    "Agenda and open actions",
    "Operating performance against targets",
    "Capacity proposal and supporting cost estimate",
]):
    top = 655 + index * 31
    block(cover, 40, top + 5, 6, 6, ACCENT)
    text(cover, value, 55, top, 500, 12)
block(cover, 40, 779, 515, 1, ACCENT)
text(cover, "Turn the page for a clickable contents list.", 40, 790, 515, 10, MUTED)

contents = TableOfContents(
    table_of_contents_title="Meeting contents",
    table_of_contents_font_size=16,
    table_of_contents_font_color=HexColor(INK),
)
pack.append_page(contents)
