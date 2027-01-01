# ![borb logo](../logo/borb_square_64_64.png) article 14: Turn property listings into ready-to-share brochures

**Difficulty:** Intermediate  
**Other libraries needed:** `Pillow`  
**Time to complete:** 25–35 minutes  
**What you will learn:** property listings, reusable layouts, illustrations, data-driven pages, clickable links, batch generation

## What we are going to build

A real estate team updates property prices, sizes and descriptions every week. Instead of laying out each brochure again in a design tool, store the information in a consistent format and let a Python program turn it into a polished page. Each property receives a full-page listing with an original architectural illustration, a price, key facts, nearby facilities and a clickable call to action. All properties, prices, distances and links are fictional; the illustrations are drawn by the program using simple shapes.

## Preview

![Preview of the PDF created by the example](preview.png)

[Download the finished PDF](output.pdf).

## Before you start

Install borb using the [repository setup instructions](../README.md#get-started).

Install the extra libraries used in this example:

```bash
python -m pip install "Pillow"
```

No external image search or map service is used. The example links use example.org and are not real listings or booking pages.

## Build the example step by step

The numbered snippets are consecutive parts of one program. You can paste them into one Python file in order, or run the included `main.py`, which contains all of them.

### Step 1: Describe each property with data

Use a list of dictionaries to record the important details of each property. Separating the details from the page design makes it easy to add another home or update a price without changing the layout.

[`snippet_14_01.py`](snippet_14_01.py)

```python
from pathlib import Path
from PIL import Image as PILImage, ImageDraw

from borb.pdf import ChunkWithURL, Document, HexColor, Image, Page, Paragraph, PDF, Shape

HERE = Path(__file__).resolve().parent
W, H = 595, 842
listings = [
    {
        "reference": "HL-021",
        "name": "The Linden House",
        "area": "Westwood Gardens",
        "price": 385000,
        "size": 142,
        "beds": 3,
        "baths": 2,
        "description": (
            "A compact contemporary home with an open-plan kitchen and living "
            "room, a separate study and a sheltered rear terrace. Large "
            "windows overlook the garden."
        ),
        "features": ["Open-plan living", "Dedicated study", "Private garden"],
        "nearby": [("Rail station", "0.8 km"), ("Local shops", "0.4 km"),
                   ("Park entrance", "0.3 km")],
        "wall": "#DFD5BD",
        "roof": "#3A4B44",
        "url": "https://example.org/properties/HL-021",
    },
    {
        "reference": "HL-022",
        "name": "Alder Court",
        "area": "Riverside Quarter",
        "price": 420000,
        "size": 158,
        "beds": 4,
        "baths": 2,
        "description": (
            "A two-storey family home with a generous living area, a utility "
            "room and a quiet upstairs workspace. A covered entrance opens "
            "onto a planted courtyard."
        ),
        "features": ["Four bedrooms", "Upstairs workspace", "Covered entrance"],
        "nearby": [("Rail station", "1.1 km"), ("Local shops", "0.2 km"),
                   ("Park entrance", "0.6 km")],
        "wall": "#E1C0A2",
        "roof": "#46556A",
        "url": "https://example.org/properties/HL-022",
    },
]
CREAM = "F8F5EC"
FOREST = "24413C"
INK = "2E403D"
MUTED = "62736B"
BRASS = "B5844F"
```

### Step 2: Draw an original illustration

Use Pillow to draw the landscape, walls, roof, windows and trees. The number of bedrooms changes the illustration, and the colors come from the property data. This makes the example self-contained. In a real listing, replace the illustration with photographs you have permission to publish.

[`snippet_14_02.py`](snippet_14_02.py)

```python
def property_illustration(listing):
    # Draw an original miniature architectural scene instead of stock photos.
    image = PILImage.new("RGB", (1200, 620), "#DDEBE6")
    draw = ImageDraw.Draw(image)
    draw.ellipse((825, 35, 1015, 225), fill="#F7E5BC")
    draw.polygon([(0, 315), (235, 190), (470, 340), (745, 172),
                  (1200, 305), (1200, 620), (0, 620)], fill="#AFC9B9")
    draw.polygon([(0, 395), (290, 300), (600, 390), (885, 300),
                  (1200, 365), (1200, 620), (0, 620)], fill="#A0BAA5")
    draw.rectangle((0, 450, 1200, 620), fill="#B5C39F")
    draw.polygon([(0, 620), (1200, 620), (920, 480), (210, 480)],
                 fill="#9BAA8B")
    draw.polygon([(575, 620), (730, 620), (690, 480), (630, 480)],
                 fill="#E1D2AC")
    # House: west elevation, shaded side and pitched roof.
    draw.polygon([(275, 230), (740, 230), (740, 490), (275, 490)],
                 fill=listing["wall"])
    draw.polygon([(740, 230), (940, 310), (940, 490), (740, 490)],
                 fill="#BCAF92")
    draw.polygon([(220, 244), (505, 95), (795, 244)], fill=listing["roof"])
    draw.polygon([(505, 95), (735, 180), (980, 326), (795, 244)],
                 fill="#58685D")
    draw.rectangle((275, 465, 740, 490), fill="#AD9E7C")
    if listing["beds"] == 4:
        draw.rectangle((400, 196, 625, 339), fill=listing["wall"])
        draw.polygon([(374, 204), (512, 132), (649, 204)], fill=listing["roof"])
        window_positions = [(419, 216), (539, 216), (315, 343), (520, 343)]
    else:
        window_positions = [(315, 280), (485, 280)]
    for x, y in window_positions:
        draw.rectangle((x, y, x + 90, y + 85), fill="#F7F1DC")
        draw.rectangle((x + 7, y + 7, x + 83, y + 78), fill="#6C9495")
        draw.polygon([(x + 7, y + 7), (x + 33, y + 7),
                      (x + 83, y + 57), (x + 83, y + 78)],
                     fill="#A7C6C1")
        draw.rectangle((x + 43, y + 7, x + 48, y + 78), fill="#F7F1DC")
        draw.rectangle((x - 3, y + 85, x + 93, y + 90), fill="#A49171")
    draw.rectangle((625, 358, 704, 490), fill="#6B5744")
    draw.rectangle((636, 369, 693, 417), fill="#8CACAF")
    draw.ellipse((688, 435, 696, 443), fill="#D6B87D")
    draw.polygon([(785, 340), (894, 382), (894, 450), (785, 450)],
                 fill="#6C9495")
    for x, base, scale in [(118, 503, 90), (1030, 492, 115), (1125, 502, 60)]:
        draw.rectangle((x - 8, base - scale, x + 8, base), fill="#6F6248")
        draw.ellipse((x - scale, base - 2 * scale, x + scale, base - 30),
                     fill="#567C67")
        draw.ellipse((x - scale // 2, base - 2 * scale,
                      x + scale, base - scale // 2), fill="#6F9476")
    return image
```

### Step 3: Build a reusable page design

Choose a consistent color scheme and write small functions that place text and colored panels at specified distances from the left and top of the page. Display the property name and price, then the illustration and three easy-to-scan facts.

[`snippet_14_03.py`](snippet_14_03.py)

```python
def block(page, x, top, width, height, color):
    Shape(
        coordinates=[(0, 0), (width, 0), (width, height),
                     (0, height), (0, 0)],
        fill_color=HexColor(color),
        stroke_color=None,
    ).paint((x, H - top - height, width, height), page)


def text(page, value, x, top, width, size=12, color=INK, bold=False,
         font=None):
    paragraph = Paragraph(
        value, font_size=size, font_color=HexColor(color),
        font=font or ("Helvetica-Bold" if bold else "Helvetica"),
        multiplied_leading=1.35,
    )
    _, height = paragraph.get_size((width, 500))
    paragraph.paint((x, H - top - height, width, height), page)


def property_page(listing):
    page = Page(width_in_points=W, height_in_points=H)
    block(page, 0, 0, W, H, CREAM)
    block(page, 0, 0, W, 9, FOREST)
    text(page, "H A R B O R   &   L I N D E N", 36, 27, 523, 10, FOREST, True)
    text(page, "HOMES  /  FICTIONAL LISTING", 36, 47, 523, 9, MUTED)
    text(page, listing["name"], 36, 72, 523, 34, FOREST,
         font="Times-Roman")
    text(page, listing["area"], 36, 122, 330, 13, MUTED)
    text(page, f"EUR {listing['price']:,}", 391, 119, 168, 19, FOREST, True)
    picture = property_illustration(listing)
    Image(picture, size=(523, 270)).paint((36, H - 155 - 270, 523, 270), page)
    text(page, "Artist's illustration, not a photograph of an actual property.",
         36, 432, 523, 8, MUTED)

    for x, label, value in [(36, "FLOOR AREA", f"{listing['size']} m2"),
                            (217, "BEDROOMS", str(listing["beds"])),
                            (398, "BATHROOMS", str(listing["baths"]))]:
        block(page, x, 461, 161, 67, "E8E9DB")
        text(page, label, x + 13, 472, 135, 9, MUTED, True)
        text(page, value, x + 13, 493, 135, 19, FOREST, True)
    return page
```

### Step 4: Add the description and call to action

Add the features and nearby facilities beside each other to save space. Make the listing link clickable with ChunkWithURL so readers can visit a genuine listing page in a real deployment.

[`snippet_14_04.py`](snippet_14_04.py)

```python
def add_details(page, listing):
    text(page, "Inside the home", 36, 552, 307, 17, FOREST, True)
    text(page, listing["description"], 36, 580, 305, 11)
    for index, feature in enumerate(listing["features"]):
        block(page, 36, 654 + 20 * index, 5, 5, BRASS)
        text(page, feature, 49, 650 + 20 * index, 280, 10, INK)

    x = 363
    text(page, "Around the corner", x, 552, 196, 17, FOREST, True)
    text(page, "Example walking distances", x, 579, 196, 9, MUTED)
    for index, (place, distance) in enumerate(listing["nearby"]):
        y = 602 + index * 36
        block(page, x, y, 196, 28, "EFEBDD")
        text(page, place, x + 8, y + 7, 126, 10)
        text(page, distance, x + 138, y + 7, 50, 10, FOREST, True)

    block(page, 36, 728, 523, 73, FOREST)
    text(page, "Arrange a viewing", 49, 740, 320, 17, "FFFFFF", True)
    text(page, f"Listing reference: {listing['reference']}", 49, 770, 320, 10,
         "E3E9DF")
    link = ChunkWithURL(
        "VIEW SAMPLE LISTING", listing["url"],
        font="Helvetica-Bold", font_size=11,
        font_color=HexColor("F1D9B3"),
    )
    link.paint((402, H - 764 - 14, 155, 14), page)
    text(page, "Illustrative data only. The link is a demo address.",
         36, 812, 523, 9, MUTED)
```

### Step 5: Build the complete brochure

Create one page for each listing. Because the layout is reused, an updated list of homes can be turned into a consistent brochure by running exactly the same program.

[`snippet_14_05.py`](snippet_14_05.py)

```python
brochure = Document()
for listing in listings:
    page = property_page(listing)
    brochure.append_page(page)
    add_details(page, listing)

PDF.write(brochure, HERE / "output.pdf")
assert brochure.get_number_of_pages() == len(listings)
```

## Run the complete example

From this article’s directory, run:

```bash
python main.py
```

Open output.pdf. It contains two individual, full-page listings using one layout. Click the sample listing address to check link placement, then change one price or add another dictionary and run the program again.

## Take it further

Load property records from a CSV or database. Use your own licensed photographs, a real listing URL and verified walking distances. Add a front page with an overview of all available homes.

## Want to learn more?

If you want to learn more, check out the [borb examples](https://github.com/borb-pdf/borb_examples), the [borb source code](https://github.com/borb-pdf/borb), and the [other articles in this collection](../README.md).
