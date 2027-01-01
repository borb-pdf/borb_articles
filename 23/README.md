# ![borb logo](../logo/borb_square_64_64.png) article 23: From a photo folder to a photographer's portfolio

**Difficulty:** Intermediate  
**Other libraries needed:** `Pillow`, `numpy`  
**Time to complete:** 30–40 minutes  
**What you will learn:** image galleries, JSON metadata, aspect ratios, portfolio layout, reusable templates, batch generation

## What we are going to build

A photographer often sends the same work to several clients. Rebuilding the portfolio whenever a photograph is added or a caption changes wastes time and risks inconsistencies. A small script can turn a folder of images and descriptive information into a cohesive, client-ready publication.

Our demonstration generates original synthetic landscape illustrations, so it works without external image services. We then read the gallery folder, preserve the proportions of every image, and give each selected image a carefully designed page with captions and a contact strip.

## Preview

![Preview of the PDF created by the example](preview.png)

[Download the finished PDF](output.pdf).

## Before you start

Install borb using the [repository setup instructions](../README.md#get-started).

Install the extra libraries used in this example:

```bash
python -m pip install "Pillow" "numpy"
```

## Build the example step by step

The numbered snippets are consecutive parts of one program. You can paste them into one Python file in order, or run the included `main.py`, which contains all of them.

### Step 1: Create a gallery folder and metadata file

Write a small JSON file listing the filename, title, location and caption for each image. This is the information the portfolio will use later. The sample entries describe fictional scenes; the optional seed and colour fields help generate the demo artwork.

[`snippet_23_01.py`](snippet_23_01.py)

```python
import json
from pathlib import Path

import numpy as np
from PIL import Image as PILImage, ImageDraw, ImageFilter
from borb.pdf import Chunk, Document, HexColor, Image, Page, Paragraph, PDF, Shape

HERE = Path(__file__).resolve().parent
ASSETS = HERE / "gallery"
ASSETS.mkdir(exist_ok=True)
manifest = ASSETS / "collection.json"
collection = [
    {"file": "dawn.jpg", "title": "Before the world wakes", "location": "Fictional alpine lake", "caption": "A band of golden light over blue ridges. An exercise in quiet composition and negative space.", "seed": 13, "sky": [245, 180, 122], "water": [46, 88, 112]},
    {"file": "mist.jpg", "title": "A thousand shades of blue", "location": "Fictional coastal range", "caption": "Layers of distant peaks dissolve into the morning mist, giving the foreground a sense of scale.", "seed": 29, "sky": [177, 205, 215], "water": [49, 104, 119]},
    {"file": "dusk.jpg", "title": "The last light", "location": "Fictional highland valley", "caption": "A copper sunset and dark ridges reflected in the water. A study in warm and cool colour contrast.", "seed": 41, "sky": [223, 130, 113], "water": [63, 66, 104]},
]
if not manifest.exists():
    manifest.write_text(json.dumps(collection, indent=2), encoding="utf-8")
```

### Step 2: Make offline sample artwork

Create original landscape images using a gradual sky, layers of mountain silhouettes and a lake reflection. A random seed makes the same sample every time. We only create missing files, so your own images are not overwritten. If you already have photographs, you can skip this demonstration step.

[`snippet_23_02.py`](snippet_23_02.py)

```python
# Original synthetic landscape artwork for a fully offline tutorial.
def landscape(item):
    width, height = 1200, 780
    rng = np.random.default_rng(item["seed"])
    y = np.linspace(0, 1, height)[:, None, None]
    sky = np.array(item["sky"], dtype=float)
    water = np.array(item["water"], dtype=float)
    upper = np.array([43, 69, 106], dtype=float)
    pixels = np.broadcast_to(upper + (sky - upper) * np.minimum(y * 2.0, 1), (height, width, 3)).copy()
    pixels[510:] = water + np.linspace(1.0, 0.1, height - 510)[:, None, None] * 25
    source = PILImage.fromarray(np.uint8(np.clip(pixels, 0, 255)), "RGB")
    glow = PILImage.new("RGB", source.size)
    sun = ImageDraw.Draw(glow)
    sx = 410 + 260 * (item["seed"] % 3)
    sun.ellipse((sx-55, 187-55, sx+55, 187+55), fill=(255, 215, 160))
    glow = glow.filter(ImageFilter.GaussianBlur(24))
    source = PILImage.fromarray(np.uint8(np.clip(np.array(source, dtype=float) + np.array(glow) * 0.37, 0, 255)))
    draw = ImageDraw.Draw(source)
    draw.ellipse((sx-29, 158, sx+29, 216), fill=(250, 229, 188))
    # Each closer mountain layer is darker and more distinct.
    for layer in range(5):
        ridge = 278 + layer * 50
        xs = np.arange(0, width + 10, 10)
        ys = ridge + (48 + layer * 9) * np.sin(xs / (150-layer*8) + rng.uniform(0, 6))
        ys += 21 * np.sin(xs / 43 + rng.uniform(0, 6)) + rng.normal(0, 5, len(xs))
        colour = tuple(np.uint8(sky * (0.50 - layer * 0.06) + water * (0.42 + layer * 0.04)))
        draw.polygon(list(zip(xs, ys.astype(int))) + [(width, 510), (0, 510)], fill=colour)
    # A softly distorted version of the landscape makes the lake reflection.
    reflection = source.crop((0, 240, width, 510)).transpose(PILImage.Transpose.FLIP_TOP_BOTTOM)
    reflection = reflection.filter(ImageFilter.GaussianBlur(5))
    source.paste(PILImage.blend(source.crop((0, 510, width, 780)), reflection, 0.32), (0, 510))
    draw = ImageDraw.Draw(source)
    for _ in range(380):
        x = int(rng.integers(0, width))
        yy = int(rng.integers(517, height))
        length = int(rng.integers(5, 65))
        color = tuple(int(v) for v in np.clip(water + rng.uniform(-12, 45), 0, 255))
        draw.line((x, yy, min(width, x + length), yy), fill=color, width=1)
    grain = rng.normal(0, 1.7, (height, width, 1))
    return PILImage.fromarray(np.uint8(np.clip(np.array(source, dtype=float) + grain, 0, 255)))


for item in collection:
    destination = ASSETS / item["file"]
    if not destination.exists():
        landscape(item).save(destination, quality=91)
```

### Step 3: Load the gallery and fit each image

Read the list from the editable file and define the portfolio's colours and typography. Each photo is resized to fit a given display area while retaining its proportions. This keeps both portrait and landscape images looking natural.

[`snippet_23_03.py`](snippet_23_03.py)

```python
# Load the editable gallery folder, not the sample list in our program.
items = json.loads(manifest.read_text(encoding="utf-8"))
if not items:
    raise ValueError("The portfolio needs at least one entry.")

PAPER = HexColor("F7F2E9")
INK = HexColor("16323A")
MUTED = HexColor("63736F")
ACCENT = HexColor("A86C44")


def rect(page, x, top, width, height, color):
    Shape([(0, 0), (width, 0), (width, height), (0, height), (0, 0)],
          fill_color=color, stroke_color=None).paint((x, 842-top-height, width, height), page)


def text(page, value, top, size=11, color=INK, font="Helvetica", x=48, width=499):
    Chunk(value, font=font, font_size=size, font_color=color).paint((x, 842-top-size, width, size), page)


def photo(page, item, x, top, width, height):
    # Resize within the display area while keeping the original proportions.
    with PILImage.open(ASSETS / item["file"]) as original:
        ratio = min(width / original.width, height / original.height)
        actual_width = max(1, round(original.width * ratio))
        actual_height = max(1, round(original.height * ratio))
        picture = Image(original.convert("RGB"), size=(actual_width, actual_height))
        picture.paint((x + (width-actual_width)//2, 842-top-height + (height-actual_height)//2,
                       actual_width, actual_height), page)
```

### Step 4: Publish one page per selected image

Give each image a large display area and a clearly separated title and description. A smaller strip of images connects the pages visually. Because the layout is repeated in a loop, adding a new entry creates a new page without changing the layout code.

[`snippet_23_04.py`](snippet_23_04.py)

```python
portfolio = Document()
for number, item in enumerate(items, 1):
    page = Page()
    portfolio.append_page(page)
    rect(page, 0, 0, 595, 842, PAPER)
    text(page, "SOLSTICE  /  VISUAL STUDIES", 35, 10, ACCENT, "Helvetica-Bold")
    text(page, "Light & landscape", 59, 34, INK, "Times-Roman")
    text(page, "Selected work  |  Original synthetic landscape artwork", 104, 10, MUTED)
    # The picture has a fixed area but never gets stretched.
    photo(page, item, 48, 132, 499, 325)
    text(page, f"STUDY {number:02d}", 481, 10, ACCENT, "Helvetica-Bold")
    text(page, item["title"], 505, 26, INK, "Times-Roman")
    text(page, item["location"], 543, 11, MUTED)
    Paragraph(item["caption"], font_color=INK, font_size=14).paint((48, 842-640, 499, 73), page)
    rect(page, 48, 662, 499, 1, HexColor("C9BDA9"))
    # A contact strip links the collection visually.
    for index, other in enumerate(items[:3]):
        photo(page, other, 48 + index * 169, 679, 157, 89)
    text(page, "PORTFOLIO COLLECTION", 806, 9, MUTED, "Helvetica-Bold")
    text(page, f"{number:02d} / {len(items):02d}", 806, 9, MUTED, x=500, width=48)
PDF.write(what=portfolio, where_to=HERE / "output.pdf")
print(f"Built a {len(items)}-page portfolio from {manifest.name}.")
```

## Run the complete example

From this article’s directory, run:

```bash
python main.py
```

Open `output.pdf` to see the three-page Solstice portfolio. The `gallery` folder contains the original sample images and `collection.json`. Replace entries with your own filenames and captions, then rerun the script. Existing gallery files are preserved.

## Take it further

Create different collection files for different clients, and use your own licensed or original photos. Try changing the page dimensions for a square portfolio or include a front cover and contact details.

## Want to learn more?

If you want to learn more, check out the [borb examples](https://github.com/borb-pdf/borb_examples), the [borb source code](https://github.com/borb-pdf/borb), and the [other articles in this collection](../README.md).
