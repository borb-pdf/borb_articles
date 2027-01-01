chapter(checkin, "First-week check-in", "Complete with your buddy before the Friday review", 5)
text(checkin, "Your name", 40, 145, 515, 13, INK, True)
TextBox(field_name="employee_name", font_size=12, padding_top=5, padding_bottom=5,
        border_color=HexColor(TEAL), background_color=HexColor(WHITE)).paint(
    box(169, 40, 515, 26), checkin)

text(checkin, "Milestones", 40, 225, 365, 19, INK, True)
text(checkin, "CHOOSE STATUS", 427, 237, 130, 9, TEAL, True)
milestones = [
    ("buddy", "Met my buddy and agreed on a check-in schedule"),
    ("equipment", "Received the equipment needed for my role"),
    ("access", "Requested and confirmed account access"),
    ("planning", "Attended a team planning session"),
    ("first_task", "Completed or agreed on a first contribution"),
]
for i, (name, label) in enumerate(milestones):
    y = 263 + i * 54
    rect(checkin, 40, y, 515, 47, LIGHT)
    text(checkin, label, 54, y + 13, 365, 11)
    DropDownList(options=["Open", "Done", "Need help"], field_name=name,
                 value="Open", default_value="Open", font_size=11,
                 border_color=HexColor(TEAL), background_color=HexColor(WHITE),
                 padding_top=5, padding_bottom=5).paint(
        box(y + 8, 427, 113, 30), checkin)

text(checkin, "Next week's priority", 40, 554, 515, 15, INK, True)
TextBox(field_name="next_priority", font_size=12, padding_top=5, padding_bottom=5,
        border_color=HexColor(TEAL), background_color=HexColor(WHITE)).paint(
    box(580, 40, 515, 26), checkin)
paragraph(checkin, "Save your completed copy for your check-in, or print this page and fill it in by hand. Keep feedback and personal details in your organization's approved channels.",
          40, 633, 515, 75, 12, GREY)

contents.refresh(document)
rect(contents, 0, 0, WIDTH, 52, INK)
text(contents, "NORTHLINE STUDIO   /   CONTENTS", 40, 20, 515, 10, "B6E5DD", True)
rect(contents, 58, 254, 478, 130, LIGHT)
text(contents, "Use your handbook", 75, 270, 440, 18, INK, True)
paragraph(contents, "Select a chapter above to go directly to that page. Keep a personal copy for the first week, and use the check-in on the last page to record your progress.",
          75, 308, 438, 70, 12)
footer(contents, 2)
PDF.write(what=document, where_to=HERE / "output.pdf")
assert document.get_number_of_pages() == 5
