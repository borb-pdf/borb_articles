navy = HexColor("233C46")
teal = HexColor("176F70")

document = Document()
page = Page()
document.append_page(page)
layout = SingleColumnLayout(
    page, margin_top=48, margin_bottom=48,
    margin_left=42, margin_right=42,
)
layout.append_layout_element(Paragraph(
    "MERIDIAN STUDIO  /  PEOPLE", font="Helvetica-Bold",
    font_size=11, font_color=teal, margin_bottom=8,
))
layout.append_layout_element(Paragraph(
    "Team contact directory", font="Helvetica-Bold",
    font_size=29, font_color=navy, margin_bottom=6,
))
layout.append_layout_element(Paragraph(
    f"{len(contacts)} contacts  |  Fictional example",
    font_size=12, font_color=teal, margin_bottom=20,
))
