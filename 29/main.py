import csv
from pathlib import Path
from borb.pdf import Document, Page, PDF, Paragraph, HexColor, SingleColumnLayout

folder = Path(__file__).resolve().parent
with (folder / "volunteers.csv").open(encoding="utf-8", newline="") as source:
    volunteers = list(csv.DictReader(source))

document = Document()
for volunteer in volunteers:
    page = Page()
    document.append_page(page)
    layout = SingleColumnLayout(page, margin_top=64, margin_bottom=56,
                                margin_left=60, margin_right=60)

    layout.append_layout_element(Paragraph(
        "CEDAR GROVE  |  COMMUNITY WORKSHOP", font="Helvetica-Bold",
        font_size=11, font_color=HexColor("326B58"), margin_bottom=12,
    ))
    layout.append_layout_element(Paragraph(
        "Welcome to the team", font="Helvetica-Bold",
        font_size=30, font_color=HexColor("163D34"), margin_bottom=20,
    ))
    layout.append_layout_element(Paragraph(
        f"Dear {volunteer['name']},", font_size=14, margin_bottom=10,
    ))
    layout.append_layout_element(Paragraph(
        "Thank you for joining our community workshop. We are delighted "
        "to have you on board and look forward to working together.",
        font_size=13, margin_bottom=20,
    ))

    layout.append_layout_element(Paragraph(
        "YOUR FIRST DAY", font="Helvetica-Bold", font_size=11,
        font_color=HexColor("326B58"), margin_bottom=4,
    ))
    layout.append_layout_element(Paragraph(
        f"You will join us as a {volunteer['role']} on "
        f"{volunteer['start_date']}. Your mentor will be {volunteer['mentor']}.",
        font_size=13,
        background_color=HexColor("E5F0E9"), padding_top=16,
        padding_bottom=16, padding_left=16, padding_right=16,
    ))
    layout.append_layout_element(Paragraph(
        "Please arrive at 10:00 and check in with your mentor at reception. "
        "We will introduce you to the space and explain your first tasks.",
        font_size=13, margin_top=16, margin_bottom=20,
    ))
    layout.append_layout_element(Paragraph("Best wishes,", font_size=13, margin_bottom=4))
    layout.append_layout_element(Paragraph(
        "The Cedar Grove team", font="Helvetica-Bold", font_size=13,
    ))

output = folder / "output.pdf"
PDF.write(what=document, where_to=output)
print(f"Saved {len(volunteers)} letters to {output.name}")
