# ![borb logo](../logo/borb_square_64_64.png) article 23: From a photo folder to a photographer's portfolio

**Difficulty:** Intermediate  
**Other libraries needed:** `Pillow`  
**Time to complete:** 30–40 minutes  
**What you will learn:** image galleries, JSON metadata, aspect ratios, portfolio layout, reusable templates, batch generation

## What we are going to build

A photographer often sends the same work to several clients. Rebuilding the portfolio whenever a photograph is added or a caption changes wastes time and risks inconsistencies. A small script can turn a folder of images and descriptive information into a cohesive, client-ready publication.

Our demonstration uses three credited Unsplash photographs, bundled with the tutorial so you can run it offline. We read the gallery folder, preserve the proportions of every image, and give each selected image a carefully designed page with captions and a contact strip. Replace these sample photos with your own photography before sending a real client portfolio.

## Preview

![Preview of the PDF created by the example](preview.png)

[Download the finished PDF](output.pdf).

## Before you start

Install borb using the [repository setup instructions](../README.md#get-started).

Install the extra libraries used in this example:

```bash
python -m pip install "Pillow"
```

The sample images in `gallery` are credited to their actual photographers. They are demonstration photos, not work by a fictitious photographer.

- Lake: [Rich Martello on Unsplash](https://unsplash.com/photos/a-mountain-lake-surrounded-by-trees-and-rocks-AvJ3mJ9NvPQ).
- Misty ridges: [Mostafa Meraji on Unsplash](https://unsplash.com/photos/mountains-under-white-clouds-during-daytime-9z1ARi1ZYxo).
- Dunes: [Fabian Struwe on Unsplash](https://unsplash.com/de/fotos/sanddunen-bei-sonnenuntergang-4cloovdyuvw) ([CC0 source and attribution](https://commons.wikimedia.org/wiki/File:Sandscape_(Unsplash).jpg)).

The other two photos are available under the [Unsplash License](https://unsplash.com/license). All three files have been resized for this example.

## Build the example step by step

The numbered snippets are consecutive parts of one program. You can paste them into one Python file in order, or run the included `main.py`, which contains all of them.

### Step 1: Load the gallery metadata

The provided JSON file lists each photo's filename, descriptive title, caption, photographer and source link. Read this editable file so the program will adapt when you change the collection.

The JSON file is a list of dictionaries containing the path and accompanying context for each photograph. `Path` keeps those filenames relative to the included gallery folder, and `json.loads` makes the manifest editable without touching the Python page template. The empty-list check prevents a misleading blank portfolio. The credits will be displayed with the images so the demonstration never suggests the photos were taken by the fictional portfolio owner.

[`snippet_23_01.py`](snippet_23_01.py)

```python
import json
from pathlib import Path

from PIL import Image as PILImage
from borb.pdf import (Document, FixedColumnWidthTable, HexColor, Image,
    LayoutElement, Page, Paragraph, PDF, SingleColumnLayout, Table)

HERE = Path(__file__).resolve().parent
ASSETS = HERE / "gallery"
manifest = ASSETS / "collection.json"

items = json.loads(manifest.read_text(encoding="utf-8"))
if not items:
    raise ValueError("The portfolio needs at least one entry.")
```

### Step 2: Keep image proportions

Read the original width and height with Pillow and calculate the largest size that fits the allotted space without stretching or cropping. borb centers each photograph automatically.

Pillow reads the picture's original pixel dimensions. We calculate two possible scale factors, one based on the available width and one based on the available height, then choose the smaller one. Multiplying both dimensions by this same ratio preserves the aspect ratio and fits the picture inside both limits. Converting the computed dimensions to integers produces the size passed to borb, whose horizontal alignment centers the photograph in the available space.

[`snippet_23_02.py`](snippet_23_02.py)

```python
# Keep images in proportion, even when portrait and landscape photos are mixed.
def photo(item, max_width, max_height):
    path = ASSETS / item["file"]
    with PILImage.open(path) as original:
        ratio = min(max_width / original.width, max_height / original.height)
        size = (max(1, round(original.width * ratio)),
                max(1, round(original.height * ratio)))
    return Image(path, size=size,
                 horizontal_alignment=LayoutElement.HorizontalAlignment.MIDDLE)
```

### Step 3: Build each portfolio page

Use a SingleColumnLayout to place the collection header, one photograph, its title and caption in reading order. Give the photographer credit beneath the main image.

`enumerate(items, 1)` supplies a photo and a one-based study number each time around the loop. Create and append a Page for that photo, then put the common heading and caption information in a SingleColumnLayout. The main image's maximum dimensions come from the template, so the same function accommodates portraits and landscape photos. Formatting the number with `:02d` gives labels such as STUDY 01. The name and photo credit are taken directly from the current manifest record.

[`snippet_23_03.py`](snippet_23_03.py)

```python
INK = HexColor("16323A")
MUTED = HexColor("63736F")
ACCENT = HexColor("A86C44")
PALE = HexColor("F7F2E9")

portfolio = Document()
for number, item in enumerate(items, 1):
    page = Page()
    portfolio.append_page(page)
    layout = SingleColumnLayout(page, margin_top=40, margin_bottom=40,
                                margin_left=48, margin_right=48)
    layout.append_layout_element(Paragraph("SOLSTICE  /  VISUAL STUDIES",
        font_size=10, font="Helvetica-Bold", font_color=ACCENT, margin_bottom=6))
    layout.append_layout_element(Paragraph("Light & landscape", font_size=34,
        font="Times-Roman", font_color=INK, margin_top=6, margin_bottom=6))
    layout.append_layout_element(Paragraph("Portfolio demonstration  |  Unsplash sample photographs",
        font_size=10, font_color=MUTED, margin_bottom=16))

    layout.append_layout_element(photo(item, 499, 345))
    layout.append_layout_element(Paragraph(f"STUDY {number:02d}", font_size=10,
        font="Helvetica-Bold", font_color=ACCENT, margin_top=16, margin_bottom=4))
    layout.append_layout_element(Paragraph(item["title"], font_size=26,
        font="Times-Roman", font_color=INK, margin_top=4, margin_bottom=5))
    layout.append_layout_element(Paragraph(item["caption"], font_size=13,
        font_color=INK, margin_bottom=6))
    layout.append_layout_element(Paragraph(
        f"Photograph by {item['photographer']} / Unsplash", font_size=10,
        font_color=MUTED, margin_bottom=14))
```

### Step 4: Add a contact strip and save

A borderless table puts smaller versions of three photos next to each other. Save the finished document and check that every entry generated one page.

This step's first lines are indented because we are still inside the photo loop. The contact strip uses the first three images from the manifest and creates a small, padded table cell for each. The same photo helper is called with smaller maximum dimensions, avoiding a separate scaling implementation. The last lines, outside the loop, save all pages into one PDF and verify one page per manifest entry.

[`snippet_23_04.py`](snippet_23_04.py)

```python
    # A borderless table keeps the three thumbnails side by side.
    contact_strip = FixedColumnWidthTable(number_of_rows=1,
        number_of_columns=min(3, len(items)), margin_bottom=8)
    for other in items[:3]:
        contact_strip.append_layout_element(Table.TableCell(photo(other, 151, 94),
            background_color=PALE, padding_left=4, padding_right=4,
            padding_top=4, padding_bottom=4))
    layout.append_layout_element(contact_strip.no_borders())
    layout.append_layout_element(Paragraph(
        f"DEMO COLLECTION  /  {number:02d} of {len(items):02d}",
        font_size=9, font_color=MUTED))

PDF.write(what=portfolio, where_to=HERE / "output.pdf")
assert portfolio.get_number_of_pages() == len(items)
print(f"Built a {len(items)}-page portfolio from {manifest.name}.")
```

## Run the complete example

From this article’s directory, run:

```bash
python main.py
```

Open `output.pdf` to see the three-page Solstice demonstration portfolio. The `gallery` folder contains the credited sample photographs and `collection.json`. Replace entries with your own filenames, captions and credits, then rerun the script. Existing gallery files are preserved.

## Take it further

Create different collection files for different clients, and use your own licensed or original photos. Try changing the page dimensions for a square portfolio or include a front cover and contact details.

## Want to learn more?

If you want to learn more, check out the [borb examples](https://github.com/borb-pdf/borb_examples), the [borb source code](https://github.com/borb-pdf/borb), and the [other articles in this collection](../README.md).
