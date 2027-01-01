from pathlib import Path
from borb.pdf import (
    Chunk, ChunkWithURL, Document, FixedColumnWidthTable, HexColor, Image,
    LayoutElement, Page, Paragraph, PDF, SingleColumnLayout, Table, ThreeDAnnotation,
)

folder = Path(__file__).resolve().parent
model = folder / "borb-logo.u3d"
poster = folder / "borb-logo-poster.png"
output = folder / "output.pdf"

# A fictional exhibition, using borb's own published mascot model.
exhibit = {
    "name": "Borb in the round",
    "number": "DT-017",
    "collection": "Design & digital craft",
    "description": (
        "A bright, rounded character built from a handful of expressive shapes. "
        "Seen from another angle, the little wings, tail and feet give the "
        "familiar flat logo an unexpected sense of volume."
    ),
}

document = Document()
page = Page()
document.append_page(page)
layout = SingleColumnLayout(
    page, margin_left=42, margin_right=42, margin_top=40, margin_bottom=40,
)

ink = HexColor("202C35")
muted = HexColor("53666B")
cream = HexColor("FFF9ED")
yellow = HexColor("E6B625")
navy = HexColor("223744")

layout.append_layout_element(
    Chunk("THE DESIGN CABINET  /  EXHIBIT " + exhibit["number"],
          font="Helvetica-Bold", font_size=11, font_color=muted)
)
layout.append_layout_element(
    Chunk(exhibit["name"], font="Times-Bold", font_size=38, font_color=ink,
          margin_top=10, margin_bottom=8)
)
layout.append_layout_element(
    Chunk(exhibit["collection"].upper(), font_size=11, font_color=muted)
)

# The ordinary image keeps the exhibit visible in readers that ignore 3D.
size = (320, 319)
picture = Image(poster, size=size,
                horizontal_alignment=LayoutElement.HorizontalAlignment.MIDDLE)

display = FixedColumnWidthTable(2, 1)
display.append_layout_element(Table.TableCell(
    picture, background_color=navy, padding_top=16, padding_bottom=16,
))
display.append_layout_element(Table.TableCell(
    Paragraph("01 / DIGITAL SCULPTURE     |     Click the artwork to explore it in 3D",
              font="Helvetica-Bold", font_size=11, font_color=navy),
    background_color=yellow, padding_left=14, padding_right=14,
    padding_top=9, padding_bottom=9,
))
layout.append_layout_element(display.no_borders())

# Put the interactive model directly over the already positioned still image.
model_box = picture.get_previous_paint_box()
assert model_box is not None
ThreeDAnnotation(
    model=model,
    poster=poster,
    contents="Three-dimensional model of the yellow borb mascot.",
    size=size,
).paint(model_box, page)

layout.append_layout_element(
    Chunk("A familiar face, a new angle", font="Times-Bold",
          font_size=23, font_color=ink)
)
layout.append_layout_element(Paragraph(
    exhibit["description"], font_size=13, font_color=ink,
    multiplied_leading=1.25, margin_top=8,
))

layout.append_layout_element(Paragraph(
    "HOW TO EXPLORE", font="Helvetica-Bold", font_size=10, font_color=navy,
    background_color=cream, padding_left=12, padding_right=12,
    padding_top=8, padding_bottom=8, margin_top=16, margin_bottom=5,
))
layout.append_layout_element(Paragraph(
    "Open in a compatible desktop PDF reader such as Adobe Acrobat Reader. "
    "If you trust the document, enable 3D content when prompted and click "
    "the model to rotate it. Otherwise, the still image tells the story.",
    font_color=muted, font_size=11, multiplied_leading=1.25, margin_top=8,
))

layout.append_layout_element(ChunkWithURL(
    "Model from the borb project  /  source and licensing",
    "https://github.com/borb-pdf/borb",
    font_size=10, font_color=navy,
))

# Let a curator retrieve the original artwork as well as interact with it.
document.append_file(model.name, model.read_bytes())
PDF.write(what=document, where_to=output)

# Check that we can open the finished one-page document and recover the model.
saved = PDF.read(output)
assert saved is not None
assert saved.get_number_of_pages() == 1
assert saved.get_files()[model.name] == model.read_bytes()
print(f"Created {output.name} and verified the downloadable model.")
