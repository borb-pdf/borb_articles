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

Use the GitHub version of borb described in the [setup instructions](../README.md#get-started) until the recently added features in this example are available in a released package.

The included U3D model and matching poster are published fixtures from the [borb source repository](https://github.com/borb-pdf/borb/tree/71a46722a1ea1f092175c1283e678a219370822e/tests/pdf_tests/layout_element_tests/annotation_tests/fixtures/u3d). See [model provenance](MODEL-PROVENANCE.md) and [borb licensing](BORB-LICENSE.md). The model is ready to embed; this example does not convert other 3D formats. A compatible desktop viewer (such as Acrobat Reader) is needed to play 3D. If the reader cannot do that, the static image remains visible.

## Build the example step by step

The numbered snippets are consecutive parts of one program. You can paste them into one Python file in order, or run the included `main.py`, which contains all of them.

### Step 1: Gather the artwork and exhibit details

A short exhibit record keeps the story separate from the page design. We use a model and a matching picture from the borb project, rather than asking visitors to install any modelling software.

The `model` and `poster` variables point to two existing assets in the article folder: the three-dimensional mascot file and a normal picture of the same model. The `exhibit` dictionary holds the title and descriptive information separately. That keeps the document design reusable and means the example can run without creating a shape or downloading artwork.

[`snippet_17_01.py`](snippet_17_01.py)

```python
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
```

### Step 2: Create a gallery-style label

We choose a cream, navy and gold palette inspired by museum labels, add a page, and use a single-column layout to arrange the title and collection information with generous margins. The text is placed automatically in order.

Create the Document, append one Page and attach a SingleColumnLayout with margins. The six-digit color codes give the text and panels a consistent gallery-label look. Each title and subtitle is a separate text element appended in its intended reading order; font size, weight and bottom spacing determine which line looks most prominent. The same layout will later hold both the exhibit and the wall label.

[`snippet_17_02.py`](snippet_17_02.py)

```python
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
```

### Step 3: Place the artwork and make it interactive

A two-row table holds the centered picture and the gallery caption, with padding and background colours. First a normal picture makes sure the artwork can be seen in a browser or on paper. Then the interactive model is placed exactly over the same image, using the position borb has already calculated. This is the only explicit placement operation: two elements need to occupy the same space rather than appear one after another.

The `Image` and caption are stacked in a two-row table, which borb places within the current page layout. After adding that table, `picture.get_previous_paint_box()` tells us where the picture was actually placed. A `ThreeDAnnotation` is an interactive region rather than ordinary flowing text. It uses the model and poster, then paints into that exact existing rectangle so it replaces the poster when activated instead of sitting below it. This is a rare case where overlap is intentional; the rectangle comes from borb's own layout calculation, not manually selected coordinates.

[`snippet_17_03.py`](snippet_17_03.py)

```python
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
```

### Step 4: Give the visitor context and viewing instructions

A visitor needs to understand why the object is interesting and how to explore it. We write a short wall-label description, add instructions for compatible readers and provide a clickable link to the project.

The remaining paragraphs use the same palette and layout. The line about interacting with the model explains what visitors can try in a supporting viewer; the static poster remains useful even where interaction is unavailable. The project link uses `ChunkWithURL`, which accepts visible text and the web address separately. This avoids making a long URL the main body of the gallery label.

[`snippet_17_04.py`](snippet_17_04.py)

```python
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
```

### Step 5: Save the exhibition sheet and check the original file

We also attach the original model for people who want to work with it themselves. Reopen the finished document and check that the attachment's bytes are identical to the input file, so we know the exact original is recoverable.

`append_file` adds the original model bytes under its own name, separately from the interactive model that appears over the picture. The recipient can save that file using the attachment panel even if they cannot interact with the embedded exhibit. `PDF.read` then opens what was written and the assertions check both the page count and the exact attached bytes. They do not prove that every PDF viewer can display the interactive scene.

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
