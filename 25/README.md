# ![borb logo](../logo/borb_square_64_64.png) article 25: Making report generation faster without changing a pixel

**Difficulty:** Advanced  
**Other libraries needed:** `matplotlib`, `Pillow`  
**Time to complete:** 30–45 minutes  
**What you will learn:** performance measurements, repeated layouts, controlled comparison, pixel comparison, median timings, regression testing

## What we are going to build

An operations team generates hundreds of status reports daily. Most records have unique reference numbers but use the same few review notes, and each page repeats a chart that summarises the entire report. Creating a fresh chart and paragraph for each identical item repeats work. Can reusing these same elements make report generation faster without changing its appearance?

We will generate a representative ten-page fictional register in two ways. Both produce the same pages and text, but one reuses the summary chart and repeated note objects. We will measure three paired runs, compare every rendered page and print a benchmark report based on the actual results. This is a local experiment, not a universal promise of a speedup.

## Preview

![Preview of the PDF created by the example](preview.png)

[Download the finished PDF](output.pdf).

## Before you start

Install borb using the [repository setup instructions](../README.md#get-started).

Install the extra libraries used in this example:

```bash
python -m pip install "matplotlib" "Pillow"
```

Install [Ghostscript](https://ghostscript.com/) and make sure the `gs` command works in your terminal (`gs --version`). Matplotlib makes the summary chart and Pillow compares the PNG images created by Ghostscript. Borb handles all PDF creation and text extraction. Allow time for six full-document runs and their page comparisons; rendering and validation are not included in the benchmark timings.

## Build the example step by step

The numbered snippets are consecutive parts of one program. You can paste them into one Python file in order, or run the included `main.py`, which contains all of them.

### Step 1: Create a representative workload

Make 120 fictional records across ten pages. They have unique reference numbers and three repeated review notes. This mirrors a common business report where the same wording appears on many rows.

The constants define the size of the experiment: ten pages, twelve rows each. Each row has a unique reference but chooses a note and state from a short repeating pattern using the remainder operator. This deliberately creates recurring text and a chart whose data does not change between pages. Matplotlib's Agg backend works without an open window; the temporary configuration directory keeps its font cache away from the example's source files.

[`snippet_25_01.py`](snippet_25_01.py)

```python
import gc
import os
import json
from pathlib import Path
from statistics import median
from time import perf_counter
from tempfile import TemporaryDirectory, gettempdir

os.environ.setdefault("MPLCONFIGDIR", str(Path(gettempdir()) / "borb-article25-mpl"))
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import subprocess
from PIL import Image as PILImage, ImageChops
from borb.pdf import (Chart, Document, FixedColumnWidthTable, HexColor, Page,
    Paragraph, PDF, ProgressBar, SingleColumnLayout, Table, Pipeline, Source, GetText)

HERE = Path(__file__).resolve().parent
PAGES = 10
ROWS_PER_PAGE = 12
NOTES = [
    "Reviewed by the operations team. All required checks are complete and the item is ready for the next processing cycle.",
    "A follow-up is scheduled. Confirm the recorded details during the next review and update the status when evidence is available.",
    "The item is waiting for its regular review. Keep the assigned reference number with the record and include it in the next report.",
]
rows = [(f"OPS-{1000+i}", NOTES[[0, 0, 0, 1, 2][i % 5]], ["Ready", "Follow-up", "Scheduled"][[0, 0, 0, 1, 2][i % 5]])
        for i in range(PAGES * ROWS_PER_PAGE)]

INK = HexColor("193247")
MUTED = HexColor("657888")
TEAL = HexColor("137F82")
PALE = HexColor("E5F0F0")
WHITE = HexColor("FFFFFF")
```

### Step 2: Generate the report in two ways

Use one generation function so both versions have exactly the same colours, sizes, data and page layout. SingleColumnLayout places a heading, summary chart and a striped records table on every page. In the first version, build the chart on every page and a fresh paragraph for every note. In the second, remember the chart and each repeated paragraph and reuse them when needed. This is safe here because the data, text, style and available width never change and we place the elements sequentially.

`summary_chart` counts each of the three states across the whole report and creates one borb Chart before closing the Matplotlib figure. The `generate_report` function takes a destination and a switch called `reuse`. In the fresh version every page creates its own chart and every record creates its own Paragraph.

In the reuse version the chart is created once and a dictionary stores each note's paragraph under its exact text. If the note is already there, we append the existing element. All the surrounding tables and reference paragraphs are still created normally.

Both versions deliberately keep the available width, data and style unchanged. Do not reuse elements indiscriminately when their contents, styling or placement requirements are different.

[`snippet_25_02.py`](snippet_25_02.py)

```python
def note_element(value):
    return Paragraph(value, font_size=10, font_color=INK)


def summary_chart(data):
    # The same report-wide summary is shown on every page.
    names = ["Ready", "Follow-up", "Scheduled"]
    counts = [sum(state == name for _, _, state in data) for name in names]
    fig, ax = plt.subplots(figsize=(3.4, 1.0), dpi=150)
    ax.barh(names[::-1], counts[::-1], color=["#8AB4BC", "#657888", "#137F82"])
    ax.set_xlim(0, max(counts) * 1.1 + 1)
    ax.tick_params(axis="both", labelsize=7, length=0)
    ax.spines[["top", "right", "left", "bottom"]].set_visible(False)
    fig.subplots_adjust(left=.25, right=.95, top=.97, bottom=.18)
    chart = Chart(plt, size=(244, 72))
    plt.close(fig)
    return chart


def generate_report(destination, reuse, data=rows):
    document = Document()
    repeated_notes = {}
    shared_chart = summary_chart(data) if reuse else None
    for first in range(0, len(data), ROWS_PER_PAGE):
        page = Page()
        document.append_page(page)
        layout = SingleColumnLayout(page, margin_top=36, margin_bottom=36,
                                    margin_left=48, margin_right=48)
        layout.append_layout_element(Paragraph("FIELDNOTES / OPERATIONS",
            font="Helvetica-Bold", font_size=10, font_color=TEAL, margin_bottom=5))
        layout.append_layout_element(Paragraph("Operations status register",
            font="Helvetica-Bold", font_size=25, font_color=INK, margin_top=5,
            margin_bottom=12))

        overview = FixedColumnWidthTable(1, 2, column_widths=[45, 55], margin_bottom=10)
        summary = FixedColumnWidthTable(2, 1)
        summary.append_layout_element(Paragraph(f"{len(data)} records",
            font_size=20, font="Helvetica-Bold", font_color=INK))
        summary.append_layout_element(Paragraph("Report-wide status counts",
            font_size=10, font_color=MUTED))
        overview.append_layout_element(summary.no_borders().set_padding_on_all_cells(2, 0, 0, 2))
        overview.append_layout_element(shared_chart if shared_chart is not None
                                       else summary_chart(data))
        layout.append_layout_element(overview.no_borders().set_padding_on_all_cells(4, 4, 4, 4))

        records = data[first:first + ROWS_PER_PAGE]
        table = FixedColumnWidthTable(len(records) + 1, 3,
                                      column_widths=[20, 17, 63], margin_bottom=10)
        for label in ("RECORD", "STATUS", "REVIEW NOTE"):
            table.append_layout_element(Paragraph(label, font="Helvetica-Bold",
                font_size=9, font_color=MUTED))
        for reference, note, state in records:
            table.append_layout_element(Paragraph(reference, font_size=10,
                font="Helvetica-Bold", font_color=INK))
            table.append_layout_element(Paragraph(state, font_size=10, font_color=MUTED))
            if reuse:
                # The note always has the same text, style and available width.
                if note not in repeated_notes:
                    repeated_notes[note] = note_element(note)
                paragraph = repeated_notes[note]
            else:
                paragraph = note_element(note)
            table.append_layout_element(paragraph)
        layout.append_layout_element(table.no_borders().striped(WHITE, PALE)
                                     .set_padding_on_all_cells(6, 5, 5, 6))
        layout.append_layout_element(Paragraph(f"PAGE {first//ROWS_PER_PAGE+1:02d}",
            font_size=9, font_color=MUTED))

    assert document.get_number_of_pages() == (len(data) + ROWS_PER_PAGE - 1) // ROWS_PER_PAGE
    PDF.write(what=document, where_to=destination)
```

### Step 3: Measure and compare the results

Generate a small report before timing, then alternate the order of the two full-report versions in three paired runs. Use the middle measured time of each group to reduce the effect of unusually fast or slow runs. After every pair, render every page using Ghostscript and compare the pictures and text collected by borb. Stop immediately if a difference is detected.

`perf_counter` measures elapsed time around generating and writing the complete report; the comparison is outside that measurement. To compare the outputs, borb reads both files and collects text using the same Pipeline in each.

We also run Ghostscript with the same PNG device, resolution, antialiasing and output pattern for each file, into two temporary folders. The output filenames contain `%04d`, which Ghostscript replaces with the page number. Sorting those filenames keeps page one paired with page one rather than accidentally comparing different pages. The number of rendered images must match the number of document pages. For each matching pair, Pillow's `ImageChops.difference` creates a picture of their pixel differences; an empty bounding box means no pixel changed.

The warm-up and alternating order reduce avoidable timing bias, while comparing every pair catches regressions instead of accepting speed alone. Finally `median` picks the middle time of each group and the saved JSON records all measured values.

[`snippet_25_03.py`](snippet_25_03.py)

```python
def timed_report(destination, reuse):
    # Give each timed run the same starting conditions.
    gc.collect()
    start = perf_counter()
    generate_report(destination, reuse)
    return perf_counter() - start


def rendered_pages(path, directory):
    subprocess.run([
        "gs", "-dSAFER", "-dBATCH", "-dNOPAUSE", "-dQUIET",
        "-sDEVICE=png16m", "-r144",
        "-dTextAlphaBits=4", "-dGraphicsAlphaBits=4",
        f"-sOutputFile={directory / 'page-%04d.png'}", str(path.resolve()),
    ], check=True)
    return sorted(directory.glob("page-*.png"))


def compare_pages(first, second):
    a, b = PDF.read(first), PDF.read(second)
    if a is None or b is None or a.get_number_of_pages() != b.get_number_of_pages():
        return False
    if Pipeline([Source(), GetText()]).process(a) != Pipeline([Source(), GetText()]).process(b):
        return False
    with TemporaryDirectory() as temp:
        left, right = Path(temp) / "left", Path(temp) / "right"
        left.mkdir()
        right.mkdir()
        pictures_a = rendered_pages(first, left)
        pictures_b = rendered_pages(second, right)
        if len(pictures_a) != len(pictures_b) or len(pictures_a) != a.get_number_of_pages():
            return False
        for path_a, path_b in zip(pictures_a, pictures_b):
            with PILImage.open(path_a) as image_a, PILImage.open(path_b) as image_b:
                if image_a.size != image_b.size:
                    return False
                if ImageChops.difference(image_a, image_b).getbbox() is not None:
                    return False
    return True


baseline = []
optimized = []
with TemporaryDirectory() as temp:
    a = Path(temp) / "baseline.pdf"
    b = Path(temp) / "reused.pdf"
    # Warm up both paths with a short report before measuring.
    generate_report(a, False, rows[:ROWS_PER_PAGE])
    generate_report(b, True, rows[:ROWS_PER_PAGE])
    # Alternate which version goes first to reduce order effects.
    for pair in range(3):
        if pair % 2 == 0:
            baseline.append(timed_report(a, False))
            optimized.append(timed_report(b, True))
        else:
            optimized.append(timed_report(b, True))
            baseline.append(timed_report(a, False))
        if not compare_pages(a, b):
            raise AssertionError("A page's rendered appearance or text changed.")
    (HERE / "sample_report.pdf").write_bytes(b.read_bytes())

before, after = median(baseline), median(optimized)
change = (before - after) / before * 100
measurement = {"pages": PAGES, "rows": len(rows), "baseline_seconds": baseline,
               "reuse_seconds": optimized, "baseline_median": before, "reuse_median": after,
               "reduction_percent": change, "identical_render_and_text": True}
(HERE / "benchmark.json").write_text(json.dumps(measurement, indent=2), encoding="utf-8")
print(json.dumps(measurement, indent=2))
```

### Step 4: Turn measurements into a report

Build a second, one-page PDF from the actual measurements using tables and progress bars. Show both middle times, the calculated change, all individual runs and the validation result. The report remains honest even on a computer where reusing notes is not faster.

The benchmark itself is a separate one-page document. Its summary cells describe the page count, validated output and measured percentage change. The two time bars use the longer of the measured times as their common maximum; multiplying each ratio by 1,000 produces a convenient integer scale. The exact median times and all three paired runs are also printed, so the bars are not the only evidence. Because the percentage is based on the measured values, the result may show a smaller improvement or even slower performance on another machine.

[`snippet_25_04.py`](snippet_25_04.py)

```python
audit = Document()
page = Page()
audit.append_page(page)
layout = SingleColumnLayout(page, margin_top=42, margin_bottom=42,
                            margin_left=48, margin_right=48)
layout.append_layout_element(Paragraph("FIELDNOTES / ENGINEERING",
    font_size=10, font="Helvetica-Bold", font_color=TEAL, margin_bottom=6))
layout.append_layout_element(Paragraph("Less work, same document", font_size=29,
    font="Helvetica-Bold", font_color=INK, margin_top=6, margin_bottom=6))
layout.append_layout_element(Paragraph(
    "A measured experiment in repeated report generation", font_size=11,
    font_color=MUTED, margin_bottom=18))

metrics = FixedColumnWidthTable(2, 3, margin_bottom=24)
for label in ("PAGES CHECKED", "OUTPUT", "TIME CHANGE"):
    metrics.append_layout_element(Table.TableCell(Paragraph(label, font_size=9,
        font="Helvetica-Bold", font_color=MUTED), background_color=PALE,
        padding_left=10, padding_top=7, padding_bottom=7, border_color=WHITE))
for value in (str(PAGES), "IDENTICAL",
              f"{abs(change):.1f}% {'less' if change >= 0 else 'more'}"):
    metrics.append_layout_element(Table.TableCell(Paragraph(value, font_size=19,
        font="Helvetica-Bold", font_color=INK), background_color=PALE,
        padding_left=10, padding_top=7, padding_bottom=7, border_color=WHITE))
layout.append_layout_element(metrics)

layout.append_layout_element(Paragraph("Median generation time", font_size=18,
    font="Helvetica-Bold", font_color=INK, margin_bottom=7))
layout.append_layout_element(Paragraph("Seconds, including writing each complete report",
    font_size=11, font_color=MUTED, margin_bottom=12))

maximum = max(before, after)
comparison = FixedColumnWidthTable(4, 2, column_widths=[80, 20], margin_bottom=24)
for label, seconds, color in [
    ("Fresh chart and paragraphs each page", before, MUTED),
    ("Reuse the chart and repeated paragraphs", after, TEAL),
]:
    comparison.append_layout_element(Table.TableCell(Paragraph(label, font_size=12,
        font="Helvetica-Bold", font_color=INK), column_span=2))
    comparison.append_layout_element(ProgressBar(value=round(seconds/maximum*1000),
        max_value=1000, size=(380, 28), stroke_color=color, fill_color=PALE))
    comparison.append_layout_element(Paragraph(f"{seconds:.3f}s", font_size=12,
        font="Helvetica-Bold", font_color=INK))
layout.append_layout_element(comparison.no_borders().set_padding_on_all_cells(5, 4, 4, 5))

layout.append_layout_element(Paragraph("The three paired runs", font_size=18,
    font="Helvetica-Bold", font_color=INK, margin_bottom=8))
timings = FixedColumnWidthTable(4, 3, margin_bottom=22)
for label in ("RUN", "FRESH (s)", "REUSED (s)"):
    timings.append_layout_element(Paragraph(label, font_size=10, font="Helvetica-Bold",
                                            font_color=MUTED))
for i, (a, b) in enumerate(zip(baseline, optimized), 1):
    for value in (str(i), f"{a:.3f}", f"{b:.3f}"):
        timings.append_layout_element(Paragraph(value, font_size=12, font_color=INK))
layout.append_layout_element(timings.no_borders().striped(WHITE, PALE)
                             .set_padding_on_all_cells(6, 8, 8, 6))

validation = FixedColumnWidthTable(2, 1, background_color=PALE, margin_bottom=12)
validation.append_layout_element(Paragraph("VALIDATION", font_size=10,
    font="Helvetica-Bold", font_color=TEAL))
validation.append_layout_element(Paragraph(
    "Every page in every paired run was compared at 144 DPI. Both the rendered "
    "images and extracted text matched exactly. Results reflect this computer "
    "and workload; measure your own documents before adopting the change.",
    font_size=12, font_color=INK))
layout.append_layout_element(validation.no_borders().set_padding_on_all_cells(8, 12, 12, 8))
layout.append_layout_element(Paragraph(
    f"{len(rows)} fictional records  /  3 paired runs  /  local benchmark",
    font_size=9, font_color=MUTED))
PDF.write(what=audit, where_to=HERE / "output.pdf")
assert audit.get_number_of_pages() == 1
```

## Run the complete example

From this article’s directory, run:

```bash
python main.py
```

Open `output.pdf` for the measured benchmark and `sample_report.pdf` for the ten-page operations register. The timings are also written to `benchmark.json`. Running the script on your machine produces new measurements rather than repeating the results of a previous run.

## Take it further

Try longer notes, more pages or different repeated layout elements. Keep the two versions visually identical and test several representative workloads before changing a production workflow.

## Want to learn more?

If you want to learn more, check out the [borb examples](https://github.com/borb-pdf/borb_examples), the [borb source code](https://github.com/borb-pdf/borb), and the [other articles in this collection](../README.md).
