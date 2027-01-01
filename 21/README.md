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

Each state maps to a pair of quarterly amounts in thousands of dollars. The generator expressions unpack those pairs to calculate each quarter's overall total. The overall growth calculation divides the new total by the previous total instead of averaging the individual state growth percentages. `sorted(..., reverse=True)` ranks the states by the second value in each pair, the current quarter.

[`snippet_21_01.py`](snippet_21_01.py)

```python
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
```

### Step 2: Choose the visual style

Choose a navy and teal colour palette. We can reuse these colours throughout the report without calculating positions on the page.

The colors are `HexColor` objects, created once from their six-digit web-style RGB values. Reusing these objects makes the title, map legend and ranking chart feel like one report. The lighter colors serve as backgrounds while the darker palette provides readable labels. Changing a color variable updates every element that uses it.

[`snippet_21_02.py`](snippet_21_02.py)

```python
NAVY = HexColor("17324A")
TEAL = HexColor("087E8B")
PALE = HexColor("EAF2F4")
MUTED = HexColor("556C79")
WHITE = HexColor("FFFFFF")
```

### Step 3: Colour a map using sales

Give each amount a colour from a fixed four-band scale. Start with the map of the contiguous United States supplied by borb and colour only the states for which we have data. States without data remain grey.

Each tuple in `bands` has the minimum value for that band, its color and the readable range label. For a state, the generator considers bands whose minimum is no greater than the current sales, then `max` selects the highest qualifying threshold. Borb's built-in map already knows the shape of the states: the code changes their colors using the state name and scales the whole map to fit the chosen area. Gray means missing data, not zero revenue.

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
region_map = region_map.scale_to_fit((460, 227))
```

### Step 4: Build the report header and map

A SingleColumnLayout places elements in reading order. A table groups the three headline figures, while a second table provides the map legend. The colours and labels match the bands we used to colour the map.

Create the page and attach one layout. The summary table stacks labels over their values in three columns, calculated from the first step. The map is itself a layout element and can be appended like an image. The eight-cell legend alternates a small `Space` element with a colored background and its text label, once per band. Since both the map and legend use the same band definitions, changing the thresholds or colors maintains their agreement.

[`snippet_21_04.py`](snippet_21_04.py)

```python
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
```

### Step 5: Rank the markets and save

A map shows geography but not precise comparisons. Use a table with a ProgressBar for each sales figure, add its exact amount and calculate the individual percentage change. Save the finished report.

The maximum is the current sales figure of the highest-ranked state, giving every progress bar a common comparison scale. The table has four columns: state name, bar, amount and change. For each ranked state, use its two recorded figures to calculate and format the percentage change with a plus or minus sign. The bars explain relative sizes; the number columns supply the exact amounts. Save the finished page and test that the template still fits on one sheet.

[`snippet_21_05.py`](snippet_21_05.py)

```python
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
