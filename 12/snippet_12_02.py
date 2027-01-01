def add_application(document, answers):
    page = Page(width_in_points=WIDTH, height_in_points=HEIGHT)
    document.append_page(page)
    block(page, 0, 0, WIDTH, 144, INK)
    text(page, "NORTHSTAR / LEARNING WEEK", 40, 24, 13, WHITE, True)
    text(page, "Workshop application", 40, 51, 34, WHITE, True)
    text(page, "INTERNAL TRAINING / FICTIONAL EXAMPLE", 40, 110, 11, WHITE)
    Paragraph("Please enter your name and team, select one workshop and tell us whether you are available for the full session.",
              font_size=14, font_color=INK).paint((40, HEIGHT - 232, 515, 60), page)

    for label, field, top in [
        ("PARTICIPANT NAME", "name", 256), ("TEAM", "team", 346)
    ]:
        text(page, label, 40, top, 13, VIOLET, True)
        TextBox(field_name=field, font_size=15, border_color=VIOLET,
                padding_top=10, padding_bottom=10,
                value=str(answers.get(field, ""))).paint(
            (40, HEIGHT - top - 69, 515, 48), page
        )
    text(page, "PREFERRED WORKSHOP", 40, 436, 13, VIOLET, True)
    DropDownList(field_name="workshop", options=choices, font_size=15,
                 default_value=choices[0], value=str(answers.get("workshop", choices[0])),
                 border_color=VIOLET, padding_top=10, padding_bottom=10).paint(
        (40, HEIGHT - 505, 515, 48), page
    )
    block(page, 40, 551, 515, 75, PALE)
    text(page, "AVAILABLE FOR THE FULL WORKSHOP?", 54, 558, 12, VIOLET, True)
    availability = "Yes" if answers.get("available") else "No" if answers else "Select"
    DropDownList(field_name="available", options=["Select", "Yes", "No"],
                 default_value="Select", value=availability, font_size=13,
                 border_color=VIOLET, padding_top=5, padding_bottom=5).paint(
        (54, HEIGHT - 614, 487, 32), page
    )
    Paragraph("Save your completed form and send it back to the training organizer. Your selection is a request, not a confirmed booking.",
              font_size=12, font_color=MUTED).paint((40, HEIGHT - 718, 515, 65), page)
    text(page, "FICTIONAL DATA / Generated with borb", 40, 790, 10, MUTED)
    return page
