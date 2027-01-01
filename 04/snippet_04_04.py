for start in range(0, len(attendees), 8):
    page = Page(width_in_points=W, height_in_points=H)
    document.append_page(page)
    box(page, 0, 0, W, H, PAPER)
    box(page, 0, 0, W, 106, INK)
    label(page, "Name badges", 34, 22, 527, 28, "FFFFFF", True)
    label(page, "DEMO EVENT  |  PRINT, CUT AND INSERT INTO BADGE HOLDERS", 34, 66, 527, 10, "DAD4FF", True)
    for i, attendee in enumerate(attendees[start:start + 8]):
        badge(page, attendee, 34 + (i % 2) * 277, 125 + (i // 2) * 153)
