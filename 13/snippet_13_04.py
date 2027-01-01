def money(value):
    return f"EUR {value:,}"


report = Document()
layout = new_layout(report)
page_heading(layout, "Procurement comparison", "BUYING BRIEF  /  IT EQUIPMENT  /  24 units")

# Highlight the winning supplier in a full-width panel.
recommendation = FixedColumnWidthTable(
    number_of_rows=4, number_of_columns=1,
    border_color=HexColor(TEAL), border_width_left=4,
    margin_top=18, margin_bottom=15,
)
for value, size, color, bold in [
    ("RECOMMENDED SUPPLIER", 10, TEAL, True),
    (winner["name"], 25, NAVY, True),
    (money(winner["total"]), 20, NAVY, True),
    (f"{winner['lead']} working days  |  {winner['warranty']} months warranty",
     11, GRAY, False),
]:
    recommendation.append_layout_element(Table.TableCell(
        paragraph(value, size, color, bold),
        background_color=HexColor(PALE),
        padding_left=14, padding_right=14,
        padding_top=5, padding_bottom=5,
        border_width_top=0, border_width_bottom=0,
        border_width_left=0, border_width_right=0,
    ))
layout.append_layout_element(recommendation)

layout.append_layout_element(paragraph("Purchase requirements", 17, NAVY, True))
limits = FixedColumnWidthTable(
    number_of_rows=2, number_of_columns=3, margin_bottom=18,
)
for values, size, color, bold in [
    (("Maximum budget", "Required delivery", "Minimum warranty"), 10, GRAY, False),
    ((money(budget), f"{deadline} days", f"{minimum_warranty} months"), 14, NAVY, True),
]:
    for value in values:
        limits.append_layout_element(Table.TableCell(
            paragraph(value, size, color, bold),
            background_color=HexColor("F2F5F7"),
            border_color=HexColor(WHITE),
            padding_left=8, padding_right=8,
            padding_top=5, padding_bottom=5,
        ))
layout.append_layout_element(limits)

layout.append_layout_element(paragraph(
    "Compare all received quotations", 17, NAVY, True,
))
comparison = FixedColumnWidthTable(
    number_of_rows=len(quotes) + 1, number_of_columns=5,
    column_widths=[3, 2, 1, 1, 3], margin_bottom=18,
)
for value in ("Supplier", "Landed cost", "Days", "Warranty", "Status"):
    comparison.append_layout_element(Table.TableCell(
        paragraph(value, 10, WHITE, True),
        background_color=HexColor(NAVY),
        padding_left=6, padding_right=6, padding_top=9, padding_bottom=9,
    ))
for index, quote in enumerate(quotes):
    background = PALE if quote is winner else ("F3F6F8" if index % 2 == 0 else WHITE)
    values = (f"{quote['name']}\n{quote['reference']}", money(quote["total"]),
              str(quote["lead"]), f"{quote['warranty']} mo", quote["status"])
    for value in values:
        comparison.append_layout_element(Table.TableCell(
            paragraph(value, 10, TEAL if quote is winner else INK, quote is winner),
            background_color=HexColor(background),
            padding_left=6, padding_right=6, padding_top=12, padding_bottom=12,
        ))
layout.append_layout_element(comparison.no_borders())
