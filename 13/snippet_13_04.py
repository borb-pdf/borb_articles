def money(value):
    return f"EUR {value:,}"


report = Document()
page = Page(width_in_points=W, height_in_points=H)
report.append_page(page)
page_heading(page, "Procurement comparison", "BUYING BRIEF  /  IT EQUIPMENT  /  24 units")

# Make the recommendation readable before showing all the details.
block(page, 36, 141, 523, 131, PALE)
block(page, 36, 141, 5, 131, TEAL)
text(page, "RECOMMENDED SUPPLIER", 56, 156, 479, 10, TEAL, True)
text(page, winner["name"], 56, 176, 479, 25, NAVY, True)
text(page, money(winner["total"]), 56, 211, 210, 19, NAVY, True)
text(page, f"{winner['lead']} working days  |  {winner['warranty']} months warranty",
     56, 240, 475, 11, GRAY)

text(page, "Purchase requirements", 36, 297, 523, 17, NAVY, True)
for x, label, value in [(36, "Maximum budget", money(budget)),
                        (218, "Required delivery", f"{deadline} days"),
                        (400, "Minimum warranty", f"{minimum_warranty} months")]:
    block(page, x, 326, 159, 57, "F2F5F7")
    text(page, label, x + 10, 334, 139, 10, GRAY)
    text(page, value, x + 10, 351, 139, 14, NAVY, True)

text(page, "Compare all received quotations", 36, 404, 523, 17, NAVY, True)
headers = ("Supplier", "Landed cost", "Days", "Warranty", "Status")
xs = (46, 221, 316, 368, 434)
widths = (165, 85, 42, 60, 113)
block(page, 36, 435, 523, 34, NAVY)
for x, label, width in zip(xs, headers, widths):
    text(page, label, x, 445, width, 10, WHITE, True)

for index, quote in enumerate(quotes):
    top = 469 + index * 52
    background = PALE if quote is winner else ("F3F6F8" if index % 2 == 0 else WHITE)
    block(page, 36, top, 523, 52, background)
    values = (quote["name"], money(quote["total"]), str(quote["lead"]),
              f"{quote['warranty']} mo", quote["status"])
    for x, value, width in zip(xs, values, widths):
        text(page, value, x, top + 8, width, 10,
             TEAL if quote is winner else INK, quote is winner)
    text(page, quote["reference"], xs[0], top + 27, widths[0], 9, GRAY)
