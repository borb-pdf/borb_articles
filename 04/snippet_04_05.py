for start in range(0, len(attendees), 21):
    page = Page(width_in_points=W, height_in_points=H)
    document.append_page(page)
    box(page, 0, 0, W, H, PAPER)
    box(page, 0, 0, W, 106, INK)
    label(page, "Check-in register", 34, 22, 527, 28, "FFFFFF", True)
    label(page, "16 JANUARY 2027  |  ORGANIZER COPY", 34, 66, 527, 11, "DAD4FF", True)
    box(page, 34, 125, 527, 30, ACCENT)
    for x, heading in [(44, "ATTENDEE"), (246, "ORGANIZATION"), (416, "ID"), (501, "IN")]:
        label(page, heading, x, 135, 95 if x > 400 else 190, 9, "FFFFFF", True)
    for i, attendee in enumerate(sorted(attendees, key=lambda a: a["name"])[start:start + 21]):
        top = 158 + i * 29
        box(page, 34, top, 527, 28, "FFFFFF" if i % 2 == 0 else LIGHT)
        label(page, attendee["name"], 44, top + 8, 193, 10, INK)
        label(page, attendee["organization"], 246, top + 8, 162, 10, MUTED)
        label(page, attendee["registration_id"], 416, top + 8, 80, 10, INK)
        Shape([(0, 0), (13, 0), (13, 13), (0, 13), (0, 0)],
              stroke_color=HexColor(ACCENT), fill_color=None).paint(
                  (501, H - top - 21, 13, 13), page)
    label(page, "Check each attendee in once. This is not a real ticketing or access-control system.",
          34, 805, 527, 10, MUTED)
output = HERE / "output.pdf"
PDF.write(what=document, where_to=output)
expected_pages = (len(attendees) + 3) // 4 + (len(attendees) + 7) // 8 + (len(attendees) + 20) // 21
assert document.get_number_of_pages() == expected_pages
print(f"Created {len(attendees)} tickets, {len(attendees)} badges and a register.")
