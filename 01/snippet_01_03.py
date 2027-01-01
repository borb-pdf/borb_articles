INK = HexColor("172D3B")
MUTED = HexColor("536A78")
ACCENT = HexColor("137F78")
LIGHT = HexColor("EAF4F1")

document = Document()
page = Page()
document.append_page(page)
layout = SingleColumnLayout(page, margin_top=38, margin_bottom=34,
                           margin_left=34, margin_right=34)
layout.append_layout_element(Paragraph(
    "FIELDNOTE RETAIL  /  MANAGEMENT REPORT", font="Helvetica-Bold",
    font_size=10, font_color=ACCENT, margin_bottom=5,
))
layout.append_layout_element(Paragraph(
    "Monthly business review", font="Helvetica-Bold",
    font_size=30, font_color=INK, margin_top=5, margin_bottom=5,
))
layout.append_layout_element(Paragraph(
    f"Reporting month: {latest}   |   Fictional data", font_size=11,
    font_color=MUTED, margin_top=5, margin_bottom=16,
))
