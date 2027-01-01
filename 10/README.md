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

The experiment is a teaching simulation, not a physical study. No lab equipment or network access is needed. The formula is rendered locally by Matplotlib.

## Build the example step by step

The numbered snippets are consecutive parts of one program. You can paste them into one Python file in order, or run the included `main.py`, which contains all of them.

### Step 1: Generate the experiment's measurements

Model a warm cup cooling toward the temperature of its surroundings. We sample each simulated cup every five minutes and use a fixed random seed to produce small, repeatable measurement differences. Record the original input in a CSV so someone else can inspect it.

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
    Chart, Chunk, Document, Equation, HexColor, Page, Paragraph, PDF, Shape,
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
ax.grid(axis="y", alpha=0.25)
ax.spines[["top", "right"]].set_visible(False)
ax.legend(frameon=False)
fig.tight_layout()
```

### Step 3: Create the poster's page and design

A landscape A2 sheet is ideal for three readable columns. We'll use a clear title block, a small palette of colors and consistent helpers for headings, body text and background panels. The content is placed using distances measured from the top of the poster.

[`snippet_10_03.py`](snippet_10_03.py)

```python
WIDTH, HEIGHT = 1684, 1191
INK = HexColor("15334B")
TEAL = HexColor("197A89")
GOLD = HexColor("D18A36")
PALE = HexColor("EAF4F4")
GRAY = HexColor("536877")
WHITE = HexColor("FFFFFF")
LIGHT = HexColor("F4F6F7")

document = Document()
page = Page(width_in_points=WIDTH, height_in_points=HEIGHT)
document.append_page(page)

def block(x, top, width, height, color):
    Shape([(0, 0), (width, 0), (width, height), (0, height), (0, 0)],
          fill_color=color, stroke_color=None).paint(
        (x, HEIGHT - top - height, width, height), page)

def text(value, x, top, width, size=24, color=INK, bold=False):
    Chunk(value, font="Helvetica-Bold" if bold else "Helvetica",
          font_size=size, font_color=color).paint(
        (x, HEIGHT - top - size - 5, width, size + 5), page)

def paragraph(value, x, top, width, height, size=25):
    Paragraph(value, font_size=size, font_color=INK).paint(
        (x, HEIGHT - top - height, width, height), page)

block(0, 0, WIDTH, 200, INK)
block(44, 35, 140, 6, TEAL)
text("THERMAL SYSTEMS / RESEARCH POSTER", 44, 59, 1400, 23, WHITE, True)
text("How a room changes the cooling of water", 44, 102, 1580, 58, WHITE, True)
text("A reproducible simulation  |  Method, measurements and results", 46, 169, 1500, 21, WHITE)
```

### Step 4: Assemble the three scientific panels

Use the left column to explain the question and method, the center for the graph, and the right for the key numerical results. The table shows the initial and final temperatures, while the conclusion is calculated from the experiment rather than manually entered.

[`snippet_10_04.py`](snippet_10_04.py)

```python
columns = [44, 584, 1124]
for x, heading in zip(columns, ["01 / QUESTION & METHOD", "02 / MEASUREMENTS", "03 / RESULTS"]):
    block(x, 236, 516, 51, TEAL)
    text(heading, x + 17, 246, 490, 22, WHITE, True)

x = columns[0]
text("Research question", x, 319, 510, 34, INK, True)
paragraph("Does a warmer room keep hot water warmer after thirty minutes?",
          x, 368, 500, 140, 27)
text("Simulation model", x, 500, 510, 32, INK, True)
paragraph("Both cups start at 80 C. We model cooling toward either 18 C or 26 C and sample the result every five minutes.",
          x, 550, 500, 200, 25)
Equation(r"T(t)=T_a+(T_0-T_a)e^{-kt}", font_size=34,
         font_color=INK, size=(500, 90)).paint((x, HEIGHT - 826, 500, 90), page)
paragraph("The same cooling constant k = 0.055 per minute is used in both simulations. Small seeded noise mimics measurement variation.",
          x, 857, 500, 210, 24)

x = columns[1]
Chart(matplotlib_plt=plt, size=(516, 395)).paint(
    (x, HEIGHT - 710, 516, 395), page
)
plt.close(fig)
paragraph("Figure 1. Simulated temperature at five-minute intervals. Both curves approach the room temperature, but the warmer room retains more heat.",
          x, 735, 516, 200, 24)
block(x, 955, 516, 96, PALE)
text("Transparent data", x + 16, 968, 480, 26, TEAL, True)
text("Open the attached CSV to inspect the values.", x + 16, 1007, 480, 20)

x = columns[2]
block(x, 320, 516, 146, PALE)
text(f"{difference:.2f} C", x + 17, 329, 470, 58, TEAL, True)
paragraph("Warmer cup after 30 minutes", x + 17, 407, 480, 55, 24)
text("Initial and final temperatures (C)", x, 502, 515, 27, INK, True)
for i, (room, values) in enumerate(measurements.items()):
    top = 560 + 85 * i
    block(x, top, 516, 75, LIGHT)
    text(room, x + 12, top + 7, 240, 24, INK, True)
    text(f"{values[0]:.2f} to {values[-1]:.2f}", x + 260, top + 7, 245, 24)
    text(f"Drop: {drops[room]:.2f} C", x + 12, top + 42, 470, 19, GRAY)
text("Conclusion", x, 785, 510, 32, INK, True)
paragraph(f"The warm-room cup finished {difference:.2f} C hotter. This result is consistent with the cooling model under the chosen assumptions.",
          x, 832, 510, 182, 25)
paragraph("Limitation: this is a simulation, not a measured physical experiment.",
          x, 1018, 510, 88, 20)
block(44, 1114, 1596, 3, TEAL)
text("SIMULATED EXAMPLE / Python + borb + Matplotlib", 44, 1135, 1596, 22, GRAY)
```

### Step 5: Write the poster and preserve the source data

Attach the CSV alongside the poster so the recipient receives both the visual result and the exact numbers. Save the finished document and check that the warmer room has retained more heat in this simulation.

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
