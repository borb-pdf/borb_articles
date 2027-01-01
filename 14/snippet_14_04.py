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
