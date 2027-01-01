def add_application(document, answers=None):
    answers = answers or {}
    page = Page()
    document.append_page(page)
    layout = SingleColumnLayout(page, margin_top=40, margin_bottom=40)
    layout.append_layout_element(title_banner(
        "Workshop application", "INTERNAL TRAINING / FICTIONAL EXAMPLE",
    ))
    layout.append_layout_element(Paragraph(
        "Please enter your name and team, select one workshop and tell us whether "
        "you are available for the full session.",
        font_size=14, font_color=INK, margin_bottom=16,
    ))

    # Each field takes the width of the layout, with no positioning calculations.
    fields = [
        ("PARTICIPANT NAME", TextBox(
            field_name="name", value=answers.get("name", ""), font_size=15, border_color=VIOLET,
            padding_top=12, padding_bottom=12,
        )),
        ("TEAM", TextBox(
            field_name="team", value=answers.get("team", ""), font_size=15, border_color=VIOLET,
            padding_top=12, padding_bottom=12,
        )),
        ("PREFERRED WORKSHOP", DropDownList(
            field_name="workshop", options=choices, font_size=15,
            default_value=choices[0], value=answers.get("workshop", choices[0]),
            border_color=VIOLET, padding_top=12, padding_bottom=12,
        )),
        ("AVAILABLE FOR THE FULL WORKSHOP?", DropDownList(
            field_name="available", options=["Select", "Yes", "No"],
            default_value=answers.get("available", "Select"), font_size=15, border_color=VIOLET,
            value=answers.get("available", "Select"),
            padding_top=12, padding_bottom=12,
        )),
    ]
    for label, field in fields:
        layout.append_layout_element(Paragraph(
            label, font_size=13, font="Helvetica-Bold", font_color=VIOLET,
            margin_top=20, margin_bottom=6,
        ))
        layout.append_layout_element(field)

    layout.append_layout_element(Paragraph(
        "Save your completed form and send it back to the training organizer. "
        "Your selection is a request, not a confirmed booking.",
        font_size=12, font_color=MUTED, margin_top=24,
    ))
    layout.append_layout_element(Paragraph(
        "FICTIONAL DATA / Generated with borb", font_size=10, font_color=MUTED,
        border_width_top=1, border_color=VIOLET, padding_top=8,
    ))
    return page
