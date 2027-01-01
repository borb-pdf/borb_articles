layout.append_layout_element(Paragraph(
    f"Amount due: EUR {total:.2f}", font="Helvetica-Bold", font_size=24,
    font_color=navy, horizontal_alignment=LayoutElement.HorizontalAlignment.RIGHT,
    margin_bottom=30,
))
layout.append_layout_element(Paragraph(
    "Thank you for working with Northstar Consulting!", font_color=teal,
))
layout.append_layout_element(Paragraph(
    "Fictional example. No tax calculation is included.", font_size=10,
    margin_top=12, font_color=HexColor("667784"),
))
output = Path(__file__).resolve().parent / "output.pdf"
PDF.write(what=document, where_to=output)
print(f"Saved {invoice_number}: EUR {total:.2f}")
