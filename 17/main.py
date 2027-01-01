from pathlib import Path
from borb.pdf import (
    Chunk, ChunkWithURL, Document, HexColor, Image, Page,
    Paragraph, PDF, Shape, ThreeDAnnotation,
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

width, height = 595, 842
document = Document()
page = Page(width_in_points=width, height_in_points=height)
document.append_page(page)

ink = HexColor("202C35")
muted = HexColor("53666B")
cream = HexColor("FFF9ED")
yellow = HexColor("E6B625")
navy = HexColor("223744")


def rectangle(x, y, w, h, color):
    Shape(
        coordinates=[(0, 0), (w, 0), (w, h), (0, h), (0, 0)],
        fill_color=color,
    ).paint((x, y, w, h), page)


def text(value, x, y, w, size=12, color=ink, font="Helvetica"):
    Chunk(value, font=font, font_size=size, font_color=color).paint(
        (x, y, w, size + 8), page
    )


rectangle(0, 0, width, height, cream)
rectangle(0, 824, width, 18, navy)
text("THE DESIGN CABINET", 40, 780, 400, 12, muted, "Helvetica-Bold")
text("EXHIBIT  " + exhibit["number"], 427, 780, 130, 9, muted)
text(exhibit["name"], 40, 727, 515, 38, ink, "Times-Bold")
text(exhibit["collection"].upper(), 40, 701, 515, 11, muted)

# Draw a display panel and a short label underneath the artwork.
rectangle(40, 323, 515, 362, navy)
rectangle(40, 323, 515, 36, yellow)

model_box = (144, 366, 307, 306)

# The ordinary image keeps the exhibit visible in readers that ignore 3D.
Image(poster, size=(307, 306)).paint(model_box, page)

# On top of that image, add an interactive version at the same size.
ThreeDAnnotation(
    model=model,
    poster=poster,
    contents="Three-dimensional model of the yellow borb mascot.",
    size=(307, 306),
).paint(model_box, page)

text("01   /   DIGITAL SCULPTURE", 54, 333, 240, 10, navy, "Helvetica-Bold")
text("Click the artwork to explore it in 3D", 300, 333, 249, 10, navy)

text("A familiar face, a new angle", 40, 275, 515, 23, ink, "Times-Bold")
Paragraph(
    exhibit["description"],
    font_size=13,
    font_color=ink,
    multiplied_leading=1.25,
).paint((40, 176, 515, 85), page)

text("HOW TO EXPLORE", 40, 147, 515, 10, muted, "Helvetica-Bold")
Paragraph(
    "Open in a compatible desktop PDF reader such as Adobe Acrobat Reader. "
    "If you trust the document, enable 3D content when prompted and click "
    "the model to rotate it. Otherwise, the still image tells the story.",
    font_color=muted,
    font_size=11,
    multiplied_leading=1.25,
).paint((40, 59, 515, 80), page)

ChunkWithURL(
    "Model from the borb project  /  source and licensing",
    "https://github.com/borb-pdf/borb",
    font_size=10,
    font_color=navy,
).paint((40, 27, 515, 20), page)

# Let a curator retrieve the original artwork as well as interact with it.
document.append_file(model.name, model.read_bytes())
PDF.write(what=document, where_to=output)

# Check that we can open the finished one-page document and recover the model.
saved = PDF.read(output)
assert saved is not None
assert saved.get_number_of_pages() == 1
assert saved.get_files()[model.name] == model.read_bytes()
print(f"Created {output.name} and verified the downloadable model.")
