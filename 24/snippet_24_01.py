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
