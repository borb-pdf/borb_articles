# ![borb logo](../logo/borb_square_64_64.png) article 21: Mapping business performance across the United States

**Difficulty:** Intermediate  
**Other libraries needed:** None (Python standard library only)  
**Time to complete:** 25–35 minutes  
**What you will learn:** sales data, regional maps, colour bands, bar comparisons, quarterly growth, business reporting

## What we are going to build

A regional manager needs to know where sales are concentrated and which markets are growing. A spreadsheet can answer those questions, but it takes time to turn it into a useful picture for the quarterly review.

We will use a fictional US sales dataset to produce a single-page report. It combines key figures, a colour-coded geographic map, and a ranked comparison of every state. A fixed scale lets us use the same design next quarter without changing what the colours mean.

## Preview

![Preview of the PDF created by the example](preview.png)

[Download the finished PDF](output.pdf).

## Before you start

Install borb using the [repository setup instructions](../README.md#get-started).

## Build the example step by step

The numbered snippets are consecutive parts of one program. You can paste them into one Python file in order, or run the included `main.py`, which contains all of them.

### Step 1: Prepare the quarterly data

Give each market its previous and current quarter sales. Calculate the overall totals, the percentage increase and the order in which the markets should appear.

[`snippet_21_01.py`](snippet_21_01.py)

```python
from pathlib import Path

from borb.pdf import Chunk, Document, HexColor, MapOfTheContiguousUnitedStatesOfAmerica, Page, Paragraph, PDF, Shape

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
```

### Step 2: Choose the visual style

Choose a navy and teal colour palette. Two small functions place text and coloured blocks on the page. We measure from the top of our page so the coordinates match how we read a report.

[`snippet_21_02.py`](snippet_21_02.py)

```python
NAVY = HexColor("17324A")
TEAL = HexColor("087E8B")
PALE = HexColor("EAF2F4")
MUTED = HexColor("556C79")
WHITE = HexColor("FFFFFF")


def text(page, value, x, top, width, size=12, color=NAVY, bold=False):
    Chunk(
        str(value), font_size=size, font_color=color,
        font="Helvetica-Bold" if bold else "Helvetica",
    ).paint((x, 842 - top - size, width, size), page)


def block(page, x, top, width, height, color):
    Shape(
        coordinates=[(0, 0), (width, 0), (width, height), (0, height), (0, 0)],
        fill_color=color, stroke_color=None,
    ).paint((x, 842 - top - height, width, height), page)
```

### Step 3: Colour a map using sales

Give each amount a colour from a fixed four-band scale. Start with the map of the contiguous United States supplied by borb and colour only the states for which we have data. Countries without data remain grey.

[`snippet_21_03.py`](snippet_21_03.py)

```python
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
region_map = region_map.scale_to_fit((495, 267))
```

### Step 4: Build the report header and map

Add three short headline figures and give the map a generous portion of the page. Draw a legend using the exact same colours and labels we used for the map.

[`snippet_21_04.py`](snippet_21_04.py)

```python
document = Document()
page = Page()
document.append_page(page)
block(page, 0, 0, 595, 113, NAVY)
text(page, "FIELDNOTES / COMMERCIAL INTELLIGENCE", 48, 26, 500, 10, WHITE, True)
text(page, "US sales pulse", 48, 46, 500, 30, WHITE, True)
text(page, "Q2 2026  |  Fictional sales dataset", 48, 86, 500, 11, WHITE)

for i, (label, value) in enumerate([
    ("REVENUE", f"USD {current_total:,}k"),
    ("QUARTERLY CHANGE", f"{growth:+.1f}%"),
    ("STATES TRACKED", str(len(sales))),
]):
    x = 48 + i * 172
    block(page, x, 127, 155, 64, PALE)
    text(page, label, x + 12, 139, 138, 9, MUTED, True)
    text(page, value, x + 12, 156, 140, 21, NAVY, True)

text(page, "Where revenue is concentrated", 48, 210, 499, 18, NAVY, True)
region_map.paint((48, 842 - 501, 499, 267), page)
for i, (_, color, label) in enumerate(bands):
    x = 48 + 127 * i
    block(page, x, 503, 12, 12, color)
    text(page, label, x + 17, 504, 114, 9, MUTED)
text(page, "Grey = no data   |   Amounts in USD thousands", 48, 526, 499, 9, MUTED)
```

### Step 5: Rank the markets and save

A map shows geography but not precise comparisons. Draw a bar for each current sales figure, add its exact amount and calculate the individual percentage change. Save the finished report.

[`snippet_21_05.py`](snippet_21_05.py)

```python
text(page, "State ranking", 48, 551, 499, 18, NAVY, True)
text(page, "MARKET", 48, 579, 132, 9, MUTED, True)
text(page, "Q2 REVENUE", 180, 579, 217, 9, MUTED, True)
text(page, "USD k", 408, 579, 62, 9, MUTED, True)
text(page, "CHANGE", 480, 579, 70, 9, MUTED, True)
maximum = max(current for previous, current in sales.values())
for i, state in enumerate(ranked):
    previous, current = sales[state]
    y = 597 + i * 22
    text(page, state, 48, y, 128, 10)
    block(page, 180, y, round(210 * current / maximum), 11, TEAL)
    text(page, str(current), 408, y, 64, 10, NAVY, True)
    text(page, f"{100*(current/previous-1):+.1f}%", 480, y, 70, 10, MUTED)
text(page, "Q2 regional operations review", 48, 812, 460, 9, MUTED)
text(page, "01", 520, 812, 25, 9, MUTED)
PDF.write(what=document, where_to=HERE / "output.pdf")
print(f"Q2 revenue: USD {current_total:,}k ({growth:+.1f}%).")
```

## Run the complete example

From this article’s directory, run:

```bash
python main.py
```

Open `output.pdf`: you should see the eight states, their sales amounts, and quarter-on-quarter growth. The script prints the total sales and overall increase, too. Change the dataset and rerun to regenerate the same report.

## Take it further

Import sales from a CSV file instead of the dictionary; generate one report per quarter and keep the colour thresholds unchanged.

## Want to learn more?

If you want to learn more, check out the [borb examples](https://github.com/borb-pdf/borb_examples), the [borb source code](https://github.com/borb-pdf/borb), and the [other articles in this collection](../README.md).
