document = Document()


def event_sheet(title, subtitle):
    page = Page()
    document.append_page(page)
    layout = SingleColumnLayout(page, margin_top=32, margin_bottom=30,
                               margin_left=34, margin_right=34)
    layout.append_layout_element(Paragraph(
        title, font="Helvetica-Bold", font_size=30, font_color=INK,
        margin_bottom=5,
    ))
    layout.append_layout_element(Paragraph(
        subtitle, font="Helvetica-Bold", font_size=10, font_color=ACCENT,
        margin_top=5, margin_bottom=10,
    ))
    return layout


for start in range(0, len(attendees), 4):
    layout = event_sheet("Community Day", "DEMO EVENT  |  PRINT AND CUT THE TICKETS")
    for attendee in attendees[start:start + 4]:
        layout.append_layout_element(ticket(attendee))
    layout.append_layout_element(Paragraph(
        "Scan the ID at check-in and look it up in the attendee register.",
        font_size=10, font_color=MUTED, margin_top=8,
    ))
