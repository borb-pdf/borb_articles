INK = HexColor("233F39")
MUTED = HexColor("62756F")
PALE = HexColor("F4F4ED")
WHITE = HexColor("FFFFFF")
document = Document()


def text(value, size=11, color=INK, bold=False, **style):
    return Paragraph(str(value), font_size=size, font_color=color,
                     font="Helvetica-Bold" if bold else "Helvetica", **style)


def collection_page(category):
    page = Page()
    document.append_page(page)
    layout = SingleColumnLayout(page, margin_left=38, margin_right=38,
                                margin_top=38, margin_bottom=38)
    layout.append_layout_element(text("A L D E R   &   C O A S T", 13, MUTED, True))
    layout.append_layout_element(text(f"{category} collection", 32, INK, True))
    layout.append_layout_element(text("TRADE CATALOG / JANUARY 2027 EDITION", 10, MUTED,
                                      margin_top=4, margin_bottom=10))
    return layout
