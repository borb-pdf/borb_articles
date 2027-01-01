pack = Document()
cover = new_layout(pack)
cover.append_layout_element(panel([
    paragraph("R I D G E W A Y   L O G I S T I C S", 12, WHITE, True),
    Paragraph("February", font_size=34, font="Times-Roman", font_color=HexColor(WHITE)),
    Paragraph("Board meeting pack", font_size=43, font="Times-Roman",
              font_color=HexColor(WHITE)),
    paragraph(meeting_date, 16, "C5D3DF"),
    paragraph("Board discussion copy  /  Fictional example", 11, "C5D3DF"),
], background=INK, padding=16))

cover.append_layout_element(paragraph(
    "Decision at a glance", 22, INK, True, margin_top=32, margin_bottom=15,
))
cover.append_layout_element(panel([
    paragraph("CAPACITY PROPOSAL", 10, ACCENT, True),
    paragraph(f"EUR {requested_budget:,}", 28, INK, True),
    paragraph("Requested investment in one additional packing station.", 12),
]))
cover.append_layout_element(paragraph(
    "What to read before the meeting", 17, INK, True, margin_top=28, margin_bottom=12,
))
reading_list = UnorderedList()
for item in [
    "Agenda and open actions",
    "Operating performance against targets",
    "Capacity proposal and supporting cost estimate",
]:
    reading_list.append_layout_element(paragraph(item, 13, padding_top=5, padding_bottom=5))
cover.append_layout_element(reading_list)
cover.append_layout_element(paragraph(
    "Turn the page for a clickable contents list.", 10, MUTED,
    margin_top=24, border_color=HexColor(ACCENT), border_width_top=1, padding_top=8,
))

contents = TableOfContents(
    table_of_contents_title="Meeting contents",
    table_of_contents_font_size=16,
    table_of_contents_font_color=HexColor(INK),
)
pack.append_page(contents)
