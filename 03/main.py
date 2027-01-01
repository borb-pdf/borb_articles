import json
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
from borb.pdf import (
    Document, Page, PDF, Paragraph, HexColor, LayoutElement,
    SingleColumnLayout, FixedColumnWidthTable, Table, UsageStatistics,
)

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

INK = HexColor("153D35")
MUTED = HexColor("586C62")
ACCENT = HexColor("3B7A58")
LIGHT = HexColor("EAF4EA")
WHITE = HexColor("FFFFFF")

document = Document()
page = Page()
document.append_page(page)
layout = SingleColumnLayout(page, margin_top=40, margin_bottom=38,
                            margin_left=34, margin_right=34)
layout.append_layout_element(Paragraph(
    "STUDIO   /   FIELD & FORM", font="Helvetica-Bold", font_size=11,
    font_color=ACCENT, margin_bottom=5,
))
layout.append_layout_element(Paragraph(
    "Project quotation", font="Helvetica-Bold", font_size=32,
    font_color=INK, margin_top=5, margin_bottom=5,
))
layout.append_layout_element(Paragraph(
    f"{brief['reference']}   |   Prepared {brief['date']}",
    font_color=MUTED, margin_top=5, margin_bottom=18,
))

details = FixedColumnWidthTable(number_of_rows=3, number_of_columns=2,
                                background_color=LIGHT)
for label in ("PREPARED FOR", "PROJECT"):
    details.append_layout_element(Paragraph(
        label, font="Helvetica-Bold", font_size=10, font_color=ACCENT,
    ))
for value in (brief["client"], brief["project"]):
    details.append_layout_element(Paragraph(
        value, font="Helvetica-Bold", font_size=17, font_color=INK,
    ))
details.append_layout_element(Paragraph(brief["contact"], font_size=11, font_color=MUTED))
details.append_layout_element(Paragraph(f"Delivery: {brief['delivery']}", font_size=11, font_color=MUTED))
details.no_borders().set_padding_on_all_cells(5, 12, 12, 5)
layout.append_layout_element(details)

layout.append_layout_element(Paragraph(brief["summary"], font_color=INK))
layout.append_layout_element(Paragraph(
    "Scope and investment", font_size=18, font="Helvetica-Bold",
    font_color=INK, margin_bottom=5,
))

table = FixedColumnWidthTable(
    number_of_rows=len(lines) + 1, number_of_columns=4,
    column_widths=[6, 1, 2, 2], margin_top=5, margin_bottom=10,
)
for column, title in enumerate(("SERVICE", "QTY", "UNIT", "TOTAL")):
    table.append_layout_element(Table.TableCell(
        Paragraph(
            title, font_size=10, font="Helvetica-Bold", font_color=WHITE,
            horizontal_alignment=(LayoutElement.HorizontalAlignment.LEFT if column == 0
                                  else LayoutElement.HorizontalAlignment.RIGHT),
        ),
        background_color=INK,
    ))
for index, (name, quantity, unit, amount) in enumerate(lines):
    for column, value in enumerate((name, str(quantity), money(unit), money(amount))):
        table.append_layout_element(Table.TableCell(
            Paragraph(
                value, font_size=11, font_color=INK,
                horizontal_alignment=(LayoutElement.HorizontalAlignment.LEFT if column == 0
                                      else LayoutElement.HorizontalAlignment.RIGHT),
            ),
            background_color=LIGHT if index % 2 == 0 else HexColor("F8FAF7"),
        ))
table.no_borders().set_padding_on_all_cells(10, 8, 8, 10)
layout.append_layout_element(table)

totals = FixedColumnWidthTable(number_of_rows=3, number_of_columns=2,
                               column_widths=[3, 2], margin_top=10)
for label, amount in (("Subtotal", money(subtotal)),
                      (f"Discount ({brief['discount_percent']}%)", "-" + money(discount))):
    totals.append_layout_element(Paragraph(label, font_color=MUTED))
    totals.append_layout_element(Paragraph(
        amount, font_color=INK, horizontal_alignment=LayoutElement.HorizontalAlignment.RIGHT,
    ))
totals.append_layout_element(Table.TableCell(
    Paragraph("QUOTATION TOTAL", font="Helvetica-Bold", font_size=13,
              font_color=WHITE, vertical_alignment=LayoutElement.VerticalAlignment.MIDDLE),
    background_color=INK,
))
totals.append_layout_element(Table.TableCell(
    Paragraph(money(total), font="Helvetica-Bold", font_size=26, font_color=WHITE,
              horizontal_alignment=LayoutElement.HorizontalAlignment.RIGHT),
    background_color=INK,
))
totals.no_borders().set_padding_on_all_cells(8, 12, 12, 8)
layout.append_layout_element(totals)
layout.append_layout_element(Paragraph(
    "No tax included in this demonstration.", font_size=10, font_color=MUTED,
))
layout.append_layout_element(Paragraph(
    brief["next_step"], font_color=INK, border_color=ACCENT, border_width_top=1,
    padding_top=10,
))
output = HERE / "output.pdf"
PDF.write(what=document, where_to=output)
assert document.get_number_of_pages() == 1
print(f"Saved {brief['reference']}: {money(total)}")
