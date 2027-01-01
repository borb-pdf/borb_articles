"""Recreate the three fictional PDF files supplied with the tutorial."""
from pathlib import Path
from borb.pdf import Document, HexColor, Page, Paragraph, PDF, SingleColumnLayout

HERE = Path(__file__).resolve().parent
INPUTS = HERE / "inputs"
INPUTS.mkdir(exist_ok=True)


def make_input(filename, pages):
    document = Document()
    for title, subtitle, items in pages:
        page = Page()
        document.append_page(page)
        layout = SingleColumnLayout(page, margin_top=65, margin_bottom=50)
        navy = HexColor("17344B")
        layout.append_layout_element(Paragraph(
            "NORTHSTAR STUDIO   /   WEBSITE PROJECT", font="Helvetica-Bold",
            font_size=11, font_color=HexColor("187A7B"), margin_bottom=16,
        ))
        layout.append_layout_element(Paragraph(
            title, font="Helvetica-Bold", font_size=30, font_color=navy,
            margin_bottom=8,
        ))
        layout.append_layout_element(Paragraph(subtitle, font_size=14,
                                               margin_bottom=22))
        for heading, body in items:
            layout.append_layout_element(Paragraph(
                heading, font="Helvetica-Bold", font_size=15, font_color=navy,
                margin_bottom=4,
            ))
            layout.append_layout_element(Paragraph(body, margin_bottom=18))
    PDF.write(what=document, where_to=INPUTS / filename)


make_input("agenda.pdf", [
    ("Meeting agenda", "Tuesday, 12 January 2027  |  10:00-10:30", [
        ("10:00  Welcome", "Confirm the purpose of the meeting and the desired outcome."),
        ("10:05  Progress review", "Review this week's milestones and outstanding work."),
        ("10:20  Decisions", "Agree on the review date and choose a launch owner."),
        ("10:28  Next steps", "Confirm who owns each action before closing the meeting."),
    ]),
])
make_input("progress.pdf", [
    ("Project progress", "Part 1 of 2  |  Work completed", [
        ("Content", "Page drafts are ready for review."),
        ("Design", "The desktop and mobile layouts are approved."),
        ("Development", "The homepage and contact form are implemented."),
    ]),
    ("Remaining work", "Part 2 of 2  |  Risks and actions", [
        ("Accessibility", "Complete the keyboard navigation checks."),
        ("Content review", "Collect final feedback from the project team."),
        ("Launch preparation", "Assign an owner and agree on a release checklist."),
    ]),
])
make_input("decisions.pdf", [
    ("Decisions to make", "Agree on the following during the meeting", [
        ("1. Review date", "Choose a time for the final review next week."),
        ("2. Launch owner", "Select one person to coordinate launch-day tasks."),
        ("3. Feedback deadline", "Set the deadline for outstanding comments."),
    ]),
])
