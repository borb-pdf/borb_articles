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
