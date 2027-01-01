INK = HexColor("15334B")
TEAL = HexColor("197A89")
PALE = HexColor("EAF4F4")
GRAY = HexColor("536877")
WHITE = HexColor("FFFFFF")
LIGHT = HexColor("F4F6F7")

document = Document()
page = Page(width_in_points=1684, height_in_points=1191)  # A2 landscape
document.append_page(page)
layout = SingleColumnLayout(
    page, margin_left=44, margin_right=44, margin_top=44, margin_bottom=44,
)

banner = FixedColumnWidthTable(3, 1, background_color=INK)
for value, size, bold in [
    ("THERMAL SYSTEMS  /  RESEARCH POSTER", 23, True),
    ("How a room changes the cooling of water", 58, True),
    ("A reproducible simulation  |  Method, measurements and results", 24, False),
]:
    banner.append_layout_element(Table.TableCell(
        Paragraph(value, font_size=size, font_color=WHITE,
                  font="Helvetica-Bold" if bold else "Helvetica"),
        padding_left=24, padding_right=24, padding_top=12, padding_bottom=12,
    ))
layout.append_layout_element(banner.no_borders())
