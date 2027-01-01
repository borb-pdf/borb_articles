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
