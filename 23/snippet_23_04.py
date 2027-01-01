portfolio = Document()
for number, item in enumerate(items, 1):
    page = Page()
    portfolio.append_page(page)
    rect(page, 0, 0, 595, 842, PAPER)
    text(page, "SOLSTICE  /  VISUAL STUDIES", 35, 10, ACCENT, "Helvetica-Bold")
    text(page, "Light & landscape", 59, 34, INK, "Times-Roman")
    text(page, "Selected work  |  Original synthetic landscape artwork", 104, 10, MUTED)
    # The picture has a fixed area but never gets stretched.
    photo(page, item, 48, 132, 499, 325)
    text(page, f"STUDY {number:02d}", 481, 10, ACCENT, "Helvetica-Bold")
    text(page, item["title"], 505, 26, INK, "Times-Roman")
    text(page, item["location"], 543, 11, MUTED)
    Paragraph(item["caption"], font_color=INK, font_size=14).paint((48, 842-640, 499, 73), page)
    rect(page, 48, 662, 499, 1, HexColor("C9BDA9"))
    # A contact strip links the collection visually.
    for index, other in enumerate(items[:3]):
        photo(page, other, 48 + index * 169, 679, 157, 89)
    text(page, "PORTFOLIO COLLECTION", 806, 9, MUTED, "Helvetica-Bold")
    text(page, f"{number:02d} / {len(items):02d}", 806, 9, MUTED, x=500, width=48)
PDF.write(what=portfolio, where_to=HERE / "output.pdf")
print(f"Built a {len(items)}-page portfolio from {manifest.name}.")
