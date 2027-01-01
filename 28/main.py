from pathlib import Path
from borb.pdf import Document, HexColor, Page, Paragraph, PDF, SingleColumnLayout

HERE = Path(__file__).resolve().parent
sections = [
    ("agenda.pdf", "Meeting agenda"),
    ("progress.pdf", "Project progress"),
    ("decisions.pdf", "Decisions to make"),
]

handout = Document()
cover = Page()
handout.append_page(cover)
layout = SingleColumnLayout(cover, margin_top=65, margin_bottom=50)
navy = HexColor("17344B")

layout.append_layout_element(Paragraph(
    "NORTHSTAR STUDIO   /   PROJECT MEETING", font="Helvetica-Bold",
    font_size=11, font_color=HexColor("187A7B"), margin_bottom=16,
))
layout.append_layout_element(Paragraph(
    "Weekly meeting handout", font="Helvetica-Bold", font_size=30,
    font_color=navy, margin_bottom=12,
))
layout.append_layout_element(Paragraph(
    "Meeting date: 12 January 2027", font_size=14, margin_bottom=20,
))
layout.append_layout_element(Paragraph(
    "In this handout", font="Helvetica-Bold", font_size=18, font_color=navy,
))
for number, (filename, title) in enumerate(sections, start=1):
    layout.append_layout_element(Paragraph(
        f"{number:02d}   {title}", font_size=15, font_color=navy,
        background_color=HexColor("EAF3F3"), padding_top=12, padding_bottom=12,
        padding_left=12, padding_right=12, margin_bottom=6,
    ))

expected_pages = 1  # the cover is already present
for filename, title in sections:
    source = PDF.read(HERE / "inputs" / filename)
    if source is None:
        raise ValueError(f"Could not open {filename}")
    count = source.get_number_of_pages()
    for index in range(count):
        handout.append_page(source.get_page(index))
    expected_pages += count

output = HERE / "output.pdf"
PDF.write(what=handout, where_to=output)

saved = PDF.read(output)
assert saved is not None
assert saved.get_number_of_pages() == expected_pages
print(f"Saved {expected_pages} pages to {output.name}")
