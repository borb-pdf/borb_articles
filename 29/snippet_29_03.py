    layout.append_layout_element(Paragraph(
        "CEDAR GROVE  |  COMMUNITY WORKSHOP", font="Helvetica-Bold",
        font_size=11, font_color=HexColor("326B58"), margin_bottom=12,
    ))
    layout.append_layout_element(Paragraph(
        "Welcome to the team", font="Helvetica-Bold",
        font_size=30, font_color=HexColor("163D34"), margin_bottom=20,
    ))
    layout.append_layout_element(Paragraph(
        f"Dear {volunteer['name']},", font_size=14, margin_bottom=10,
    ))
    layout.append_layout_element(Paragraph(
        "Thank you for joining our community workshop. We are delighted "
        "to have you on board and look forward to working together.",
        font_size=13, margin_bottom=20,
    ))
