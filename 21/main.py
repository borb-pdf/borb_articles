from pathlib import Path

from borb.pdf import (Chunk, Document, FixedColumnWidthTable, HexColor,
    MapOfTheContiguousUnitedStatesOfAmerica, Page, Paragraph, PDF,
    ProgressBar, SingleColumnLayout, Space, Table)

HERE = Path(__file__).resolve().parent
# Fictional quarterly sales, in thousands of US dollars.
sales = {
    "California": (142, 175),
    "Texas": (97, 112),
    "New York": (66, 94),
    "Illinois": (83, 80),
    "Washington": (48, 71),
    "Florida": (35, 44),
    "Colorado": (24, 31),
    "Georgia": (16, 20),
}
previous_total = sum(previous for previous, current in sales.values())
current_total = sum(current for previous, current in sales.values())
growth = 100 * (current_total / previous_total - 1)
ranked = sorted(sales, key=lambda state: sales[state][1], reverse=True)

NAVY = HexColor("17324A")
TEAL = HexColor("087E8B")
PALE = HexColor("EAF2F4")
MUTED = HexColor("556C79")
WHITE = HexColor("FFFFFF")

# Use identical fixed thresholds across reporting periods.
bands = [
    (0, HexColor("C9E6E5"), "Below 40"),
    (40, HexColor("83C6C9"), "40 to 79"),
    (80, HexColor("3B9EA6"), "80 to 119"),
    (120, HexColor("086573"), "120 and above"),
]
region_map = MapOfTheContiguousUnitedStatesOfAmerica(fill_color=HexColor("E7EAEC"), stroke_color=WHITE, line_width=0.5)
for state, (_, current) in sales.items():
    current_band = max((band for band in bands if current >= band[0]), key=lambda band: band[0])
    region_map.set_fill_color(current_band[1], state)
region_map = region_map.scale_to_fit((460, 227))

document = Document()
page = Page()
document.append_page(page)
layout = SingleColumnLayout(page, margin_top=36, margin_bottom=36,
                            margin_left=48, margin_right=48)
layout.append_layout_element(Paragraph("FIELDNOTES / COMMERCIAL INTELLIGENCE",
    font_size=10, font="Helvetica-Bold", font_color=TEAL, margin_bottom=6))
layout.append_layout_element(Paragraph("US sales pulse", font_size=30,
    font="Helvetica-Bold", font_color=NAVY, margin_top=5, margin_bottom=5))
layout.append_layout_element(Paragraph("Q2 2026  |  Fictional sales dataset",
    font_color=MUTED, font_size=11, margin_bottom=16))

metrics = FixedColumnWidthTable(number_of_rows=2, number_of_columns=3,
                                margin_bottom=18)
for label in ("REVENUE", "QUARTERLY CHANGE", "STATES TRACKED"):
    metrics.append_layout_element(Table.TableCell(
        Paragraph(label, font="Helvetica-Bold", font_size=9, font_color=MUTED),
        background_color=PALE, padding_left=10, padding_top=5, padding_bottom=5,
        border_color=WHITE))
for value in (f"USD {current_total:,}k", f"{growth:+.1f}%", str(len(sales))):
    metrics.append_layout_element(Table.TableCell(
        Paragraph(value, font="Helvetica-Bold", font_size=21, font_color=NAVY),
        background_color=PALE, padding_left=10, padding_top=5, padding_bottom=5,
        border_color=WHITE))
layout.append_layout_element(metrics)

layout.append_layout_element(Paragraph("Where revenue is concentrated",
    font_size=18, font="Helvetica-Bold", font_color=NAVY, margin_bottom=8))
layout.append_layout_element(region_map)
legend = FixedColumnWidthTable(number_of_rows=1, number_of_columns=8,
                               column_widths=[1, 5] * 4, margin_top=8)
for _, color, label in bands:
    legend.append_layout_element(Table.TableCell(Space((12, 12)),
        background_color=color, border_color=WHITE))
    legend.append_layout_element(Table.TableCell(
        Paragraph(label, font_size=9, font_color=MUTED),
        padding_left=4, border_color=WHITE))
layout.append_layout_element(legend)
layout.append_layout_element(Paragraph("Grey = no data   |   Amounts in USD thousands",
    font_size=9, font_color=MUTED, margin_top=4, margin_bottom=14))

layout.append_layout_element(Paragraph("State ranking", font_size=18,
    font="Helvetica-Bold", font_color=NAVY, margin_bottom=8))
ranking = FixedColumnWidthTable(number_of_rows=len(ranked) + 1,
    number_of_columns=4, column_widths=[25, 40, 15, 20], margin_bottom=6)
for label in ("MARKET", "Q2 REVENUE", "USD k", "CHANGE"):
    ranking.append_layout_element(Paragraph(label, font_size=9,
        font="Helvetica-Bold", font_color=MUTED))
maximum = max(current for previous, current in sales.values())
for state in ranked:
    previous, current = sales[state]
    ranking.append_layout_element(Paragraph(state, font_size=10, font_color=NAVY))
    ranking.append_layout_element(ProgressBar(value=current,
        max_value=maximum, size=(176, 10), stroke_color=TEAL, fill_color=PALE))
    ranking.append_layout_element(Paragraph(str(current), font_size=10,
        font="Helvetica-Bold", font_color=NAVY))
    ranking.append_layout_element(Paragraph(f"{100*(current/previous-1):+.1f}%",
        font_size=10, font_color=MUTED))
layout.append_layout_element(ranking.set_padding_on_all_cells(4, 4, 3, 3).no_borders())
layout.append_layout_element(Paragraph("Q2 regional operations review",
    font_size=9, font_color=MUTED))

PDF.write(what=document, where_to=HERE / "output.pdf")
assert document.get_number_of_pages() == 1
print(f"Q2 revenue: USD {current_total:,}k ({growth:+.1f}%).")
