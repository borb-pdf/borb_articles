# ![borb logo](../logo/borb_square_64_64.png) article 25: Making report generation faster without changing a pixel

**Difficulty:** Advanced  
**Other libraries needed:** `PyMuPDF`, `matplotlib`, `Pillow`  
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
python -m pip install "PyMuPDF" "matplotlib" "Pillow"
```

PyMuPDF is a freely available rendering library used only to compare the finished reports. Matplotlib makes the summary chart and Pillow handles the chart image. All PDF creation uses borb. Allow a few seconds or longer for six full-document runs and their page comparisons.

## Build the example step by step

The numbered snippets are consecutive parts of one program. You can paste them into one Python file in order, or run the included `main.py`, which contains all of them.

### Step 1: Create a representative workload

Make 120 fictional records across ten pages. They have unique reference numbers and three repeated review notes. This mirrors a common business report where the same wording appears on many rows.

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

import fitz  # PyMuPDF: used only to compare the rendered pages.
from borb.pdf import Chart, Chunk, Document, HexColor, Page, Paragraph, PDF, Shape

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

Use one generation function so both versions have exactly the same colours, sizes, data and page layout. The summary chart shows report-wide status counts on each page. In the first version, build the chart on every page and a fresh paragraph for every note. In the second, remember the chart and each repeated paragraph and reuse them when needed. This is safe here because the data, text, style and available space never change and we place the elements sequentially.

[`snippet_25_02.py`](snippet_25_02.py)

```python
def block(page, x, top, width, height, color):
    Shape([(0, 0), (width, 0), (width, height), (0, height), (0, 0)],
          fill_color=color, stroke_color=None).paint((x, 842-top-height, width, height), page)


def label(page, value, x, top, width, size=11, color=INK, bold=False):
    Chunk(str(value), font_size=size, font_color=color,
          font="Helvetica-Bold" if bold else "Helvetica").paint((x, 842-top-size, width, size), page)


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
    chart = Chart(plt, size=(272, 80))
    plt.close(fig)
    return chart


def generate_report(destination, reuse, data=rows):
    document = Document()
    repeated_notes = {}
    shared_chart = summary_chart(data) if reuse else None
    for first in range(0, len(data), ROWS_PER_PAGE):
        page = Page()
        document.append_page(page)
        block(page, 0, 0, 595, 96, INK)
        label(page, "FIELDNOTES / OPERATIONS", 48, 24, 499, 10, WHITE, True)
        label(page, "Operations status register", 48, 44, 499, 25, WHITE, True)
        label(page, "REGISTER OVERVIEW", 48, 113, 237, 9, MUTED, True)
        label(page, f"{len(data)} records", 48, 133, 237, 20, INK, True)
        label(page, "Report-wide status counts", 48, 163, 237, 10, MUTED)
        chart = shared_chart if shared_chart is not None else summary_chart(data)
        chart.paint((276, 842-194, 272, 80), page)
        label(page, "RECORD", 48, 205, 111, 9, MUTED, True)
        label(page, "STATUS", 161, 205, 79, 9, MUTED, True)
        label(page, "REVIEW NOTE", 249, 205, 297, 9, MUTED, True)
        for i, (reference, note, state) in enumerate(data[first:first+ROWS_PER_PAGE]):
            top = 225 + i * 46
            if i % 2 == 0:
                block(page, 42, top-4, 511, 44, PALE)
            label(page, reference, 48, top, 111, 10, INK, True)
            label(page, state, 161, top, 79, 10, MUTED)
            if reuse:
                # Identical note text and styling always have the same box size.
                if note not in repeated_notes:
                    repeated_notes[note] = note_element(note)
                paragraph = repeated_notes[note]
            else:
                paragraph = note_element(note)
            paragraph.paint((249, 842-top-39, 297, 39), page)
        label(page, f"PAGE {first//ROWS_PER_PAGE+1:02d}", 48, 812, 499, 9, MUTED)
    PDF.write(what=document, where_to=destination)
