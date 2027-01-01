document = Document()
page = Page()
document.append_page(page)
layout = SingleColumnLayout(page)
navy = HexColor("17394D")
teal = HexColor("177D7C")

layout.append_layout_element(Paragraph(
    "NORTHSTAR CONSULTING", font="Helvetica-Bold", font_size=12,
    font_color=teal, margin_bottom=10,
))
layout.append_layout_element(Paragraph(
    "Invoice", font="Helvetica-Bold", font_size=36, font_color=navy,
))
layout.append_layout_element(Paragraph(
    f"{invoice_number}   |   01 January 2027", font_size=11, margin_bottom=24,
))
layout.append_layout_element(Paragraph(
    f"Bill to: {client}", font_size=16, font_color=navy, margin_bottom=18,
))
