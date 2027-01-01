document = Document()
page = Page()
document.append_page(page)
layout = SingleColumnLayout(
    page, margin_left=42, margin_right=42, margin_top=40, margin_bottom=40,
)

ink = HexColor("202C35")
muted = HexColor("53666B")
cream = HexColor("FFF9ED")
yellow = HexColor("E6B625")
navy = HexColor("223744")

layout.append_layout_element(
    Chunk("THE DESIGN CABINET  /  EXHIBIT " + exhibit["number"],
          font="Helvetica-Bold", font_size=11, font_color=muted)
)
layout.append_layout_element(
    Chunk(exhibit["name"], font="Times-Bold", font_size=38, font_color=ink,
          margin_top=10, margin_bottom=8)
)
layout.append_layout_element(
    Chunk(exhibit["collection"].upper(), font_size=11, font_color=muted)
)
