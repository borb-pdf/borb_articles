import csv
from pathlib import Path
from collections import defaultdict

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from borb.pdf import (
    Document, Page, PDF, Paragraph, HexColor, Sparkline, Chart,
    SingleColumnLayout, FixedColumnWidthTable, Table, UsageStatistics,
)

UsageStatistics.opt_out()
HERE = Path(__file__).resolve().parent
sales_file = HERE / "sales.csv"
with sales_file.open(newline="", encoding="utf-8") as source:
    sales = list(csv.DictReader(source))
months = sorted({row["month"] for row in sales})
regions = sorted({row["region"] for row in sales})
for row in sales:
    for field in ("revenue", "orders", "cost"):
        row[field] = int(row[field])

monthly = defaultdict(lambda: {"revenue": 0, "orders": 0, "cost": 0})
for row in sales:
    for field in ("revenue", "orders", "cost"):
        monthly[row["month"]][field] += row[field]

revenue = [monthly[month]["revenue"] for month in months]
orders = [monthly[month]["orders"] for month in months]
margin = [100 * (monthly[m]["revenue"] - monthly[m]["cost"]) /
          monthly[m]["revenue"] for m in months]
latest = months[-1]
region_totals = {region: sum(r["revenue"] for r in sales
                             if r["month"] == latest and r["region"] == region)
                 for region in regions}
change = (revenue[-1] / revenue[-2] - 1) * 100
target = 125_000
assert sum(region_totals.values()) == revenue[-1]

INK = HexColor("172D3B")
MUTED = HexColor("536A78")
ACCENT = HexColor("137F78")
LIGHT = HexColor("EAF4F1")

document = Document()
page = Page()
document.append_page(page)
layout = SingleColumnLayout(page, margin_top=38, margin_bottom=34,
                           margin_left=34, margin_right=34)
layout.append_layout_element(Paragraph(
    "FIELDNOTE RETAIL  /  MANAGEMENT REPORT", font="Helvetica-Bold",
    font_size=10, font_color=ACCENT, margin_bottom=5,
))
layout.append_layout_element(Paragraph(
    "Monthly business review", font="Helvetica-Bold",
    font_size=30, font_color=INK, margin_top=5, margin_bottom=5,
))
layout.append_layout_element(Paragraph(
    f"Reporting month: {latest}   |   Fictional data", font_size=11,
    font_color=MUTED, margin_top=5, margin_bottom=16,
))

cards = [
    ("REVENUE", f"${revenue[-1]:,}", revenue, f"{change:+.1f}% vs. last month"),
    ("ORDERS", f"{orders[-1]:,}", orders, "Orders in latest month"),
    ("GROSS MARGIN", f"{margin[-1]:.1f}%", margin, "Revenue after listed costs"),
]

dashboard = FixedColumnWidthTable(number_of_rows=1, number_of_columns=3)
for title, value, trend, note in cards:
    card = FixedColumnWidthTable(
        number_of_rows=4, number_of_columns=1, background_color=LIGHT,
        padding_left=10, padding_right=10, padding_top=10, padding_bottom=10,
    )
    card.append_layout_element(Paragraph(
        title, font="Helvetica-Bold", font_size=10, font_color=MUTED,
    ))
    card.append_layout_element(Paragraph(
        value, font="Helvetica-Bold", font_size=23, font_color=INK,
    ))
    card.append_layout_element(Sparkline(
        trend, size=(128, 31), stroke_color=ACCENT, line_width=2,
    ))
    card.append_layout_element(Paragraph(note, font_size=9, font_color=MUTED))
    card.no_borders().set_padding_on_all_cells(2, 0, 0, 2)
    dashboard.append_layout_element(card)

dashboard.no_borders().set_padding_on_all_cells(0, 3, 3, 0)
layout.append_layout_element(dashboard)

layout.append_layout_element(Paragraph(
    "Six months of sales", font="Helvetica-Bold", font_size=16,
    font_color=INK, margin_bottom=3,
))

fig, axis = plt.subplots(figsize=(7, 2.45), dpi=128)
axis.bar([m[-2:] for m in months], [v / 1000 for v in revenue],
         color=["#7CAEA9"] * (len(months) - 1) + ["#137F78"])
axis.axhline(target / 1000, color="#A35D36", linestyle="--", linewidth=1.5, label="Target")
axis.set_ylabel("Revenue ($000)")
axis.set_xlabel("Month")
axis.spines[["top", "right"]].set_visible(False)
axis.grid(axis="y", alpha=0.15)
axis.set_axisbelow(True)
axis.legend(loc="upper left", frameon=False)
fig.tight_layout()
layout.append_layout_element(Chart(plt, size=(510, 179), margin_top=3))
plt.close(fig)

layout.append_layout_element(Paragraph(
    "Latest month by region", font="Helvetica-Bold", font_size=16,
    font_color=INK, margin_bottom=5,
))
table = FixedColumnWidthTable(
    number_of_rows=len(regions) + 1, number_of_columns=3,
    column_widths=[5, 3, 2], margin_top=5, margin_bottom=6,
)
for title in ("REGION", "REVENUE", "SHARE"):
    table.append_layout_element(Table.TableCell(
        Paragraph(title, font_size=10, font="Helvetica-Bold",
                  font_color=HexColor("FFFFFF")),
        background_color=INK,
    ))
for index, (region, amount) in enumerate(sorted(region_totals.items(), key=lambda p: -p[1])):
    for value in (region, f"${amount:,}", f"{100 * amount / revenue[-1]:.1f}%"):
        table.append_layout_element(Table.TableCell(
            Paragraph(value, font_size=11, font_color=INK),
            background_color=LIGHT if index % 2 == 0 else HexColor("F5F7F9"),
        ))
table.no_borders().set_padding_on_all_cells(6, 10, 10, 6)
layout.append_layout_element(table)

status = "above" if revenue[-1] >= target else "below"
layout.append_layout_element(Paragraph(
    f"Result: sales are ${abs(revenue[-1] - target):,} {status} target.",
    font="Helvetica-Bold", font_color=ACCENT, font_size=11, margin_top=6,
))

layout.append_layout_element(Paragraph(
    "Source data: sales.csv is included as a file attachment.",
    font_size=10, font_color=MUTED, border_color=ACCENT,
    border_width_top=1, padding_top=8,
))
document.append_file(sales_file.name, sales_file.read_bytes())
output = HERE / "output.pdf"
PDF.write(what=document, where_to=output)
reopened = PDF.read(output)
assert reopened is not None
assert reopened.get_number_of_pages() == 1
assert reopened.get_files()[sales_file.name] == sales_file.read_bytes()
print(f"Wrote {output.name}; verified attached source data.")
