def block(page, x, top, width, height, color):
    Shape(
        coordinates=[(0, 0), (width, 0), (width, height),
                     (0, height), (0, 0)],
        fill_color=HexColor(color),
        stroke_color=None,
    ).paint((x, H - top - height, width, height), page)


def text(page, value, x, top, width, size=12, color=INK, bold=False,
         font=None):
    paragraph = Paragraph(
        value, font_size=size, font_color=HexColor(color),
        font=font or ("Helvetica-Bold" if bold else "Helvetica"),
        multiplied_leading=1.35,
    )
    _, height = paragraph.get_size((width, 500))
    paragraph.paint((x, H - top - height, width, height), page)


def property_page(listing):
    page = Page(width_in_points=W, height_in_points=H)
    block(page, 0, 0, W, H, CREAM)
    block(page, 0, 0, W, 9, FOREST)
    text(page, "H A R B O R   &   L I N D E N", 36, 27, 523, 10, FOREST, True)
    text(page, "HOMES  /  FICTIONAL LISTING", 36, 47, 523, 9, MUTED)
    text(page, listing["name"], 36, 72, 523, 34, FOREST,
         font="Times-Roman")
    text(page, listing["area"], 36, 122, 330, 13, MUTED)
    text(page, f"EUR {listing['price']:,}", 391, 119, 168, 19, FOREST, True)
    picture = property_illustration(listing)
    Image(picture, size=(523, 270)).paint((36, H - 155 - 270, 523, 270), page)
    text(page, "Artist's illustration, not a photograph of an actual property.",
         36, 432, 523, 8, MUTED)

    for x, label, value in [(36, "FLOOR AREA", f"{listing['size']} m2"),
                            (217, "BEDROOMS", str(listing["beds"])),
                            (398, "BATHROOMS", str(listing["baths"]))]:
        block(page, x, 461, 161, 67, "E8E9DB")
        text(page, label, x + 13, 472, 135, 9, MUTED, True)
        text(page, value, x + 13, 493, 135, 19, FOREST, True)
    return page
