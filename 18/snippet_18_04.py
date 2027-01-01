report = Document()
page = Page()
report.append_page(page)
layout = SingleColumnLayout(
    page, margin_top=40, margin_bottom=40, margin_left=42, margin_right=42,
)

ink = HexColor("233C46")
muted = HexColor("526871")
teal = HexColor("174E67")
paper = HexColor("F0F6F7")
white = HexColor("FFFFFF")
green = HexColor("1E7860")
orange = HexColor("AB492D")

header = FixedColumnWidthTable(3, 1, background_color=teal, padding_left=18,
                              padding_right=18, padding_top=14, padding_bottom=14)
header.append_layout_element(Chunk("NORTHLINE  /  DESIGN OPERATIONS",
                                    font="Helvetica-Bold", font_size=11,
                                    font_color=HexColor("C6E2E9")))
header.append_layout_element(Chunk("Brand health check", font="Helvetica-Bold",
                                    font_size=32, font_color=white))
header.append_layout_element(Chunk("A four-document sample audit", font_color=white))
layout.append_layout_element(header.no_borders().set_padding_on_all_cells(4, 0, 0, 4))

passed = sum(not issues for _, issues in findings)
summary = FixedColumnWidthTable(2, 3, background_color=paper, padding_top=8,
                               padding_bottom=8)
for number in (len(findings), passed, len(findings) - passed):
    summary.append_layout_element(
        Chunk(str(number), font="Helvetica-Bold", font_size=34, font_color=teal)
    )
for label in ("FILES CHECKED", "ON BRAND", "NEED REVIEW"):
    summary.append_layout_element(
        Chunk(label, font="Helvetica-Bold", font_size=10, font_color=muted)
    )
layout.append_layout_element(summary.no_borders().set_padding_on_all_cells(6, 16, 16, 6))
