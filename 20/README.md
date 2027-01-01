# ![borb logo](../logo/borb_square_64_64.png) article 20: How to test document-generation software

**Difficulty:** Intermediate  
**Other libraries needed:** `PyMuPDF==1.26.6`, `Pillow`  
**Time to complete:** 35–45 minutes  
**What you will learn:** regression testing, document generation, text comparison, visual comparison, test fixtures, automated reports

## What we are going to build

A team has automated the generation of delivery notes, service statements and training certificates. Each time they update their templates or libraries, a document could change accidentally. Comparing the words alone is not enough: a panel might shift, or an important number could disappear from sight.

We will build a small quality-checking tool for three fictional documents. We create an approved set of reference files and deliberately introduce two controlled differences in a second set, then compare both the text and the rendered appearance. A one-page report explains which checks passed and visually shows one of the layout changes.

## Preview

![Preview of the PDF created by the example](preview.png)

[Download the finished PDF](output.pdf).

## Before you start

Install borb using the [repository setup instructions](../README.md#get-started).

Install the extra libraries used in this example:

```bash
python -m pip install "PyMuPDF==1.26.6" "Pillow"
```

PyMuPDF (the version used to test this article is pinned) renders the test pages as images; Pillow lets borb include those images in the results report. In a real project, save human-approved reference files in version control and do not regenerate them merely to make a failing test pass. Keep the rendering version, fonts and settings fixed: exact pixel comparisons deliberately detect even small visible differences.

## Build the example step by step

The numbered snippets are consecutive parts of one program. You can paste them into one Python file in order, or run the included `main.py`, which contains all of them.

### Step 1: Choose representative document types

A service statement, delivery note and certificate give our tiny test collection three different types of information. All data is fictional. We use a short record for each example so the reference and candidate documents start with matching inputs.

[`snippet_20_01.py`](snippet_20_01.py)

```python
from pathlib import Path
from dataclasses import dataclass
import csv
import fitz
from borb.pdf import (
    Chunk, Document, HexColor, Image, Page, Paragraph, PDF, Shape,
    Pipeline, Source, GetText,
)

folder = Path(__file__).resolve().parent
reference_dir = folder / "reference"
candidate_dir = folder / "candidate"
reference_dir.mkdir(exist_ok=True)
candidate_dir.mkdir(exist_ok=True)

# This modest, fully synthetic corpus represents three document layouts.
@dataclass(frozen=True)
class Case:
    slug: str
    title: str
    detail: str
    value: str


cases = [
    Case("statement", "Service statement", "Reference ST-1002", "EUR 1,250.00"),
    Case("delivery", "Delivery note", "Reference DN-1003", "24 units"),
    Case("certificate", "Training certificate", "Reference TR-1004", "Completed"),
]
```

### Step 2: Create approved examples and intentionally broken copies

A shared template places the title, reference and key value on a compact page. The second version deliberately shifts the delivery note's value panel and changes the certificate's recorded value. Treat these differences as mistakes that our test tool should find.

[`snippet_20_02.py`](snippet_20_02.py)

```python
navy = HexColor("233C46")
teal = HexColor("197C80")
paper = HexColor("F0F6F5")
white = HexColor("FFFFFF")
muted = HexColor("526871")


def rectangle(page, x, y, w, h, color):
    Shape(
        coordinates=[(0, 0), (w, 0), (w, h), (0, h), (0, 0)],
        fill_color=color,
    ).paint((x, y, w, h), page)


def text(page, value, x, y, w, size=12, color=navy, bold=False):
    Chunk(
        value, font_size=size, font_color=color,
        font="Helvetica-Bold" if bold else "Helvetica",
    ).paint((x, y, w, size + 8), page)


def create_example(case, path, shift=0, value=None):
    document = Document()
    page = Page(width_in_points=390, height_in_points=265)
    document.append_page(page)
    rectangle(page, 0, 0, 390, 265, paper)
    rectangle(page, 0, 180, 390, 85, navy)
    text(page, "OPERATIONS    /    SAMPLE", 20, 230, 350, 10, white, True)
    text(page, case.title, 20, 193, 350, 24, white, True)
    text(page, case.detail, 20, 146, 350, 11, muted)

    rectangle(page, 20 + shift, 40, 350 - shift, 89, white)
    rectangle(page, 20 + shift, 40, 6, 89, teal)
    text(page, "RECORDED VALUE", 32 + shift, 102, 300, 10, muted, True)
    text(page, value if value is not None else case.value,
         32 + shift, 52, 300, 27, teal, True)
    text(page, "Synthetic quality check", 20, 13, 350, 9, muted)
    PDF.write(what=document, where_to=path)


for case in cases:
    create_example(case, reference_dir / f"{case.slug}.pdf")
    # Emulate two bugs in the candidate version, not in the reference.
    create_example(
        case, candidate_dir / f"{case.slug}.pdf",
        shift=36 if case.slug == "delivery" else 0,
        value="Incomplete" if case.slug == "certificate" else None,
    )
```

### Step 3: Compare text and appearance independently

Read both saved files with borb and compare their text, ignoring extra spaces. Separately, turn the pages into pictures and count how many pixels differ. These two checks complement each other: matching words can still be placed differently. The assertions make sure our deliberate mistakes were actually detected.

[`snippet_20_03.py`](snippet_20_03.py)

```python
def extracted_text(path):
    document = PDF.read(path)
    if document is None:
        raise ValueError(f"Cannot open {path}")
    pages = Pipeline([Source(), GetText()]).process(document)
    return [" ".join(value.split()) for value in pages.values()]


def render(path):
    with fitz.open(path) as document:
        if len(document) != 1:
            raise ValueError("This small example expects one page per file.")
        return document[0].get_pixmap(matrix=fitz.Matrix(1, 1), alpha=False)


def compare_pixels(first, second):
    if (first.width, first.height) != (second.width, second.height):
        return 100.0
    before, after = first.samples, second.samples
    changed = sum(
        before[i:i + 3] != after[i:i + 3]
        for i in range(0, len(before), 3)
    )
    return changed / (first.width * first.height) * 100


results = []
pictures = {}
for case in cases:
    reference_path = reference_dir / f"{case.slug}.pdf"
    candidate_path = candidate_dir / f"{case.slug}.pdf"
    reference_text = extracted_text(reference_path)
    candidate_text = extracted_text(candidate_path)
    before, after = render(reference_path), render(candidate_path)
    difference = compare_pixels(before, after)
    results.append({
        "case": case.slug,
        "text_ok": reference_text == candidate_text,
        "pixel_change": difference,
        "visual_ok": difference == 0,
    })
    pictures[case.slug] = (before.tobytes("png"), after.tobytes("png"))

# Ensure our testing example can recognise the deliberately introduced bugs.
assert [(r["text_ok"], r["visual_ok"]) for r in results] == [
    (True, True), (True, False), (False, False)
], results
```

### Step 4: Summarize the tests in a useful report

The top of the report shows the number of cases and how many pass each check. A compact results list makes failures easy to spot, and reports the share of changed pixels. The values come directly from our comparison rather than being filled in by hand.

[`snippet_20_04.py`](snippet_20_04.py)

```python
report = Document()
page = Page()
report.append_page(page)
green = HexColor("18765D")
orange = HexColor("AD4B33")

rectangle(page, 0, 0, 595, 842, paper)
rectangle(page, 0, 705, 595, 137, navy)
text(page, "DOCUMENT QA    /    REGRESSION CHECK", 42, 792, 511, 11, white, True)
text(page, "Did the documents change?", 42, 743, 511, 30, white, True)
text(page, "Examples generated from a fixed, synthetic test collection", 42, 714, 511, 11, white)

for x, number, label in [
    (42, len(results), "TEST CASES"),
    (217, sum(r["text_ok"] for r in results), "TEXT PASSES"),
    (392, sum(r["visual_ok"] for r in results), "VISUAL PASSES"),
]:
    rectangle(page, x, 591, 161, 91, white)
    text(page, str(number), x + 12, 629, 135, 32, teal, True)
    text(page, label, x + 12, 602, 145, 10, muted, True)

rectangle(page, 42, 439, 511, 136, white)
text(page, "CASE", 54, 550, 170, 10, muted, True)
text(page, "TEXT", 247, 550, 90, 10, muted, True)
text(page, "LOOK", 343, 550, 90, 10, muted, True)
text(page, "PIXELS", 442, 550, 110, 10, muted, True)

for i, result in enumerate(results):
    y = 520 - i * 31
    text(page, result["case"].capitalize(), 54, y, 170, 12, navy, True)
    for x, ok in [(247, result["text_ok"]), (343, result["visual_ok"])]:
        text(page, "PASS" if ok else "FAIL", x, y, 80, 11, green if ok else orange, True)
    text(page, f'{result["pixel_change"]:.2f}%', 442, y, 100, 12, navy)
```

### Step 5: Show readers exactly what went wrong

Place the two rendered delivery notes side by side. Someone can now see the effect of the change, without having to search the original documents manually. The caption explains why the change was missed by the text comparison.

[`snippet_20_05.py`](snippet_20_05.py)

```python
# The delivery note demonstrates why text checks alone are not sufficient.
text(page, "Spot the layout regression", 42, 391, 511, 22, navy, True)
text(page, "APPROVED", 42, 361, 246, 10, muted, True)
text(page, "CANDIDATE", 307, 361, 246, 10, orange, True)

before, after = pictures["delivery"]
Image(before, size=(246, 167)).paint((42, 176, 246, 167), page)
Image(after, size=(246, 167)).paint((307, 176, 246, 167), page)

Paragraph(
    "Both delivery notes contain identical words, but the second layout "
    "shifts the recorded-value panel to the right. A separate visual check "
    "captures that change. The certificate also changes a meaningful word.",
    font_color=navy, font_size=12,
).paint((42, 89, 511, 78), page)

text(page, "TEST SCOPE", 42, 53, 511, 10, muted, True)
text(page, "Exact comparisons using one pinned rendering environment.", 42, 29, 511, 10, muted)
```

### Step 6: Save the report and reusable results

The same test results are written to CSV and attached to the PDF. In a continuous testing process, the results could inform whether a release is accepted; this teaching example instead verifies that all intentionally introduced failures are recognised.

[`snippet_20_06.py`](snippet_20_06.py)

```python
csv_path = folder / "test-results.csv"
with csv_path.open("w", newline="", encoding="utf-8") as handle:
    writer = csv.DictWriter(handle, fieldnames=list(results[0]))
    writer.writeheader()
    writer.writerows(results)

report.append_file(csv_path.name, csv_path.read_bytes())
PDF.write(what=report, where_to=folder / "output.pdf")
print("Detected the intended text and layout regressions.")
print(f"Results saved in {csv_path.name} and output.pdf")
```

## Run the complete example

From this article’s directory, run:

```bash
python main.py
```

Open output.pdf and inspect the side-by-side reference and candidate. The statement passes both checks, the delivery note passes text but fails visual comparison, and the certificate fails both. The exact changed-pixel percentages depend on the rendering environment. The reference and candidate PDFs and test-results.csv are regenerated on every run.

## Take it further

Replace the synthetic notes with an approved collection of documents from your own software. Keep those approved files fixed while generating new candidates, add document-specific checks for required values, and run the comparison whenever you update your templates or dependencies.

## Want to learn more?

If you want to learn more, check out the [borb examples](https://github.com/borb-pdf/borb_examples), the [borb source code](https://github.com/borb-pdf/borb), and the [other articles in this collection](../README.md).
