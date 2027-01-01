layout = chapter(checkin, "First-week check-in", "Complete with your buddy before the Friday review")
layout.append_layout_element(text("Your name", 13, INK, True, margin_bottom=4))
layout.append_layout_element(TextBox(field_name="employee_name", font_size=12,
                                     padding_top=5, padding_bottom=5,
                                     border_color=TEAL, background_color=WHITE))
layout.append_layout_element(text("Milestones", 19, INK, True))
milestones = [
    ("buddy", "Met my buddy and agreed on a check-in schedule"),
    ("equipment", "Received the equipment needed for my role"),
    ("access", "Requested and confirmed account access"),
    ("planning", "Attended a team planning session"),
    ("first_task", "Completed or agreed on a first contribution"),
]
checklist = FixedColumnWidthTable(number_of_rows=len(milestones) + 1,
                                  number_of_columns=2, column_widths=[72, 28])
checklist.append_layout_element(cell(text("MILESTONE", 10, WHITE, True), TEAL))
checklist.append_layout_element(cell(text("CHOOSE STATUS", 10, WHITE, True), TEAL))
for name, label in milestones:
    checklist.append_layout_element(cell(text(label, 12), LIGHT))
    checklist.append_layout_element(cell(DropDownList(
        options=["Open", "Done", "Need help"], field_name=name,
        value="Open", default_value="Open", font_size=11,
        border_color=TEAL, background_color=WHITE,
        padding_top=5, padding_bottom=5), LIGHT))
layout.append_layout_element(checklist.no_borders())
layout.append_layout_element(text("Next week's priority", 15, INK, True, margin_bottom=4))
layout.append_layout_element(TextBox(field_name="next_priority", font_size=12,
                                     padding_top=5, padding_bottom=5,
                                     border_color=TEAL, background_color=WHITE))
layout.append_layout_element(text(
    "Save your completed copy for your check-in, or print this page and fill it in by hand. Keep feedback and personal details in your organization's approved channels.",
    12, GREY))
footer(layout, 5)

# The contents page gathers the chapter headings and links automatically.
contents.refresh(document)
PDF.write(what=document, where_to=HERE / "output.pdf")
assert document.get_number_of_pages() == 5
