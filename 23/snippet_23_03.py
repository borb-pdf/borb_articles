INK = HexColor("16323A")
MUTED = HexColor("63736F")
ACCENT = HexColor("A86C44")
PALE = HexColor("F7F2E9")

portfolio = Document()
for number, item in enumerate(items, 1):
    page = Page()
    portfolio.append_page(page)
    layout = SingleColumnLayout(page, margin_top=40, margin_bottom=40,
                                margin_left=48, margin_right=48)
    layout.append_layout_element(Paragraph("SOLSTICE  /  VISUAL STUDIES",
        font_size=10, font="Helvetica-Bold", font_color=ACCENT, margin_bottom=6))
    layout.append_layout_element(Paragraph("Light & landscape", font_size=34,
        font="Times-Roman", font_color=INK, margin_top=6, margin_bottom=6))
    layout.append_layout_element(Paragraph("Portfolio demonstration  |  Unsplash sample photographs",
        font_size=10, font_color=MUTED, margin_bottom=16))

    layout.append_layout_element(photo(item, 499, 345))
    layout.append_layout_element(Paragraph(f"STUDY {number:02d}", font_size=10,
        font="Helvetica-Bold", font_color=ACCENT, margin_top=16, margin_bottom=4))
    layout.append_layout_element(Paragraph(item["title"], font_size=26,
        font="Times-Roman", font_color=INK, margin_top=4, margin_bottom=5))
    layout.append_layout_element(Paragraph(item["caption"], font_size=13,
        font_color=INK, margin_bottom=6))
    layout.append_layout_element(Paragraph(
        f"Photograph by {item['photographer']} / Unsplash", font_size=10,
        font_color=MUTED, margin_bottom=14))
