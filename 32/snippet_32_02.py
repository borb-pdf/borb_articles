INK = HexColor("19374A")
TEAL = HexColor("167D78")
MUTED = HexColor("647784")
PALE = HexColor("EAF4F2")
WHITE = HexColor("FFFFFF")

document = Document()
page = Page()
document.append_page(page)
layout = SingleColumnLayout(
    page, margin_bottom=40, margin_left=42, margin_right=42, margin_top=40,
)
layout.append_layout_element(Paragraph(
    "HARBOR & PINE   /   GOODS RECEIVING",
    font="Helvetica-Bold", font_size=11, font_color=TEAL, margin_bottom=7,
))
layout.append_layout_element(Paragraph(
    "Delivery acceptance", font="Helvetica-Bold", font_size=33,
    font_color=INK, margin_bottom=1,
))
layout.append_layout_element(Paragraph(
    f"{reference}   |   {delivery_date}", font_size=12,
    font_color=MUTED, margin_bottom=24,
))

details = FixedColumnWidthTable(
    number_of_rows=2, number_of_columns=2, background_color=PALE,
    margin_bottom=20,
)
for label in ("SUPPLIER", "RECEIVED BY"):
    details.append_layout_element(Paragraph(
        label, font="Helvetica-Bold", font_size=10, font_color=TEAL,
    ))
for value in (supplier, recipient):
    details.append_layout_element(Paragraph(
        value, font="Helvetica-Bold", font_size=18, font_color=INK,
    ))
details.no_borders().set_padding_on_all_cells(
    padding_bottom=8, padding_left=12, padding_right=12, padding_top=8,
)
layout.append_layout_element(details)
