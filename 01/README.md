# ![borb logo](../logo/borb_square_64_64.png) article 01: The automated monthly business review

**Difficulty:** Intermediate  
**Other libraries needed:** `matplotlib`, `Pillow`  
**Time to complete:** 30–45 minutes  
**What you will learn:** CSV data, sales metrics, data visualization, sparklines, report layout, file attachments

## What we are going to build

A small retailer holds a monthly management meeting. The team needs more than a spreadsheet: it needs to know whether sales have improved, where revenue is coming from and whether the business is meeting its target.

We'll use a fictional six-month retail dataset to create a one-page management report. It shows the latest numbers, a six-month chart and a short regional breakdown. The original CSV travels inside the report, so the numbers can always be checked.

## Preview

![Preview of the PDF created by the example](preview.png)

[Download the finished PDF](output.pdf).

## Before you start

Install borb using the [repository setup instructions](../README.md#get-started).

Install the extra libraries used in this example:

```bash
python -m pip install "matplotlib" "Pillow"
```

## Build the example step by step

The numbered snippets are consecutive parts of one program. You can paste them into one Python file in order, or run the included `main.py`, which contains all of them.

### Step 1: Prepare the sales records

Start with one row per month and sales region. Reading a CSV rather than copying figures into the report lets us use the same program for a new month. The values in this file are invented for the example.

[`snippet_01_01.py`](snippet_01_01.py)

```python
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
```

### Step 2: Calculate the numbers that matter

Group the rows by month, then calculate revenue, order volume and gross margin (the percentage of revenue left after the listed costs). Compare the latest month with the previous one, and gather the latest regional sales for the breakdown. This keeps all displayed values tied to the same source.

[`snippet_01_02.py`](snippet_01_02.py)

```python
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
```

### Step 3: Set up the report with a page layout

Give the report a consistent color scheme and establish generous page margins with SingleColumnLayout. Appending each paragraph places it beneath the previous one; borb handles the positioning.

[`snippet_01_03.py`](snippet_01_03.py)

```python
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
```

### Step 4: Show the key figures and tiny trend charts

Put three cards in a single-row table. Each card is itself a small table with four rows for the label, value, Sparkline trend and explanation. Padding adds breathing room, and the outer table keeps the three cards side by side.

[`snippet_01_04.py`](snippet_01_04.py)

```python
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
```

### Step 5: Build the sales chart and explain the breakdown

Put the six revenue figures in a larger bar chart, with a dashed line for the target. Then append a table of regional sales and percentage shares. Its column widths, padding and alternating cell colors keep the figures easy to follow. A short sentence states the result.

[`snippet_01_05.py`](snippet_01_05.py)

```python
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
```

### Step 6: Attach the original CSV and save the report

A dashboard is more useful if its readers can inspect the data. Include the same CSV bytes in the document and save it. Reopen the output to verify that the attachment matches the original exactly. The report can now travel by itself without losing its supporting data.

[`snippet_01_06.py`](snippet_01_06.py)

```python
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
```

## Run the complete example

From this article’s directory, run:

```bash
python main.py
```

Open `output.pdf` to see the dashboard. The most recent month has $130,000 in revenue, and the original `sales.csv` appears in the viewer’s attachments panel. Re-running the example replaces the report without changing the CSV.

## Take it further

Try loading a fresh month into the CSV or setting individual sales targets for each region. Add a second page that explains unusual changes or identifies the products contributing most to revenue.

## Want to learn more?

If you want to learn more, check out the [borb examples](https://github.com/borb-pdf/borb_examples), the [borb source code](https://github.com/borb-pdf/borb), and the [other articles in this collection](../README.md).
