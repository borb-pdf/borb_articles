import csv
from pathlib import Path
from collections import defaultdict

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from borb.pdf import Document, Page, PDF, Chunk, Paragraph, Shape, HexColor, Sparkline, Chart, UsageStatistics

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

INK, MUTED, ACCENT, LIGHT, PAPER = "172D3B", "536A78", "137F78", "DDF2ED", "F5F7F9"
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
box(page, 0, 0, W, 136, INK)
label(page, "FIELDNOTE RETAIL  /  MANAGEMENT REPORT", 34, 24, 527, 10, "95DCD1", True)
label(page, "Monthly business review", 34, 52, 527, 28, "FFFFFF", True)
label(page, f"Reporting month: {latest}   |   Fictional data", 34, 98, 527, 11, "FFFFFF")

cards = [
    ("REVENUE", f"${revenue[-1]:,}", revenue, f"{change:+.1f}% vs. last month"),
    ("ORDERS", f"{orders[-1]:,}", orders, "Orders in latest month"),
    ("GROSS MARGIN", f"{margin[-1]:.1f}%", margin, "Revenue after listed costs"),
]
for index, (title, value, trend, note) in enumerate(cards):
    x = 34 + index * 179
    box(page, x, 153, 169, 137, "FFFFFF")
    label(page, title, x + 12, 168, 145, 10, MUTED, True)
    label(page, value, x + 12, 189, 145, 23, INK, True)
    Sparkline(trend, size=(142, 31), stroke_color=HexColor(ACCENT),
              fill_color=HexColor(LIGHT), line_width=2).paint(
                  (x + 12, H - 246, 145, 31), page)
    label(page, note, x + 12, 258, 145, 9, MUTED)

box(page, 34, 306, 527, 248, "FFFFFF")
label(page, "Six months of sales", 48, 320, 495, 15, INK, True)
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
Chart(plt, size=(495, 174)).paint((48, H - 530, 495, 174), page)
plt.close(fig)

box(page, 34, 570, 527, 192, "FFFFFF")
label(page, "Latest month by region", 48, 585, 495, 15, INK, True)
label(page, "REGION", 48, 614, 170, 9, MUTED, True)
label(page, "REVENUE", 294, 614, 130, 9, MUTED, True)
label(page, "SHARE", 441, 614, 95, 9, MUTED, True)
for i, (region, amount) in enumerate(sorted(region_totals.items(), key=lambda p: -p[1])):
    top = 635 + i * 25
    box(page, 48, top - 4, 499, 23, LIGHT if i % 2 == 0 else "F5F7F9")
    label(page, region, 57, top, 225, 11)
    label(page, f"${amount:,}", 294, top, 130, 11)
    label(page, f"{100 * amount / revenue[-1]:.1f}%", 441, top, 95, 11)
status = "above" if revenue[-1] >= target else "below"
label(page, f"Result: sales are ${abs(revenue[-1] - target):,} {status} target.",
      48, 723, 495, 11, ACCENT, True)

box(page, 0, 788, W, 54, INK)
label(page, "Source data: sales.csv is included as a file attachment.", 34, 807, 527, 11, "FFFFFF")
document.append_file(sales_file.name, sales_file.read_bytes())
output = HERE / "output.pdf"
PDF.write(what=document, where_to=output)
reopened = PDF.read(output)
assert reopened is not None
assert reopened.get_files()[sales_file.name] == sales_file.read_bytes()
print(f"Wrote {output.name}; verified attached source data.")
