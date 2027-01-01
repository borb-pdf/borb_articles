ordered = sorted(attendees, key=lambda a: a["name"])
for start in range(0, len(ordered), 21):
    layout = event_sheet("Check-in register", "16 JANUARY 2027  |  ORGANIZER COPY")
    batch = ordered[start:start + 21]
    register = FixedColumnWidthTable(
        number_of_rows=len(batch) + 1, number_of_columns=4,
        column_widths=[4, 4, 2, 1],
    )
    for title in ("ATTENDEE", "ORGANIZATION", "ID", "IN"):
        register.append_layout_element(Table.TableCell(
            Paragraph(title, font_size=9, font="Helvetica-Bold", font_color=WHITE),
            background_color=ACCENT,
        ))
    for index, attendee in enumerate(batch):
        values = (attendee["name"], attendee["organization"],
                  attendee["registration_id"], "[  ]")
        for value in values:
            register.append_layout_element(Table.TableCell(
                Paragraph(value, font_size=10, font_color=INK),
                background_color=LIGHT if index % 2 == 0 else HexColor("F8F7FD"),
            ))
    register.no_borders().set_padding_on_all_cells(6, 8, 8, 6)
    layout.append_layout_element(register)
    layout.append_layout_element(Paragraph(
        "Check each attendee in once. This is not a real ticketing or access-control system.",
        font_size=10, font_color=MUTED,
    ))

output = HERE / "output.pdf"
PDF.write(what=document, where_to=output)
expected_pages = (len(attendees) + 3) // 4 + (len(attendees) + 7) // 8 + (len(attendees) + 20) // 21
assert document.get_number_of_pages() == expected_pages
print(f"Created {len(attendees)} tickets, {len(attendees)} badges and a register.")