```

### Step 3: Measure and compare the results

Generate a small report before timing, then alternate the order of the two full-report versions in three paired runs. Use the middle measured time of each group to reduce the effect of unusually fast or slow runs. After every pair, render every page using PyMuPDF and compare the picture and extracted text. Stop immediately if a difference is detected.

[`snippet_25_03.py`](snippet_25_03.py)

```python
def timed_report(destination, reuse):
    # Give each timed run the same starting conditions.
    gc.collect()
    start = perf_counter()
    generate_report(destination, reuse)
    return perf_counter() - start


def compare_pages(first, second):
    with fitz.open(first) as a, fitz.open(second) as b:
        if a.page_count != b.page_count:
            return False
        for page_a, page_b in zip(a, b):
            image_a = page_a.get_pixmap(dpi=144, alpha=False)
            image_b = page_b.get_pixmap(dpi=144, alpha=False)
            if (image_a.width, image_a.height, image_a.samples) != (image_b.width, image_b.height, image_b.samples):
                return False
            if page_a.get_text() != page_b.get_text():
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

Build a second, one-page PDF from the actual measurements. Show both middle times, the calculated change, all individual runs and the validation result. The report remains honest even on a computer where reusing notes is not faster.

[`snippet_25_04.py`](snippet_25_04.py)

```python
audit = Document()
page = Page()
audit.append_page(page)
block(page, 0, 0, 595, 113, INK)
label(page, "FIELDNOTES / ENGINEERING", 48, 27, 499, 10, WHITE, True)
label(page, "Less work, same document", 48, 46, 499, 29, WHITE, True)
label(page, "A measured experiment in repeated report generation", 48, 85, 499, 11, WHITE)

for i, (name, value) in enumerate([
    ("PAGES CHECKED", str(PAGES)),
    ("OUTPUT", "IDENTICAL"),
    ("TIME CHANGE", f"{change:.1f}% less" if change >= 0 else f"{-change:.1f}% more"),
]):
    x = 48 + i * 171
    block(page, x, 131, 155, 72, PALE)
    label(page, name, x+12, 144, 136, 9, MUTED, True)
    label(page, value, x+12, 164, 136, 17, INK, True)

label(page, "Median generation time", 48, 231, 499, 18, INK, True)
label(page, "Seconds, including writing each complete report", 48, 260, 499, 11, MUTED)
maximum = max(before, after)
for i, (name, seconds, color) in enumerate([
    ("Fresh chart and paragraphs each page", before, MUTED), ("Reuse the chart and repeated paragraphs", after, TEAL)
]):
    y = 291 + i * 91
    label(page, name, 48, y, 499, 12, INK, True)
    block(page, 48, y+24, round(403*seconds/maximum), 34, color)
    label(page, f"{seconds:.3f}s", 473, y+34, 76, 11, INK, True)

label(page, "The three paired runs", 48, 481, 499, 18, INK, True)
label(page, "RUN", 48, 511, 140, 10, MUTED, True)
label(page, "FRESH (s)", 220, 511, 137, 10, MUTED, True)
label(page, "REUSED (s)", 404, 511, 140, 10, MUTED, True)
for i, (a, b) in enumerate(zip(baseline, optimized), 1):
    y = 535 + (i-1)*32
    block(page, 48, y-4, 499, 29, PALE if i % 2 else WHITE)
    label(page, i, 57, y, 130, 12)
    label(page, f"{a:.3f}", 220, y, 120, 12)
    label(page, f"{b:.3f}", 404, y, 140, 12)
block(page, 48, 655, 499, 113, PALE)
label(page, "VALIDATION", 62, 669, 470, 10, TEAL, True)
Paragraph("Every page in every paired run was compared at 144 DPI. Both the rendered images and extracted text matched exactly. Results reflect this computer and workload; measure your own documents before adopting the change.",
          font_size=12, font_color=INK).paint((62, 842-753, 471, 66), page)
label(page, f"{len(rows)} fictional records  /  3 paired runs  /  local benchmark", 48, 812, 499, 9, MUTED)
PDF.write(what=audit, where_to=HERE / "output.pdf")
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
