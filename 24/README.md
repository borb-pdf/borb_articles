# ![borb logo](../logo/borb_square_64_64.png) article 24: A personal cookbook from structured recipes

**Difficulty:** Intermediate  
**Other libraries needed:** `Pillow`  
**Time to complete:** 30–40 minutes  
**What you will learn:** JSON data, recipe scaling, two-column layouts, food photography, reusable pages, batch PDF generation

## What we are going to build

A food blogger or a family cook might have dozens of recipes scattered through notes and spreadsheets. A personal cookbook is easier to share and print, but copying each recipe manually is slow and ingredient quantities can become inconsistent when the target number of servings changes.

We will keep the recipe descriptions, ingredient amounts and instructions in a simple file. A single setting changes the serving count, and Python recalculates the quantities before generating a cohesive recipe book with real food photographs from Unsplash.

## Preview

![Preview of the PDF created by the example](preview.png)

[Download the finished PDF](output.pdf).

## Before you start

Install borb using the [repository setup instructions](../README.md#get-started).

Install the extra libraries used in this example:

```bash
python -m pip install "Pillow"
```

The three supplied food photographs are serving inspiration rather than photographs of these exact sample recipes. They are credited under the [Unsplash License](https://unsplash.com/license):

- Pasta: [Elena Leya](https://unsplash.com/photos/a-plate-of-pasta-with-tomatoes-and-basil-usCnVPut-98).
- Chickpea bowl: [Gloria Liu](https://unsplash.com/photos/a-bowl-of-food-with-a-spoon-in-it-tjL5vFb12qE).
- Oats: [Eiliv Aceron](https://unsplash.com/photos/a-bowl-of-oatmeal-with-berries-on-top-5gTixp6KwtI).

The resized photographs are included in `photos` so you can run the program offline.

## Build the example step by step

The numbered snippets are consecutive parts of one program. You can paste them into one Python file in order, or run the included `main.py`, which contains all of them.

### Step 1: Store recipes in an editable file

Each entry in the supplied, editable JSON file includes a base number of servings, a preparation time, an ingredient list, numbered instructions and a photo filename with its credit. Read the file rather than hard-coding the meals.

The recipe dictionaries hold the ingredient quantities, their units and names, the instructions and photo information. `json.loads` reads them from the recipe file; the `SERVINGS` variable is the desired number of portions for every recipe. Keeping that value separate from the recipe data lets us scale the quantities without modifying the original recipes.

[`snippet_24_01.py`](snippet_24_01.py)

```python
import json
from pathlib import Path

from PIL import Image as PILImage, ImageOps
from borb.pdf import (Document, FixedColumnWidthTable, HexColor, Image,
    Page, Paragraph, PDF, SingleColumnLayout, Table)

HERE = Path(__file__).resolve().parent
RECIPES = HERE / "recipes.json"
recipes = json.loads(RECIPES.read_text(encoding="utf-8"))
SERVINGS = 4
```

### Step 2: Prepare the photographs

Use the included real food photographs from Unsplash. Pillow crops them to the same proportions without stretching the image. borb then places the picture in the flowing layout.

Pillow's `ImageOps.fit` crops a photograph to the exact target proportions, choosing an area that fills the banner without distortion. Converting to RGB gives borb a consistent type of color image. The resulting image is passed straight to `Image` with a proportional display size. The included photos are serving inspiration and their credits appear in the book; they are not claimed to depict the exact recipes.

[`snippet_24_02.py`](snippet_24_02.py)

```python
def recipe_photo(recipe):
    # Crop the supplied photograph to a common landscape format.
    path = HERE / "photos" / recipe["photo"]
    with PILImage.open(path) as original:
        picture = ImageOps.fit(original.convert("RGB"), (1000, 430))
    return Image(picture, size=(499, 215))
```

### Step 3: Set the style and scale quantities

Define the cookbook's visual palette and heading style. To scale an ingredient quantity, multiply it by the requested number of servings and divide by the original number of servings. The recipe time remains the original estimate, since cooking time does not necessarily scale with quantity.

For example, if a recipe serves two and we want four portions, the quantity is multiplied by four and divided by two. The `:g` format keeps the printed amount concise instead of showing unnecessary trailing zeros. The `section_title` helper returns a consistent serif Paragraph for subsection headings. These helpers separate numerical scaling and appearance from the longer page-building loop.

[`snippet_24_03.py`](snippet_24_03.py)

```python
INK = HexColor("3C3A2D")
OLIVE = HexColor("52634E")
BRICK = HexColor("A44F3B")
GREEN = HexColor("E2E7D4")
CREAM = HexColor("FFF9ED")


def amount_for_servings(amount, base):
    return f"{amount * SERVINGS / base:g}"


def section_title(value):
    return Paragraph(value, font="Times-Bold", font_size=21, font_color=BRICK)
```

### Step 4: Lay out each recipe and save

Use a single-column page layout for the title, photo and serving information. A two-column table places the ingredient list on the left and the instructions on the right, with a separate table inside each cell to let the lists have different lengths. Repeat this layout for each recipe and save.

For each recipe we create and append one Page, followed by its category, title, description and photo. The servings/time table puts two values beside each other.

The ingredients table uses one row per ingredient plus a heading; the quantity helper returns the scaled amount, and joining the nonempty parts produces a readable line even when a unit is blank. The method table numbers each instruction with `enumerate(..., 1)`.

The outside two-column table contains both entire lists, allowing them to have different lengths while maintaining a shared top edge. Adding the photo credit and saving after the loop preserves attribution and one recipe per page.

[`snippet_24_04.py`](snippet_24_04.py)

```python
cookbook = Document()
for number, recipe in enumerate(recipes, 1):
    page = Page()
    cookbook.append_page(page)
    layout = SingleColumnLayout(page, margin_top=36, margin_bottom=36,
                                margin_left=48, margin_right=48)
    layout.append_layout_element(Paragraph("TABLE & THYME  /  THE EVERYDAY COLLECTION",
        font_size=10, font="Helvetica-Bold", font_color=OLIVE, margin_bottom=8))
    layout.append_layout_element(Paragraph(recipe["category"], font_size=10,
        font="Helvetica-Bold", font_color=BRICK, margin_bottom=4))
    layout.append_layout_element(Paragraph(recipe["name"], font_size=30,
        font="Times-Roman", font_color=INK, margin_top=4, margin_bottom=5))
    layout.append_layout_element(Paragraph(recipe["description"], font_size=12,
        font_color=INK, margin_bottom=10))
    layout.append_layout_element(recipe_photo(recipe))
    layout.append_layout_element(Paragraph(
        f"Serving inspiration: {recipe['photographer']} / Unsplash",
        font_size=9, font_color=OLIVE, margin_top=4, margin_bottom=10))

    details = FixedColumnWidthTable(number_of_rows=1, number_of_columns=2,
                                   background_color=GREEN, margin_bottom=12)
    for value in (f"SERVES {SERVINGS}", f"TOTAL {recipe['minutes']} MIN"):
        details.append_layout_element(Paragraph(value, font_size=14,
            font="Helvetica-Bold", font_color=OLIVE))
    layout.append_layout_element(details.no_borders().set_padding_on_all_cells(8, 10, 10, 8))

    # Each side is its own table, so ingredients and steps can have different lengths.
    ingredients = FixedColumnWidthTable(len(recipe["ingredients"]) + 1, 1)
    ingredients.append_layout_element(section_title("Ingredients"))
    for quantity, unit, ingredient in recipe["ingredients"]:
        amount = amount_for_servings(quantity, recipe["base_servings"])
        ingredients.append_layout_element(Paragraph(" ".join(filter(None,
            (amount, unit, ingredient))), font_size=13, font_color=INK))
    ingredients.no_borders().set_padding_on_all_cells(7, 6, 6, 7)

    method = FixedColumnWidthTable(len(recipe["steps"]) + 1, 1)
    method.append_layout_element(section_title("Method"))
    for index, instruction in enumerate(recipe["steps"], 1):
        method.append_layout_element(Paragraph(f"{index}. {instruction}",
                                                font_size=13, font_color=INK))
    method.no_borders().set_padding_on_all_cells(7, 6, 6, 7)

    columns = FixedColumnWidthTable(1, 2, column_widths=[2, 3], margin_bottom=12)
    columns.append_layout_element(Table.TableCell(ingredients, background_color=CREAM,
        padding_left=4, padding_right=4, padding_top=4, padding_bottom=4))
    columns.append_layout_element(Table.TableCell(method, padding_left=8, padding_right=4,
        padding_top=4, padding_bottom=4))
    layout.append_layout_element(columns.no_borders())
    layout.append_layout_element(Paragraph(
        f"WEEKDAY RECIPES  /  DEMO COLLECTION  /  {number:02d}",
        font_size=9, font_color=OLIVE))

PDF.write(what=cookbook, where_to=HERE / "output.pdf")
assert cookbook.get_number_of_pages() == len(recipes)
print(f"Generated {len(recipes)} recipes for {SERVINGS} servings each.")
```

## Run the complete example

From this article’s directory, run:

```bash
python main.py
```

Open `output.pdf` to see three photographed recipes, all scaled to four servings. Change `SERVINGS` in the first snippet or `main.py` to see the amounts change. Edit `recipes.json` to add or change a dish; the script preserves that input file. Adjust the page layout for longer recipes and check the final document before printing.

## Take it further

Choose recipes by a dietary preference or category, calculate a consolidated shopping list, and generate a custom weekly meal booklet.

## Want to learn more?

If you want to learn more, check out the [borb examples](https://github.com/borb-pdf/borb_examples), the [borb source code](https://github.com/borb-pdf/borb), and the [other articles in this collection](../README.md).
