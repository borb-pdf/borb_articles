layout = chapter(plan, "Get settled", "A suggested schedule for the first five days")
schedule = [
    ("MON", "Meet your buddy", "Pick up equipment, meet the team and agree on your first week's priorities."),
    ("TUE", "Learn the toolkit", "Walk through the project boards and complete your account setup."),
    ("WED", "Shadow a teammate", "Observe a planning session and ask how work moves through the team."),
    ("THU", "Try a small task", "Choose a low-risk first contribution and get feedback from your buddy."),
    ("FRI", "Reflect together", "Review the checklist, discuss open questions and choose next week's goal."),
]
week = FixedColumnWidthTable(number_of_rows=len(schedule) * 2, number_of_columns=2,
                             column_widths=[18, 82])
for i, (day, title, detail) in enumerate(schedule):
    shade = LIGHT if i % 2 == 0 else WHITE
    week.append_layout_element(Table.TableCell(
        text(day, 15, TEAL, True), background_color=shade, row_span=2,
        padding_left=10, padding_right=10, padding_top=10, padding_bottom=10))
    week.append_layout_element(cell(text(title, 18, INK, True), shade, 8))
    week.append_layout_element(cell(text(detail, 11), shade, 8))
layout.append_layout_element(week.no_borders())
layout.append_layout_element(text("BUDDY TIP / Agree on one short check-in each day; no question is too small.",
                                  11, WHITE, True, background_color=INK,
                                  padding_top=12, padding_bottom=12, padding_left=12, padding_right=12))
footer(layout, 3)
