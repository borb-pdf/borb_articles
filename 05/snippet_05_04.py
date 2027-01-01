page = new_page(2, "Picking route", "Walk the shelves in order; record shortages before dispatch")
rect(page, 40, 140, 515, 50, PALE)
text(page, f"READY TO PICK  /  {pickable} units across {sum(i['pick'] > 0 for i in rows)} shelves",
     54, 154, 480, 14, TEAL, True)

for i, item in enumerate(route):
    y = 213 + i * 65
    rect(page, 40, y, 515, 57, LIGHT)
    rect(page, 54, y + 15, 20, 20, INK)
    rect(page, 56, y + 17, 16, 16, WHITE)
    text(page, item["location"], 90, y + 9, 80, 14, INK, True)
    text(page, f'{item["sku"]}  /  {item["product"]}', 90, y + 30, 275, 10)
    text(page, str(item["pick"]), 392, y + 7, 62, 23, TEAL, True)
    text(page, "TO PICK", 391, y + 33, 75, 8, TEAL)
    if item["shortage"]:
        text(page, f'SHORT {item["shortage"]}', 475, y + 19, 75, 9, AMBER, True)
text(page, "Checked by: _______________________  Time: __________", 40, 754, 515)
