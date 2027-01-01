import json
from pathlib import Path

from PIL import Image as PILImage, ImageOps
from borb.pdf import (Document, FixedColumnWidthTable, HexColor, Image,
    Page, Paragraph, PDF, SingleColumnLayout, Table)

HERE = Path(__file__).resolve().parent
RECIPES = HERE / "recipes.json"
recipes = json.loads(RECIPES.read_text(encoding="utf-8"))
SERVINGS = 4

def recipe_photo(recipe):
    # Crop the supplied photograph to a common landscape format.
    path = HERE / "photos" / recipe["photo"]
    with PILImage.open(path) as original:
        picture = ImageOps.fit(original.convert("RGB"), (1000, 430))
    return Image(picture, size=(499, 215))

INK = HexColor("3C3A2D")
OLIVE = HexColor("52634E")
BRICK = HexColor("A44F3B")
GREEN = HexColor("E2E7D4")
CREAM = HexColor("FFF9ED")


def amount_for_servings(amount, base):
    return f"{amount * SERVINGS / base:g}"


def section_title(value):
    return Paragraph(value, font="Times-Bold", font_size=21, font_color=BRICK)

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
