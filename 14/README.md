# ![borb logo](../logo/borb_square_64_64.png) article 14: Turn property listings into ready-to-share brochures

**Difficulty:** Intermediate  
**Other libraries needed:** `Pillow`  
**Time to complete:** 25–35 minutes  
**What you will learn:** property listings, reusable layouts, photographs, data-driven pages, clickable links, batch generation

## What we are going to build

A real estate team updates property prices, sizes and descriptions every week. Instead of laying out each brochure again in a design tool, store the information in a consistent format and let a Python program turn it into a polished page. Each property receives a full-page listing with a photograph, a price, key facts, nearby facilities and a clickable call to action. All properties, prices, distances and links are fictional; the photos are illustrative stock images, not the actual listed properties.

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

The two stock photos are included in the photos directory and reused offline. Photo credits: [Bohdan Stocek on Unsplash](https://unsplash.com/photos/a-large-brick-house-with-a-green-lawn-in-front-of-it-J_pSdNTqncI) (linden.jpg) and [Roger Starnes Sr on Unsplash](https://unsplash.com/photos/a-large-suburban-house-with-a-green-lawn-E4oSaNDs0VE) (alder.jpg). Both are available under the [Unsplash License](https://unsplash.com/license); resized and cropped for this tutorial. The example links use example.org and are not real listings or booking pages.

## Build the example step by step

The numbered snippets are consecutive parts of one program. You can paste them into one Python file in order, or run the included `main.py`, which contains all of them.

### Step 1: Describe each property with data

Use a list of dictionaries to record the important details of each property. Separating the details from the page design makes it easy to add another home or update a price without changing the layout.

Each dictionary supplies the fact list, descriptive details, nearby amenities, photo path, credit and link for one property. The page-building functions receive this dictionary, so they do not have to know which particular home they are describing. The names, pricing and features are fictional; the photos are real examples and must not be interpreted as proof of the listed details.

[`snippet_14_01.py`](snippet_14_01.py)

```python
from pathlib import Path

from borb.pdf import (
    ChunkWithURL, Document, FixedColumnWidthTable, HexColor, Image,
    LayoutElement, Page, Paragraph, PDF, SingleColumnLayout, Table,
)

HERE = Path(__file__).resolve().parent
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
        "photo": "linden.jpg",
        "photographer": "Bohdan Stocek",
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
        "photo": "alder.jpg",
        "photographer": "Roger Starnes Sr",
        "url": "https://example.org/properties/HL-022",
    },
]
CREAM = "F8F5EC"
FOREST = "24413C"
INK = "2E403D"
MUTED = "62736B"
```

### Step 2: Load the property photographs

Each property record identifies a local image file and its photographer. Use borb’s Image element to display the photograph at the same size on each page. The two example photos are bundled under the Unsplash License so that this program can run offline.

`property_photo` combines the article folder with the filename in the current record and returns a borb Image. The included images were prepared to match the rectangular display area. The separate `paragraph` helper returns a Paragraph using the common font palette while forwarding optional settings through `**style`. Neither function draws at a hard-coded position; both return elements that our page layout or tables can arrange.

[`snippet_14_02.py`](snippet_14_02.py)

```python
# The included Unsplash photographs have matching proportions, so they can
# share the same image size without stretching or drawing new artwork.
def property_photo(listing):
    return Image(HERE / "photos" / listing["photo"], size=(523, 270),
                 margin_top=10, margin_bottom=4)


def paragraph(value, size=12, color=INK, bold=False, **style):
    return Paragraph(
        str(value), font_size=size, font_color=HexColor(color),
        font="Helvetica-Bold" if bold else "Helvetica", **style,
    )
```

### Step 3: Build a reusable page design

Use SingleColumnLayout to add the brand, property name and photograph in order. A borderless two-column table lines up the location and price, and a three-column table displays the key facts. Padding and margins control spacing without calculating page coordinates.

The function creates a fresh Page inside the supplied document and returns its layout after adding the most important facts. It appends the photograph as a single element under the title. In the two-column location-and-price table, right text alignment draws the price toward the right edge; the facts table has one row of labels and one row of values. This makes the bedroom, bathroom and size values line up automatically. If you change a font or fact, the layout recalculates the row size.

[`snippet_14_03.py`](snippet_14_03.py)

```python
def property_page(document, listing):
    page = Page()
    document.append_page(page)
    layout = SingleColumnLayout(
        page, margin_left=36, margin_right=36,
        margin_top=30, margin_bottom=30,
    )
    layout.append_layout_element(paragraph(
        "H A R B O R   &   L I N D E N  /  FICTIONAL LISTING", 10, FOREST, True,
        border_color=HexColor(FOREST), border_width_top=3, padding_top=10,
        margin_bottom=8,
    ))
    layout.append_layout_element(Paragraph(
        listing["name"], font="Times-Roman", font_size=34,
        font_color=HexColor(FOREST), margin_top=8, margin_bottom=4,
    ))
    location_and_price = FixedColumnWidthTable(
        number_of_rows=1, number_of_columns=2, column_widths=[3, 2],
        margin_top=4, margin_bottom=10,
    )
    location_and_price.append_layout_element(paragraph(listing["area"], 13, MUTED))
    location_and_price.append_layout_element(paragraph(
        f"EUR {listing['price']:,}", 20, FOREST, True,
        horizontal_alignment=LayoutElement.HorizontalAlignment.RIGHT,
        text_alignment=LayoutElement.TextAlignment.RIGHT,
    ))
    layout.append_layout_element(location_and_price.no_borders())
    layout.append_layout_element(property_photo(listing))
    layout.append_layout_element(paragraph(
        f"Illustrative stock photo by {listing['photographer']} on Unsplash; not this listing.",
        8, MUTED, margin_top=4, margin_bottom=8,
    ))

    # Each fact has a label above its value.
    facts = FixedColumnWidthTable(
        number_of_rows=2, number_of_columns=3, margin_top=8, margin_bottom=14,
    )
    for values, size, color in [
        (("FLOOR AREA", "BEDROOMS", "BATHROOMS"), 9, MUTED),
        ((f"{listing['size']} m2", listing["beds"], listing["baths"]), 19, FOREST),
    ]:
        for value in values:
            facts.append_layout_element(Table.TableCell(
                paragraph(value, size, color, True),
                background_color=HexColor("E8E9DB"),
                border_color=HexColor("FFFFFF"),
                padding_left=10, padding_right=10,
                padding_top=5, padding_bottom=5,
            ))
    layout.append_layout_element(facts)
    return layout
```

### Step 4: Add the description and call to action

Place the description and nearby facilities in two columns using a table. Add a colored panel with a clickable listing link using ChunkWithURL, so readers can visit a genuine listing page in a real deployment.

The features are a one-column list, while the nearby places need two columns for name and distance. Their tables sit side by side in an outer table, so the two sections can contain different numbers of rows. Spanning cells make the section headings and call-to-action panel stay together. The `ChunkWithURL` displays readable text and opens the URL associated with that property; the links here are illustrative, so use verified listing URLs if you adapt it.

[`snippet_14_04.py`](snippet_14_04.py)

```python
def add_details(layout, listing):
    # The description and nearby facilities sit in two columns.
    description = FixedColumnWidthTable(
        number_of_rows=2 + len(listing["features"]), number_of_columns=1,
    )
    description.append_layout_element(Table.TableCell(
        paragraph("Inside the home", 17, FOREST, True), padding_top=4, padding_bottom=4,
    ))
    description.append_layout_element(Table.TableCell(
        paragraph(listing["description"], 11), padding_bottom=4, padding_top=4,
    ))
    for feature in listing["features"]:
        description.append_layout_element(Table.TableCell(
            paragraph(f"- {feature}", 11), padding_top=3, padding_bottom=3,
        ))

    nearby = FixedColumnWidthTable(
        number_of_rows=len(listing["nearby"]) + 2,
        number_of_columns=2, column_widths=[3, 1],
    )
    nearby.append_layout_element(Table.TableCell(
        paragraph("Around the corner", 17, FOREST, True),
        column_span=2, padding_top=4, padding_bottom=4,
    ))
    nearby.append_layout_element(Table.TableCell(
        paragraph("Example walking distances", 9, MUTED), column_span=2,
        padding_top=6, padding_bottom=6,
    ))
    for place, distance in listing["nearby"]:
        for value in (place, distance):
            nearby.append_layout_element(Table.TableCell(
                paragraph(value, 10),
                background_color=HexColor(CREAM),
                padding_left=5, padding_right=5, padding_top=7, padding_bottom=7,
            ))

    details = FixedColumnWidthTable(
        number_of_rows=1, number_of_columns=2, column_widths=[3, 2],
        margin_bottom=14,
    )
    details.append_layout_element(Table.TableCell(
        description.no_borders(), padding_right=12,
    ))
    details.append_layout_element(Table.TableCell(nearby.no_borders()))
    layout.append_layout_element(details.no_borders())

    viewing = FixedColumnWidthTable(
        number_of_rows=2, number_of_columns=2, column_widths=[3, 2],
    )
    for value, size, bold in [
        ("Arrange a viewing", 17, True),
        (f"Listing reference: {listing['reference']}", 10, False),
    ]:
        text = Table.TableCell(
            paragraph(value, size, "FFFFFF", bold),
            background_color=HexColor(FOREST), padding_left=12, padding_right=12,
            padding_top=7, padding_bottom=7,
        )
        viewing.append_layout_element(text)
        if bold:
            viewing.append_layout_element(Table.TableCell(
                ChunkWithURL(
                    "VIEW SAMPLE LISTING", listing["url"],
                    font="Helvetica-Bold", font_size=11,
                    font_color=HexColor("F1D9B3"),
                    vertical_alignment=LayoutElement.VerticalAlignment.MIDDLE,
                ),
                row_span=2, background_color=HexColor(FOREST),
                padding_top=10, padding_bottom=10,
                padding_left=12, padding_right=12,
            ))
    layout.append_layout_element(viewing.no_borders())
    layout.append_layout_element(paragraph(
        "Illustrative data only. The link is a demo address.", 9, MUTED,
    ))
```

### Step 5: Build the complete brochure

Create one page for each listing. Because the layout is reused, an updated list of homes can be turned into a consistent brochure by running exactly the same program.

`property_page` creates and returns a layout with the shared heading and facts, and `add_details` continues on that exact layout. The outer loop repeats those two steps for every listing, saving once after all pages are ready. The page-count assertion tests the assumption that each record fits on one page. If you supply much longer descriptions or new photos, regenerate the PDF and inspect the pages before sharing.

[`snippet_14_05.py`](snippet_14_05.py)

```python
brochure = Document()
for listing in listings:
    layout = property_page(brochure, listing)
    add_details(layout, listing)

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
