# ![borb logo](../logo/borb_square_64_64.png) article 17: A museum exhibit on a single page

**Difficulty:** Intermediate  
**Other libraries needed:** `Pillow`  
**Time to complete:** 20–30 minutes  
**What you will learn:** 3D models, interactive documents, image fallback, exhibit labels, file attachments, clickable links

## What we are going to build

A museum team wants to share the highlights of an exhibition with people who cannot visit in person. A photo is a useful starting point, but it does not let the visitor examine an artwork from another angle. We can make a single exhibition sheet that works both as a beautifully designed printable label and, in a suitable viewer, an interactive exhibit.

Our fictional Design Cabinet uses the genuine borb mascot model as its artwork. The page includes a gallery-style label, a rendered image, a model that can be rotated in a compatible PDF viewer and the downloadable original artwork. No internet connection is needed to generate it.

## Preview

![Preview of the PDF created by the example](preview.png)

[Download the finished PDF](output.pdf).

## Before you start

Install borb using the [repository setup instructions](../README.md#get-started).

Install the extra libraries used in this example:

```bash
python -m pip install "Pillow"
```

The included U3D model and matching poster are published fixtures from the [borb source repository](https://github.com/borb-pdf/borb/tree/71a46722a1ea1f092175c1283e678a219370822e/tests/pdf_tests/layout_element_tests/annotation_tests/fixtures/u3d). See [model provenance](MODEL-PROVENANCE.md) and [borb licensing](BORB-LICENSE.md). The model is ready to embed; this example does not convert other 3D formats. A compatible desktop viewer (such as Acrobat Reader) is needed to play 3D. If the reader cannot do that, the static image remains visible.

## Build the example step by step

The numbered snippets are consecutive parts of one program. You can paste them into one Python file in order, or run the included `main.py`, which contains all of them.

### Step 1: Gather the artwork and exhibit details

A short exhibit record keeps the story separate from the page design. We use a model and a matching picture from the borb project, rather than asking visitors to install any modelling software.

[`snippet_17_01.py`](snippet_17_01.py)

```python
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
```

### Step 2: Create a gallery-style label

We choose a cream, navy and gold palette inspired by museum labels, add a page, and place the title and collection information with generous margins. The two small drawing helpers each place a coloured rectangle or a line of text in a chosen spot.

[`snippet_17_02.py`](snippet_17_02.py)

```python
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
```

### Step 3: Place the artwork and make it interactive

First a normal picture makes sure the artwork can be seen in a browser or on paper. Then the interactive model is placed exactly over the same area. Keeping their width and height nearly square avoids distorting the mascot.

[`snippet_17_03.py`](snippet_17_03.py)

```python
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
```

### Step 4: Give the visitor context and viewing instructions

A visitor needs to understand why the object is interesting and how to explore it. We write a short wall-label description, add instructions for compatible readers and provide a clickable link to the project.

[`snippet_17_04.py`](snippet_17_04.py)

```python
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
```

### Step 5: Save the exhibition sheet and check the original file

We also attach the original model for people who want to work with it themselves. Reopen the finished document and check that the attachment's bytes are identical to the input file, so we know the exact original is recoverable.

[`snippet_17_05.py`](snippet_17_05.py)

```python
# Let a curator retrieve the original artwork as well as interact with it.
document.append_file(model.name, model.read_bytes())
PDF.write(what=document, where_to=output)

# Check that we can open the finished one-page document and recover the model.
saved = PDF.read(output)
assert saved is not None
assert saved.get_number_of_pages() == 1
assert saved.get_files()[model.name] == model.read_bytes()
print(f"Created {output.name} and verified the downloadable model.")
```

## Run the complete example

From this article’s directory, run:

```bash
python main.py
```

Open output.pdf to see the finished one-page exhibit sheet. The still image can be printed; in a compatible desktop reader, activate 3D and rotate the model. The script also checks that the original U3D file is retrievable from the document. Rerunning replaces the generated PDF only.

## Take it further

Try replacing the model, still image and exhibit description with another artwork that you have permission to share. Add an inventory number or curator contact details, or generate one sheet for every object in your collection.

## Want to learn more?

If you want to learn more, check out the [borb examples](https://github.com/borb-pdf/borb_examples), the [borb source code](https://github.com/borb-pdf/borb), and the [other articles in this collection](../README.md).
