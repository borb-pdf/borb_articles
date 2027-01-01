import json
from pathlib import Path

from PIL import Image as PILImage, ImageDraw
from borb.pdf import Chunk, Document, HexColor, Image, Page, Paragraph, PDF, Shape

HERE = Path(__file__).resolve().parent
RECIPES = HERE / "recipes.json"
samples = [
    {"name": "Lemon garden pasta", "category": "DINNER", "minutes": 25, "base_servings": 2, "art": "pasta",
     "description": "A bright, simple pasta tossed with cherry tomatoes, lemon and fresh basil.",
     "ingredients": [[180, "g", "short pasta"], [200, "g", "cherry tomatoes"], [2, "tbsp", "olive oil"], [1, "", "lemon"], [10, "g", "fresh basil"], [0.25, "tsp", "salt"]],
     "steps": ["Cook the pasta as directed on the packet. Reserve a little cooking water before draining.", "Halve the tomatoes and toss them in a bowl with the oil, lemon juice and salt.", "Add the cooked pasta and a splash of reserved cooking water. Stir in the torn basil and serve."]},
    {"name": "Crunchy chickpea bowl", "category": "LUNCH", "minutes": 15, "base_servings": 2, "art": "bowl",
     "description": "A quick colourful bowl with chickpeas, crunchy vegetables and a lemon dressing.",
     "ingredients": [[240, "g", "canned chickpeas, drained"], [150, "g", "cucumber"], [120, "g", "cherry tomatoes"], [1, "", "carrot"], [2, "tbsp", "olive oil"], [1, "", "lemon"]],
     "steps": ["Rinse and drain the chickpeas. Dice the cucumber and halve the tomatoes.", "Peel and grate the carrot. Divide the vegetables and chickpeas between your bowls.", "Whisk the oil with the lemon juice. Drizzle over the bowls and serve."]},
    {"name": "Berry oat breakfast", "category": "BREAKFAST", "minutes": 10, "base_servings": 2, "art": "oats",
     "description": "Creamy stovetop oats finished with blueberries, strawberries and a little maple syrup.",
     "ingredients": [[100, "g", "rolled oats"], [400, "ml", "oat milk"], [100, "g", "blueberries"], [100, "g", "strawberries"], [2, "tsp", "maple syrup"]],
     "steps": ["Place the oats and oat milk in a pan and bring to a gentle simmer.", "Stir for approximately five minutes, or until the oats are soft and creamy.", "Divide the oats between your bowls. Add the washed fruit and a drizzle of maple syrup."]},
]
if not RECIPES.exists():
    RECIPES.write_text(json.dumps(samples, indent=2), encoding="utf-8")
recipes = json.loads(RECIPES.read_text(encoding="utf-8"))
SERVINGS = 4

import math
import random


def illustrate(kind):
    # Flat, original food illustrations suitable for a recipe book.
    rng = random.Random(12 + len(kind))
    image = PILImage.new("RGB", (1000, 410), "#C5CCB0")
    draw = ImageDraw.Draw(image)
    for y in range(0, 410, 28):
        draw.line((0, y, 1000, y), fill="#B8C0A2", width=2)
    draw.ellipse((358, 36, 684, 382), fill="#9DA588")
    draw.ellipse((334, 19, 666, 351), fill="#FCF5E9", outline="#D6C9A6", width=4)
    draw.ellipse((363, 48, 637, 322), fill="#F0E7D7", outline="#D4BD91", width=3)
    if kind == "oats":
        draw.ellipse((378, 63, 622, 307), fill="#E7D1A5")
    for _ in range(90):
        angle = rng.uniform(0, 2 * math.pi)
        radius = 111 * math.sqrt(rng.random())
        x, y = 500 + radius * math.cos(angle), 185 + radius * math.sin(angle)
        if kind == "pasta":
            c = rng.choice(["#E7B758", "#F4CF79", "#DCA443", "#FBE199"])
            if rng.random() < 0.18:
                c = "#C84639"
            draw.rounded_rectangle((x-11, y-7, x+12, y+7), radius=5, fill=c)
            if c != "#C84639":
                draw.line((x-7, y-3, x+8, y-3), fill="#C79541", width=2)
        elif kind == "bowl":
            c = rng.choice(["#D9B875", "#EFCE8D", "#5A9162", "#B6CF83", "#D35A3D", "#E5994B"])
            draw.ellipse((x-11, y-11, x+11, y+11), fill=c)
        else:
            if rng.random() < .32:
                c = rng.choice(["#3D567F", "#4E6190", "#B8484C", "#E56967"])
                draw.ellipse((x-9, y-9, x+9, y+9), fill=c)
                draw.ellipse((x-3, y-5, x+1, y-1), fill="#E8B7AD")
            else:
                draw.ellipse((x-8, y-3, x+8, y+3), fill="#D3B690")
    if kind != "oats":
        for x, y in [(450, 160), (548, 218), (510, 99)]:
            draw.ellipse((x-13, y-27, x+12, y+15), fill="#437E4B")
            draw.line((x, y-19, x, y+13), fill="#77A267", width=2)
    # Simple cutlery and napkin frame the dish.
    draw.rounded_rectangle((95, 92, 250, 316), radius=12, fill="#E6D7BC")
    draw.line((171, 106, 171, 296), fill="#A89472", width=4)
    draw.rounded_rectangle((765, 100, 782, 318), radius=7, fill="#E4DDCE")
    for x in (751, 763, 775, 787):
        draw.line((x, 65, x, 114), fill="#E4DDCE", width=7)
    return image

