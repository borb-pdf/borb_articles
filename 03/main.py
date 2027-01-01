import json
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
from borb.pdf import Document, Page, PDF, Chunk, Paragraph, Shape, HexColor, UsageStatistics

UsageStatistics.opt_out()
HERE = Path(__file__).resolve().parent
brief = json.loads((HERE / "request.json").read_text(encoding="utf-8"))
catalog = json.loads((HERE / "catalog.json").read_text(encoding="utf-8"))

CENT = Decimal("0.01")

def money(value):
    return f"${value:,.2f}"

lines = []
for item in brief["services"]:
    entry = catalog[item["code"]]
    quantity = int(item["quantity"])
    unit_price = Decimal(entry["price"])
    if quantity <= 0 or unit_price < 0:
        raise ValueError("Invalid quantity or price")
    lines.append((entry["name"], quantity, unit_price, unit_price * quantity))
subtotal = sum((line[3] for line in lines), Decimal("0.00"))
rate = Decimal(brief["discount_percent"]) / 100
assert 0 <= rate <= 1
discount = (subtotal * rate).quantize(CENT, rounding=ROUND_HALF_UP)
total = subtotal - discount

INK, MUTED, ACCENT, LIGHT, PAPER = "153D35", "586C62", "3B7A58", "EAF4EA", "FBFBF5"
W, H = 595, 842

def box(page, x, top, width, height, color):
    Shape(
        coordinates=[(0, 0), (width, 0), (width, height), (0, height), (0, 0)],
        fill_color=HexColor(color), stroke_color=None,
    ).paint((x, H - top - height, width, height), page)


def label(page, value, x, top, width, size=11, color=INK, bold=False):
    text = Chunk(str(value), font="Helvetica-Bold" if bold else "Helvetica",
                 font_color=HexColor(color), font_size=size)
    text_width, text_height = text.get_size((width, 100))
    assert text_width <= width, f"Text too wide: {value}"
    text.paint((x, H - top - text_height, width, text_height), page)


def paragraph(page, value, x, top, width, size=11, color=INK):
    text = Paragraph(value, font_size=size, font_color=HexColor(color))
    _, height = text.get_size((width, 200))
    text.paint((x, H - top - height, width, height), page)
    return height

document = Document()
page = Page(width_in_points=W, height_in_points=H)
document.append_page(page)
box(page, 0, 0, W, H, PAPER)
box(page, 0, 0, W, 150, INK)
label(page, "STUDIO   /   FIELD & FORM", 34, 23, 527, 11, "B8DCB7", True)
label(page, "Project quotation", 34, 55, 527, 32, "FFFFFF", True)
label(page, f"{brief['reference']}   |   Prepared {brief['date']}", 34, 109, 527, 12, "FFFFFF")
label(page, "PREPARED FOR", 34, 173, 235, 10, ACCENT, True)
label(page, brief["client"], 34, 194, 245, 19, INK, True)
label(page, brief["contact"], 34, 221, 245, 11, MUTED)
label(page, "PROJECT", 310, 173, 250, 10, ACCENT, True)
paragraph(page, brief["project"], 310, 194, 250, 17, INK)

paragraph(page, brief["summary"], 34, 264, 527, 12, INK)
label(page, "Scope and investment", 34, 321, 527, 18, INK, True)
box(page, 34, 357, 527, 29, INK)
columns = [34 + 11, 328, 385, 484]
for x, heading, width in zip(columns, ["SERVICE", "QTY", "UNIT", "TOTAL"], [270, 50, 90, 70]):
    label(page, heading, x, 367, width, 9, "FFFFFF", True)
for i, (name, quantity, unit, amount) in enumerate(lines):
    top = 386 + i * 42
    if top + 42 > 565:
        raise ValueError("This single-page example allows at most four services")
    box(page, 34, top, 527, 41, LIGHT if i % 2 == 0 else "FFFFFF")
    for x, value, width in zip(columns, [name, str(quantity), money(unit), money(amount)], [270, 50, 90, 70]):
        label(page, value, x, top + 14, width, 11)

box(page, 34, 582, 527, 121, "FFFFFF")
label(page, "Subtotal", 309, 599, 165, 12, MUTED)
label(page, money(subtotal), 471, 599, 80, 12, INK)
label(page, f"Discount ({brief['discount_percent']}%)", 309, 623, 165, 12, MUTED)
label(page, "-" + money(discount), 471, 623, 80, 12, INK)
label(page, "QUOTATION TOTAL", 48, 651, 250, 11, ACCENT, True)
label(page, money(total), 309, 649, 240, 26, INK, True)
label(page, "No tax included in this demonstration.", 48, 682, 250, 9, MUTED)
label(page, f"Delivery window: {brief['delivery']}", 34, 735, 527, 12, INK, True)
paragraph(page, brief["next_step"], 34, 759, 527, 11, MUTED)
box(page, 34, 812, 527, 2, ACCENT)
output = HERE / "output.pdf"
PDF.write(what=document, where_to=output)
print(f"Saved {brief['reference']}: {money(total)}")
