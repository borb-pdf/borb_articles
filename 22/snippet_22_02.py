INK = HexColor("182B3A")
TEAL = HexColor("006F73")
PAPER = HexColor("E8F4F2")
SLATE = HexColor("657580")
WHITE = HexColor("FFFFFF")


def heading(value):
    return Paragraph(value, font="Helvetica-Bold", font_size=18,
                     font_color=TEAL, margin_top=16, margin_bottom=8)


def code(value):
    return CodeSnippet(value, font_size=12, padding_left=12, padding_right=12,
                       padding_top=10, padding_bottom=10, margin_bottom=10)


def rule(color, margin_top=0):
    line = FixedColumnWidthTable(1, 1, background_color=color, margin_top=margin_top)
    return line.append_layout_element(Space((1, 1))).no_borders()


def lesson_page(doc, number, title, subtitle):
    page = Page()
    doc.append_page(page)
    layout = SingleColumnLayout(page, margin_top=40, margin_bottom=40,
                                margin_left=48, margin_right=48)
    layout.append_layout_element(Paragraph(f"PYTHON LABS  /  WORKBOOK {number} / 03",
        font_size=10, font="Helvetica-Bold", font_color=TEAL, margin_bottom=6))
    layout.append_layout_element(Paragraph(title, font_size=27, font_color=INK,
        font="Helvetica-Bold", margin_top=6, margin_bottom=8))
    layout.append_layout_element(Paragraph(subtitle, font_size=11,
        font_color=SLATE, margin_bottom=14))
    layout.append_layout_element(rule(TEAL))
    return layout
