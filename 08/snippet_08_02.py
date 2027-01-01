layout = page_layout(cover)
hero = FixedColumnWidthTable(number_of_rows=3, number_of_columns=1,
                             background_color=INK)
hero.append_layout_element(cell(text("N O R T H L I N E    S T U D I O", 14, MINT, True), padding=16))
hero.append_layout_element(cell(text("Welcome to your first week.", 38, WHITE, True), padding=16))
hero.append_layout_element(cell(text(
    "A simple plan for finding your feet, getting access and meeting the people who will help you succeed.",
    13, WHITE), padding=16))
layout.append_layout_element(hero.no_borders())
layout.append_layout_element(text("YOUR FIRST-WEEK ROADMAP", 11, TEAL, True))

roadmap = FixedColumnWidthTable(number_of_rows=6, number_of_columns=2,
                                column_widths=[17, 83])
for number, title, detail in [
    ("01", "Get settled", "Meet your buddy, check your schedule and get your equipment."),
    ("02", "Get connected", "Request the accounts you need and confirm the security steps."),
    ("03", "Make a first contribution", "Choose a small task with your buddy and review what you learned."),
]:
    roadmap.append_layout_element(Table.TableCell(
        text(number, 31, TEAL, True), background_color=LIGHT, row_span=2,
        padding_left=10, padding_right=10, padding_top=10, padding_bottom=10))
    roadmap.append_layout_element(cell(text(title, 18, INK, True), LIGHT, 10))
    roadmap.append_layout_element(cell(text(detail, 12), LIGHT, 10))
layout.append_layout_element(roadmap.no_borders())
layout.append_layout_element(text("How to use this handbook", 18, INK, True))
layout.append_layout_element(text(
    "Use the contents on page 2 to jump to a chapter. Fill in the check-in on the last page and save a personal copy.", 12))
footer(layout, 1)
