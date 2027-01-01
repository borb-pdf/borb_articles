document = Document()
for start in range(0, len(attendees), 4):
    page = Page(width_in_points=W, height_in_points=H)
    document.append_page(page)
    box(page, 0, 0, W, H, PAPER)
    box(page, 0, 0, W, 106, INK)
    label(page, "Community Day", 34, 22, 527, 29, "FFFFFF", True)
    label(page, "DEMO EVENT  |  PRINT AND CUT THE TICKETS", 34, 66, 527, 11, "DAD4FF", True)
    for i, attendee in enumerate(attendees[start:start + 4]):
        ticket(page, attendee, 125 + 166 * i)
    label(page, "Scan the ID at check-in and look it up in the attendee register.", 34, 805, 527, 10, MUTED)
