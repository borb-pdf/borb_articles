from pathlib import Path
from borb.pdf import (
    Document, DropDownList, FixedColumnWidthTable, Heading, HexColor,
    LayoutElement, Mermaid, Page, Paragraph, PDF, SingleColumnLayout, Table,
    TableOfContents, TextBox,
)

HERE = Path(__file__).resolve().parent
INK = HexColor("203B4C")
TEAL = HexColor("087D78")
LIGHT = HexColor("E9F4F2")
GREY = HexColor("687A83")
WHITE = HexColor("FFFFFF")
MINT = HexColor("B6E5DD")

document = Document()
cover = Page()
contents = TableOfContents(table_of_contents_title="Your first-week handbook",
                          table_of_contents_font_color=TEAL,
                          table_of_contents_font_size=25)
plan = Page()
access = Page()
checkin = Page()
for page in (cover, contents, plan, access, checkin):
    document.append_page(page)


def text(value, size=12, color=INK, bold=False, **style):
    return Paragraph(str(value), font_size=size, font_color=color,
                     font="Helvetica-Bold" if bold else "Helvetica", **style)


def cell(element, shade=None, padding=10):
    return Table.TableCell(element, background_color=shade,
                           padding_left=padding, padding_right=padding,
                           padding_top=padding, padding_bottom=padding)


def page_layout(page):
    return SingleColumnLayout(page, margin_top=40, margin_bottom=40,
                              margin_left=40, margin_right=40)


def chapter(page, title, subtitle):
    layout = page_layout(page)
    layout.append_layout_element(text("NORTHLINE STUDIO / START HERE", 10, TEAL, True))
    layout.append_layout_element(Heading(title, font_size=26, font_color=INK, outline_level=0))
    layout.append_layout_element(text(subtitle, 13, TEAL,
                                      border_color=TEAL, border_width_bottom=1, padding_bottom=12))
    return layout


def footer(layout, number):
    layout.append_layout_element(text(
        f"NORTHLINE STUDIO / TEAM HANDBOOK / FICTIONAL EXAMPLE / PAGE {number}", 9, GREY))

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

layout = chapter(access, "Get connected", "A simple route from a request to usable access")
layout.append_layout_element(text(
    "Start with your buddy. Request only the accounts needed for your role. Confirm that your access works before beginning a task.", 13))

diagram = """flowchart TD
    A[Agree tools and request access] --> B{Approved?}
    B -->|Yes| C[Activate and verify]
    B -->|No| D[Ask buddy]
    D --> A
"""
layout.append_layout_element(Mermaid(diagram, size=(235, 300),
                                     horizontal_alignment=LayoutElement.HorizontalAlignment.MIDDLE))
steps = FixedColumnWidthTable(number_of_rows=3, number_of_columns=2,
                              column_widths=[23, 77])
for title, detail in [
    ("Request", "Ask your buddy which tools your role actually needs."),
    ("Activate", "Use the invitation from the approved account owner."),
    ("Verify", "Check that you can open the shared project and report any issue."),
]:
    steps.append_layout_element(cell(text(title, 13, TEAL, True), LIGHT))
    steps.append_layout_element(cell(text(detail, 11), LIGHT))
layout.append_layout_element(steps.no_borders())
footer(layout, 4)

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
