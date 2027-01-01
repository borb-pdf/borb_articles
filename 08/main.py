from pathlib import Path
from borb.pdf import (
    Chunk, Document, DropDownList, Heading, HexColor, Mermaid, Page, Paragraph,
    PDF, Shape, TableOfContents, TextBox,
)

HERE = Path(__file__).resolve().parent
WIDTH, HEIGHT = 595, 842
INK = "203B4C"
TEAL = "087D78"
LIGHT = "E9F4F2"
GREY = "687A83"
WHITE = "FFFFFF"

document = Document()
cover = Page(width_in_points=WIDTH, height_in_points=HEIGHT)
contents = TableOfContents(
    width_in_points=WIDTH, height_in_points=HEIGHT,
    table_of_contents_title="Your first-week handbook",
    table_of_contents_font_color=HexColor(TEAL),
    table_of_contents_font_size=25,
)
plan = Page(width_in_points=WIDTH, height_in_points=HEIGHT)
access = Page(width_in_points=WIDTH, height_in_points=HEIGHT)
checkin = Page(width_in_points=WIDTH, height_in_points=HEIGHT)
for page in (cover, contents, plan, access, checkin):
    document.append_page(page)

def box(top, x, w, h):
    return (x, HEIGHT - top - h, w, h)

def rect(page, x, top, w, h, color):
    Shape(
        coordinates=[(0, 0), (w, 0), (w, h), (0, h), (0, 0)],
        fill_color=HexColor(color), stroke_color=HexColor(color),
    ).paint(box(top, x, w, h), page)

def text(page, value, x, top, w, size=12, color=INK, bold=False):
    Chunk(
        str(value), font="Helvetica-Bold" if bold else "Helvetica",
        font_size=size, font_color=HexColor(color),
    ).paint(box(top, x, w, size + 8), page)

def paragraph(page, value, x, top, w, h, size=11, color=INK):
    Paragraph(value, font_size=size, font_color=HexColor(color),
              multiplied_leading=1.35).paint(box(top, x, w, h), page)

def footer(page, number):
    rect(page, 40, 794, 515, 1, TEAL)
    text(page, "NORTHLINE STUDIO   /   TEAM HANDBOOK   /   FICTIONAL EXAMPLE",
         40, 806, 495, 8, GREY)
    text(page, str(number), 541, 804, 40, 10, INK, True)

def chapter(page, title, subtitle, number):
    rect(page, 0, 0, WIDTH, 117, LIGHT)
    text(page, "NORTHLINE STUDIO   /   START HERE", 40, 20, 515, 10, TEAL, True)
    Heading(title, font_size=26, font_color=HexColor(INK), outline_level=0).paint(
        box(43, 40, 515, 40), page)
    text(page, subtitle, 40, 87, 515, 11, INK)
    rect(page, 0, 115, WIDTH, 2, TEAL)
    footer(page, number)

rect(cover, 0, 0, WIDTH, 290, INK)
text(cover, "N O R T H L I N E    S T U D I O", 40, 36, 515, 14, "B6E5DD", True)
text(cover, "Welcome to", 40, 93, 515, 43, WHITE, True)
text(cover, "your first week.", 40, 149, 515, 43, WHITE, True)
paragraph(cover, "A simple plan for finding your feet, getting access and meeting the people who will help you succeed.",
          40, 218, 490, 60, 13, WHITE)
text(cover, "YOUR FIRST-WEEK ROADMAP", 40, 318, 515, 11, TEAL, True)
for i, (number, title, detail) in enumerate([
    ("01", "Get settled", "Meet your buddy, check your schedule and get your equipment."),
    ("02", "Get connected", "Request the accounts you need and confirm the security steps."),
    ("03", "Make a first contribution", "Choose a small task with your buddy and review what you learned."),
]):
    y = 354 + 115 * i
    rect(cover, 40, y, 515, 100, LIGHT)
    text(cover, number, 55, y + 14, 80, 33, TEAL, True)
    text(cover, title, 124, y + 16, 410, 18, INK, True)
    paragraph(cover, detail, 124, y + 47, 410, 46, 11)

text(cover, "How to use this handbook", 40, 709, 515, 18, INK, True)
paragraph(cover, "Use the contents on page 2 to jump to a chapter. Fill in the check-in on the last page and save a personal copy.",
          40, 740, 515, 43, 11)
footer(cover, 1)

chapter(plan, "Get settled", "A suggested schedule for the first five days", 3)
schedule = [
    ("MON", "Meet your buddy", "Pick up equipment, meet the team and agree on your first week's priorities."),
    ("TUE", "Learn the toolkit", "Walk through the project boards and complete your account setup."),
    ("WED", "Shadow a teammate", "Observe a planning session and ask how work moves through the team."),
    ("THU", "Try a small task", "Choose a low-risk first contribution and get feedback from your buddy."),
    ("FRI", "Reflect together", "Review the checklist, discuss open questions and choose next week's goal."),
]
for i, (day, title, detail) in enumerate(schedule):
    y = 142 + i * 110
    rect(plan, 40, y, 515, 96, LIGHT)
    text(plan, day, 57, y + 18, 80, 15, TEAL, True)
    text(plan, title, 139, y + 15, 399, 19, INK, True)
    paragraph(plan, detail, 139, y + 47, 395, 45, 11)

rect(plan, 40, 713, 515, 61, INK)
text(plan, "BUDDY TIP", 54, 724, 130, 10, "B6E5DD", True)
paragraph(plan, "Agree on one short check-in each day; no question is too small.",
          54, 744, 470, 30, 11, WHITE)

chapter(access, "Get connected", "A simple route from a request to usable access", 4)
paragraph(access, "Start with your buddy. Request only the accounts needed for your role. Confirm that your access works before beginning a task.",
          40, 142, 515, 67, 13)

diagram = """flowchart TD
    A[Agree tools and request access] --> B{Approved?}
    B -->|Yes| C[Activate and verify]
    B -->|No| D[Ask buddy]
    D --> A
"""
rect(access, 40, 215, 515, 330, LIGHT)
Mermaid(diagram, size=(235, 300)).paint(box(230, 180, 235, 300), access)

for i, (title, detail) in enumerate([
    ("Request", "Ask your buddy which tools your role actually needs."),
    ("Activate", "Use the invitation from the approved account owner."),
    ("Verify", "Check that you can open the shared project and report any issue."),
]):
    y = 564 + i * 66
    text(access, title, 40, y, 110, 13, TEAL, True)
    paragraph(access, detail, 155, y, 400, 52, 11)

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
