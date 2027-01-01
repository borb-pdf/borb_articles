INK = HexColor("1A314B")
MUTED = HexColor("687B91")
ACCENT = HexColor("9C7538")
LIGHT = HexColor("EAF1F7")

document = Document()
cover = TableOfContents(
    table_of_contents_title="Northstar | Evidence pack",
    table_of_contents_font_color=INK,
    table_of_contents_font_size=25,
)
checks = Page()
register = Page()
for page in (cover, checks, register):
    document.append_page(page)


def review_section(page, title):
    layout = SingleColumnLayout(page, margin_top=44, margin_bottom=40)
    layout.append_layout_element(Paragraph(
        "NORTHSTAR OPERATIONS   /   INTERNAL REVIEW",
        font="Helvetica-Bold", font_size=10, font_color=ACCENT,
        margin_bottom=8,
    ))
    layout.append_layout_element(Heading(
        title, font_size=27, font_color=INK, outline_level=0, margin_top=8,
    ))
    return layout
