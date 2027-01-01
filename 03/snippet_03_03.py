INK = HexColor("153D35")
MUTED = HexColor("586C62")
ACCENT = HexColor("3B7A58")
LIGHT = HexColor("EAF4EA")
WHITE = HexColor("FFFFFF")

document = Document()
page = Page()
document.append_page(page)
layout = SingleColumnLayout(page, margin_top=40, margin_bottom=38,
                            margin_left=34, margin_right=34)
layout.append_layout_element(Paragraph(
    "STUDIO   /   FIELD & FORM", font="Helvetica-Bold", font_size=11,
    font_color=ACCENT, margin_bottom=5,
))
layout.append_layout_element(Paragraph(
    "Project quotation", font="Helvetica-Bold", font_size=32,
    font_color=INK, margin_top=5, margin_bottom=5,
))
layout.append_layout_element(Paragraph(
    f"{brief['reference']}   |   Prepared {brief['date']}",
    font_color=MUTED, margin_top=5, margin_bottom=18,
))

details = FixedColumnWidthTable(number_of_rows=3, number_of_columns=2,
                                background_color=LIGHT)
for label in ("PREPARED FOR", "PROJECT"):
    details.append_layout_element(Paragraph(
        label, font="Helvetica-Bold", font_size=10, font_color=ACCENT,
    ))
for value in (brief["client"], brief["project"]):
    details.append_layout_element(Paragraph(
        value, font="Helvetica-Bold", font_size=17, font_color=INK,
    ))
details.append_layout_element(Paragraph(brief["contact"], font_size=11, font_color=MUTED))
details.append_layout_element(Paragraph(f"Delivery: {brief['delivery']}", font_size=11, font_color=MUTED))
details.no_borders().set_padding_on_all_cells(5, 12, 12, 5)
layout.append_layout_element(details)