INK = HexColor("3C3A2D")
CREAM = HexColor("FFF9ED")
OLIVE = HexColor("52634E")
BRICK = HexColor("A44F3B")
GREEN = HexColor("E2E7D4")


def rect(page, x, top, width, height, color):
    Shape([(0, 0), (width, 0), (width, height), (0, height), (0, 0)],
          fill_color=color, stroke_color=None).paint((x, 842-top-height, width, height), page)


def text(page, value, x, top, width, size=11, color=INK, font="Helvetica"):
    Chunk(str(value), font_size=size, font_color=color, font=font).paint((x, 842-top-size, width, size), page)


def prose(page, value, x, top, width, height, size=12):
    Paragraph(value, font_size=size, font_color=INK).paint((x, 842-top-height, width, height), page)


def amount_for_servings(amount, base):
    return f"{amount * SERVINGS / base:g}"

cookbook = Document()
for number, recipe in enumerate(recipes, 1):
    page = Page()
    cookbook.append_page(page)
    rect(page, 0, 0, 595, 842, CREAM)
    text(page, "TABLE & THYME   /   THE EVERYDAY COLLECTION", 48, 28, 499, 10, OLIVE, "Helvetica-Bold")
    text(page, recipe["category"], 48, 52, 499, 10, BRICK, "Helvetica-Bold")
    text(page, recipe["name"], 48, 75, 499, 30, INK, "Times-Roman")
    prose(page, recipe["description"], 48, 115, 499, 35)
    Image(illustrate(recipe["art"]), size=(499, 205)).paint((48, 842-365, 499, 205), page)
    rect(page, 48, 378, 499, 45, GREEN)
    text(page, f"SERVES  {SERVINGS}", 60, 393, 225, 15, OLIVE, "Helvetica-Bold")
    text(page, f"TOTAL  {recipe['minutes']} MIN", 326, 393, 207, 15, OLIVE, "Helvetica-Bold")
    text(page, "Ingredients", 48, 446, 195, 21, BRICK, "Times-Bold")
    text(page, "Method", 276, 446, 270, 21, BRICK, "Times-Bold")
    rect(page, 252, 479, 1, 295, HexColor("D6CEB6"))
    for index, (quantity, unit, ingredient) in enumerate(recipe["ingredients"]):
        amount = amount_for_servings(quantity, recipe["base_servings"])
        prose(page, f"{amount} {unit} {ingredient}".replace("  ", " "), 48, 482 + 39 * index, 195, 37, 12)
    y = 482
    for index, instruction in enumerate(recipe["steps"], 1):
        text(page, f"{index:02d}", 276, y, 27, 12, OLIVE, "Helvetica-Bold")
        prose(page, instruction, 312, y, 235, 86, 12)
        y += 88
    text(page, "WEEKDAY RECIPES  /  FICTIONAL DEMO COLLECTION", 48, 812, 450, 9, OLIVE)
    text(page, f"{number:02d}", 522, 812, 28, 9, OLIVE)
PDF.write(what=cookbook, where_to=HERE / "output.pdf")
print(f"Generated {len(recipes)} recipes for {SERVINGS} servings each.")
