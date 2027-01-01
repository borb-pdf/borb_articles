page = new_page(1, "Inventory overview", "One source of truth for today's dispatch")
for i, (label, amount, shade) in enumerate([
    ("UNITS AVAILABLE", available, TEAL),
    ("ORDERED UNITS", requested, INK),
    ("READY TO PICK", pickable, TEAL),
]):
    x = 40 + i * 174
    rect(page, x, 140, 166, 90, PALE)
    text(page, label, x + 12, 154, 145, 9, TEAL, True)
    text(page, amount, x + 12, 176, 140, 31, shade, True)

text(page, "Stock by shelf location", 40, 258, 515, 20, INK, True)
columns = [52, 124, 234, 376, 445, 500]
labels = ["SHELF", "SKU", "PRODUCT", "STOCK", "NEED", "PICK"]
rect(page, 40, 296, 515, 34, INK)
for x, label in zip(columns, labels):
    text(page, label, x, 306, 130, 9, WHITE, True)

for i, item in enumerate(route):
    y = 330 + i * 35
    rect(page, 40, y, 515, 35, LIGHT if i % 2 == 0 else WHITE)
    values = [item["location"], item["sku"], item["product"],
              item["available"], item["requested"], item["pick"]]
    for j, (x, value) in enumerate(zip(columns, values)):
        alert = j == 5 and item["shortage"] > 0
        text(page, value, x, y + 10, 145, 10, AMBER if alert else INK, alert)

rect(page, 40, 640, 515, 82, "FFF0DE" if shortage else PALE)
text(page, f"{shortage} unit(s) require follow-up", 56, 655, 480, 17,
     AMBER if shortage else TEAL, True)
text(page, "Shortages are excluded from the picking quantity.", 56, 687, 480, 11)
text(page, "Use page 2 for the picking route and page 3 for shelf labels.", 40, 751, 515)
