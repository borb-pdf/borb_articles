width, height = 595, 842
document = Document()
page = Page(width_in_points=width, height_in_points=height)
document.append_page(page)

ink = HexColor("202C35")
muted = HexColor("53666B")
cream = HexColor("FFF9ED")
yellow = HexColor("E6B625")
navy = HexColor("223744")


def rectangle(x, y, w, h, color):
    Shape(
        coordinates=[(0, 0), (w, 0), (w, h), (0, h), (0, 0)],
        fill_color=color,
    ).paint((x, y, w, h), page)


def text(value, x, y, w, size=12, color=ink, font="Helvetica"):
    Chunk(value, font=font, font_size=size, font_color=color).paint(
        (x, y, w, size + 8), page
    )


rectangle(0, 0, width, height, cream)
rectangle(0, 824, width, 18, navy)
text("THE DESIGN CABINET", 40, 780, 400, 12, muted, "Helvetica-Bold")
text("EXHIBIT  " + exhibit["number"], 427, 780, 130, 9, muted)
text(exhibit["name"], 40, 727, 515, 38, ink, "Times-Bold")
text(exhibit["collection"].upper(), 40, 701, 515, 11, muted)
