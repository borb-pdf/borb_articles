report = Document()
page = Page()
report.append_page(page)

ink = HexColor("233C46")
muted = HexColor("526871")
teal = HexColor("174E67")
paper = HexColor("F4F7F7")
green = HexColor("1E7860")
orange = HexColor("AB492D")


def rectangle(x, y, w, h, color):
    Shape(
        coordinates=[(0, 0), (w, 0), (w, h), (0, h), (0, 0)],
        fill_color=color,
    ).paint((x, y, w, h), page)


def text(value, x, y, w, size=12, color=ink, bold=False):
    Chunk(
        value, font_size=size, font_color=color,
        font="Helvetica-Bold" if bold else "Helvetica",
    ).paint((x, y, w, size + 8), page)


rectangle(0, 0, 595, 842, paper)
rectangle(0, 701, 595, 141, teal)
text("NORTHLINE     /     DESIGN OPERATIONS", 42, 789, 515, 11, HexColor("C6E2E9"), True)
text("Brand health check", 42, 737, 515, 34, HexColor("FFFFFF"), True)
text("A four-document sample audit", 42, 712, 515, 12, HexColor("FFFFFF"))

passed = sum(not issues for _, issues in findings)
for x, number, label in [
    (42, len(findings), "FILES CHECKED"),
    (217, passed, "ON BRAND"),
    (392, len(findings) - passed, "NEED REVIEW"),
]:
    rectangle(x, 580, 161, 98, HexColor("FFFFFF"))
    text(str(number), x + 14, 622, 130, 35, teal, True)
    text(label, x + 14, 592, 145, 10, muted, True)
