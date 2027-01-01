# ![borb logo](../logo/borb_square_64_64.png) article 10: A scientific poster from reproducible data

**Difficulty:** Intermediate  
**Other libraries needed:** `matplotlib`, `Pillow`  
**Time to complete:** 35–50 minutes  
**What you will learn:** Reproducible experiments, Data visualization, Mathematical notation, Large-format layout, Data tables, Attached measurements

## What we are going to build

Researchers often make a poster by copying numbers and charts from a notebook into a design tool. If the measurements change, the labels and figures can quickly become outdated.

Here we'll make a large-format A2 poster for a small simulated experiment: how a warmer room affects the cooling of a cup of water. We'll create repeatable simulated measurements, calculate the observed differences and let the same Python program build the chart, table, equation, conclusion and finished poster. The simulated measurements are included as an attached CSV for transparency.

## Preview

![Preview of the PDF created by the example](preview.png)

[Download the finished PDF](output.pdf).

## Before you start

Install borb using the [repository setup instructions](../README.md#get-started).

Install the extra libraries used in this example:

```bash
python -m pip install "matplotlib" "Pillow"
```

Use the GitHub version of borb described in the [setup instructions](../README.md#get-started) until the recently added features in this example are available in a released package.

The experiment is a teaching simulation, not a physical study. No lab equipment or network access is needed. The formula is rendered locally by Matplotlib.

## Build the example step by step

The numbered snippets are consecutive parts of one program. You can paste them into one Python file in order, or run the included `main.py`, which contains all of them.

### Step 1: Generate the experiment's measurements

Model a warm cup cooling toward the temperature of its surroundings. We sample each simulated cup every five minutes and use a fixed random seed to produce small, repeatable measurement differences. Record the original input in a CSV so someone else can inspect it.

`random.seed(42)` gives the simulated measurement variation a repeatable sequence. For each ambient room temperature we calculate a temperature at seven time points using the same exponential cooling model, then add a small random offset and round the result. `StringIO` behaves like a text file in memory; the CSV writer puts minutes in the first column and one room's value in each other column. Both the chart and the attached data will use these same lists, so there is no discrepancy between the numbers shown and supplied.

[`snippet_10_01.py`](snippet_10_01.py)

```python
from pathlib import Path
from math import exp
import random
import csv
import io
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from borb.pdf import (
    Chart, Document, Equation, HexColor, Page, Paragraph, PDF,
    FixedColumnWidthTable, SingleColumnLayout, Table,
)

OUTPUT = Path(__file__).resolve().parent
random.seed(42)
minutes = list(range(0, 31, 5))
rooms = {"Cool room": 18, "Warm room": 26}
measurements = {}
for label, ambient in rooms.items():
    measurements[label] = [
        round(ambient + (80 - ambient) * exp(-0.055 * t) + random.uniform(-0.3, 0.3), 2)
        for t in minutes
    ]
csv_data = io.StringIO()
writer = csv.writer(csv_data)
writer.writerow(["minute", *rooms])
for i, t in enumerate(minutes):
    writer.writerow([t, *[f"{measurements[room][i]:.2f}" for room in rooms]])
print(csv_data.getvalue())
```

### Step 2: Summarize and chart the results

Calculate the drop in temperature for each cup instead of hard-coding the conclusions. Create a graph with a labeled axis and a restrained color scheme, and add the measurements to it. The chart will be placed on the poster in a later step.

Subtract the final value from the first to calculate each room's total cooling, and compare the two final values for the headline result. Matplotlib's `subplots` gives us one figure and one plotting area. The `zip` pairs each room with a distinct color, and the plotting loop adds its values with a marker at every sampled time. Axis titles, a legend and larger typography make the chart legible when it is printed on a poster.

[`snippet_10_02.py`](snippet_10_02.py)

```python
drops = {
    room: values[0] - values[-1] for room, values in measurements.items()
}
difference = measurements["Warm room"][-1] - measurements["Cool room"][-1]
fig, ax = plt.subplots(figsize=(7, 5), dpi=160)
for label, color in zip(rooms, ["#197A89", "#D18A36"]):
    ax.plot(minutes, measurements[label], marker="o", linewidth=2.8,
            label=label, color=color)
ax.set(xlabel="Time (minutes)", ylabel="Temperature (°C)",
       xlim=(-1, 31))
ax.xaxis.label.set_size(16)
ax.yaxis.label.set_size(16)
ax.tick_params(labelsize=14)
ax.grid(axis="y", alpha=0.25)
ax.spines[["top", "right"]].set_visible(False)
ax.legend(frameon=False, fontsize=14)
fig.tight_layout()
```

### Step 3: Create the poster's page and design

A landscape A2 sheet is ideal for three readable columns. Set the page size and its margins. Use a one-column table with a dark background for the title, so its rows have uniform padding and grow with the text.

A2 landscape needs a larger page than the typical A4 example. We pass the dimensions in points (72 points per inch) and create generous page margins. Each tuple for the banner contains the label, font size and whether it is bold. The loop gives each row the same white text and padding but creates a clear size hierarchy. No positions are needed even though the overall sheet is much larger.

[`snippet_10_03.py`](snippet_10_03.py)

```python
INK = HexColor("15334B")
TEAL = HexColor("197A89")
PALE = HexColor("EAF4F4")
GRAY = HexColor("536877")
WHITE = HexColor("FFFFFF")
LIGHT = HexColor("F4F6F7")

document = Document()
page = Page(width_in_points=1684, height_in_points=1191)  # A2 landscape
document.append_page(page)
layout = SingleColumnLayout(
    page, margin_left=44, margin_right=44, margin_top=44, margin_bottom=44,
)

banner = FixedColumnWidthTable(3, 1, background_color=INK)
for value, size, bold in [
    ("THERMAL SYSTEMS  /  RESEARCH POSTER", 23, True),
    ("How a room changes the cooling of water", 58, True),
    ("A reproducible simulation  |  Method, measurements and results", 24, False),
]:
    banner.append_layout_element(Table.TableCell(
        Paragraph(value, font_size=size, font_color=WHITE,
                  font="Helvetica-Bold" if bold else "Helvetica"),
        padding_left=24, padding_right=24, padding_top=12, padding_bottom=12,
    ))
layout.append_layout_element(banner.no_borders())
```

### Step 4: Assemble the three scientific panels

Build each scientific panel as a one-column table for its heading, text and figures. Place the panels side by side inside a three-column table; borb decides the sizes and locations of all the rows automatically. The left panel explains the question and method, the center shows the graph, and the right presents the key results. The table shows the initial and final temperatures and the temperature drop, while the conclusion comes directly from the experiment.

The `panel` helper creates a one-column table with a colored heading and one row for every supplied element. That allows a paragraph, equation, chart or nested temperature table to occupy its own row.

`Equation` accepts the formatted mathematical expression as a string, and `Chart` captures the still-open Matplotlib figure. The temperatures table lists initial, final and difference values from the same simulation.

Finally the outer three-column table takes the three entire panels as its cells, so the reader sees the method, observations and results side by side. Padding in those outer cells creates the gaps between columns.

[`snippet_10_04.py`](snippet_10_04.py)

```python
# Each panel is a one-column table. Its rows grow to fit their own contents.
def panel(title, elements):
    table = FixedColumnWidthTable(len(elements) + 1, 1)
    table.append_layout_element(Table.TableCell(
        Paragraph(title, font_size=23, font_color=WHITE, font="Helvetica-Bold"),
        background_color=TEAL,
        padding_top=16, padding_bottom=16, padding_left=14, padding_right=14,
    ))
    for element in elements:
        table.append_layout_element(Table.TableCell(
            element, padding_top=15, padding_bottom=15,
        ))
    return table.no_borders()


method = panel("01 / QUESTION & METHOD", [
    Paragraph("Research question", font_size=34, font="Helvetica-Bold", font_color=INK),
    Paragraph("Does a warmer room keep hot water warmer after thirty minutes?",
              font_size=30, font_color=INK),
    Paragraph("Simulation model", font_size=32, font="Helvetica-Bold", font_color=INK),
    Paragraph("Both cups start at 80 C. We model cooling toward either 18 C or 26 C "
              "and sample the result every five minutes.", font_size=28, font_color=INK),
    Equation(r"T(t)=T_a+(T_0-T_a)e^{-kt}", font_size=34,
             font_color=INK, size=(480, 90)),
    Paragraph("The same cooling constant k = 0.055 per minute is used in both "
              "simulations. Small seeded noise mimics measurement variation.",
              font_size=26, font_color=GRAY),
])
chart = Chart(matplotlib_plt=plt, size=(492, 395))
plt.close(fig)
observations = panel("02 / MEASUREMENTS", [
    chart,
    Paragraph("Figure 1. Simulated temperature at five-minute intervals. Both "
              "curves approach the room temperature, but the warmer room retains more heat.",
              font_size=26, font_color=INK),
    Paragraph("Transparent data", font_size=30, font_color=TEAL,
              font="Helvetica-Bold"),
    Paragraph("Open the attached CSV to inspect the values.",
              font_size=24, font_color=GRAY),
])

temperatures = FixedColumnWidthTable(3, 4, column_widths=[34, 22, 22, 22])
for column in ["Room", "Initial", "Final", "Drop"]:
    temperatures.append_layout_element(Table.TableCell(
        Paragraph(column, font_size=21, font="Helvetica-Bold", font_color=WHITE),
        background_color=TEAL, padding_top=12, padding_bottom=12,
        padding_left=8, padding_right=8,
    ))
for room, values in measurements.items():
    for value in (room, f"{values[0]:.2f}", f"{values[-1]:.2f}", f"{drops[room]:.2f}"):
        temperatures.append_layout_element(Table.TableCell(
            Paragraph(value, font_size=21, font_color=INK),
            background_color=LIGHT, padding_top=12, padding_bottom=12,
            padding_left=8, padding_right=8,
        ))
temperatures.no_borders()
results = panel("03 / RESULTS", [
    Paragraph(f"{difference:.2f} C", font_size=58, font_color=TEAL,
              font="Helvetica-Bold", background_color=PALE,
              padding_top=12, padding_bottom=12, padding_left=14, padding_right=14),
    Paragraph("Warmer cup after 30 minutes", font_size=26, font_color=INK),
    Paragraph("Temperature change (C)", font_size=27,
              font="Helvetica-Bold", font_color=INK),
    temperatures,
    Paragraph("Conclusion", font_size=32, font="Helvetica-Bold", font_color=INK),
    Paragraph(f"The warm-room cup finished {difference:.2f} C hotter. This result is "
              "consistent with the cooling model under the chosen assumptions.",
              font_size=25, font_color=INK),
    Paragraph("Limitation: this is a simulation, not a measured physical experiment.",
              font_size=22, font_color=GRAY),
])

# Put the three panels side by side, with padding between them.
columns = FixedColumnWidthTable(1, 3)
for section in (method, observations, results):
    columns.append_layout_element(Table.TableCell(
        section, padding_left=16, padding_right=16,
    ))
layout.append_layout_element(columns.no_borders())
layout.append_layout_element(Paragraph(
    "SIMULATED EXAMPLE  /  Python + borb + Matplotlib",
    font_size=22, font_color=GRAY, margin_top=20,
    border_color=TEAL, border_width_top=3, padding_top=12,
))
```

### Step 5: Write the poster and preserve the source data

Attach the CSV alongside the poster so the recipient receives both the visual result and the exact numbers. Save the finished document and check that the warmer room has retained more heat in this simulation.

The positive-difference assertion confirms the expected outcome under these particular simulation parameters. `getvalue()` retrieves the CSV text we assembled earlier, and `encode("utf-8")` converts that text to bytes so `append_file` can attach it. The PDF contains both the chart and the exact generated dataset. Changing the room temperatures or simulation constant will change the data and the poster together; it may also require changing this example-specific assertion.

[`snippet_10_05.py`](snippet_10_05.py)

```python
assert difference > 0
document.append_file("simulated_measurements.csv", csv_data.getvalue().encode("utf-8"))
PDF.write(what=document, where_to=OUTPUT / "output.pdf")
print(f"Final temperature difference: {difference:.2f} C")
```

## Run the complete example

From this article’s directory, run:

```bash
python main.py
```

Open `output.pdf`, a landscape A2 poster, and zoom in to read its three panels. The chart and result table agree because they use the same data. The file also includes the simulated measurements in its attachments panel. Edit the parameters or measurements and rerun to update the poster.

## Take it further

Replace the simulated measurements with a real, documented CSV. Add error bars from repeated trials, safety notes, or a reference list; keep the chart and conclusions linked to the data.

## Want to learn more?

If you want to learn more, check out the [borb examples](https://github.com/borb-pdf/borb_examples), the [borb source code](https://github.com/borb-pdf/borb), and the [other articles in this collection](../README.md).
