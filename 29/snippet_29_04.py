    layout.append_layout_element(Paragraph(
        "YOUR FIRST DAY", font="Helvetica-Bold", font_size=11,
        font_color=HexColor("326B58"), margin_bottom=4,
    ))
    layout.append_layout_element(Paragraph(
        f"You will join us as a {volunteer['role']} on "
        f"{volunteer['start_date']}. Your mentor will be {volunteer['mentor']}.",
        font_size=13,
        background_color=HexColor("E5F0E9"), padding_top=16,
        padding_bottom=16, padding_left=16, padding_right=16,
    ))
    layout.append_layout_element(Paragraph(
        "Please arrive at 10:00 and check in with your mentor at reception. "
        "We will introduce you to the space and explain your first tasks.",
        font_size=13, margin_top=16, margin_bottom=20,
    ))
    layout.append_layout_element(Paragraph("Best wishes,", font_size=13, margin_bottom=4))
    layout.append_layout_element(Paragraph(
        "The Cedar Grove team", font="Helvetica-Bold", font_size=13,
    ))
