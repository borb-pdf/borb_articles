# ![borb logo](../logo/borb_square_64_64.png) article 20: How to test document-generation software

**Difficulty:** Intermediate  
**Other libraries needed:** `Pillow`  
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
python -m pip install "Pillow"
```

Use the GitHub version of borb described in the [setup instructions](../README.md#get-started) until the recently added features in this example are available in a released package.

Install [Ghostscript](https://ghostscript.com/) and make sure the `gs` command works in your terminal (`gs --version`). Ghostscript turns the test pages into PNG images; Pillow compares the pixels and borb reads all PDF text and creates all PDFs. In a real project, save human-approved reference files in version control and do not regenerate them merely to make a failing test pass. Keep the Ghostscript version, fonts and settings fixed: exact pixel comparisons deliberately detect even small visible differences.

## Build the example step by step

The numbered snippets are consecutive parts of one program. You can paste them into one Python file in order, or run the included `main.py`, which contains all of them.

### Step 1: Choose representative document types

A service statement, delivery note and certificate give our tiny test collection three different types of information. All data is fictional. We use a short record for each example so the reference and candidate documents start with matching inputs.

The `Case` data class groups a short ID, title, descriptive line and value in one record. `frozen=True` prevents accidental reassignment of those fields while we produce the reference and candidate documents. The two directories keep the versions separate, and each pair uses the same filename based on the record's ID. This is a small synthetic test collection, not an instruction to overwrite approved reference documents in a real project.

[`snippet_20_01.py`](snippet_20_01.py)

```python
from pathlib import Path
from dataclasses import dataclass
import csv
import subprocess
from tempfile import TemporaryDirectory
from PIL import Image as PILImage
from borb.pdf import (
    Chunk, Document, FixedColumnWidthTable, GetText, HexColor, Image,
    Page, Paragraph, PDF, Pipeline, SingleColumnLayout, Source, Table,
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

A shared template places the title, reference and key value on a compact page. The single-column layout automatically arranges the elements, and tables give the header and value panel their own coloured backgrounds. The second version deliberately adds extra left padding to the delivery note's value panel and changes the certificate's recorded value. Treat these differences as mistakes that our test tool should find.

`create_example` receives the case, the destination and two optional changes. The Page dimensions describe a small document, and the layout arranges a header table, descriptive text, value table and footer. The `shift` argument changes the value table's left padding, so the delivery candidate moves its panel while keeping the words unchanged. The optional value override changes the certificate text. The loop calls the function twice per case, once without changes and once with the relevant controlled mistake. That ensures that the following checker has both a clean and two visibly different examples.

[`snippet_20_02.py`](snippet_20_02.py)

```python
navy = HexColor("233C46")
teal = HexColor("197C80")
paper = HexColor("F0F6F5")
white = HexColor("FFFFFF")
muted = HexColor("526871")


def create_example(case, path, shift=0, value=None):
    document = Document()
    page = Page(width_in_points=390, height_in_points=265)
    document.append_page(page)
    layout = SingleColumnLayout(
        page, margin_left=20, margin_right=20, margin_top=16, margin_bottom=14,
    )
    header = FixedColumnWidthTable(2, 1, background_color=navy)
    header.append_layout_element(Chunk("OPERATIONS / SAMPLE", font_size=10,
                                       font="Helvetica-Bold", font_color=white))
    header.append_layout_element(Chunk(case.title, font="Helvetica-Bold",
                                       font_size=24, font_color=white))
    layout.append_layout_element(header.no_borders().set_padding_on_all_cells(8, 12, 12, 8))
    layout.append_layout_element(Chunk(case.detail, font_size=11, font_color=muted))

    # Increased left padding simulates a layout regression.
    value_panel = FixedColumnWidthTable(2, 1, padding_left=shift)
    value_panel.append_layout_element(Table.TableCell(
        Chunk("RECORDED VALUE", font="Helvetica-Bold", font_size=10, font_color=muted),
        background_color=paper,
    ))
    value_panel.append_layout_element(Table.TableCell(
        Chunk(value if value is not None else case.value,
              font="Helvetica-Bold", font_size=27, font_color=teal),
        background_color=paper,
    ))
    layout.append_layout_element(value_panel.no_borders().set_padding_on_all_cells(8, 12, 12, 8))
    layout.append_layout_element(Chunk("Synthetic quality check", font_size=9, font_color=muted))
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

`PDF.read` and `Pipeline([Source(), GetText()])` collect the text from each saved file; splitting and joining the text replaces runs of whitespace with single spaces.

To compare appearance separately, `render` starts Ghostscript as a command with an argument list. The PNG device and fixed resolution turn the page into colored pixels, and `check=True` raises an error if Ghostscript fails. The options keep Ghostscript in safer, non-interactive mode, choose a full-color PNG (`png16m`) at 72 dots per inch (`-r72`), and smooth text and shapes consistently. The `%04d` in the output filename is replaced with the page number, such as 0001. It writes into a temporary directory, verifies there is exactly one page, and Pillow loads the picture in RGB mode before the temporary files disappear.

Each pixel has three numbers (red, green and blue), so the comparison advances by three bytes at a time and counts a pixel once if any of its channels differ. Dividing by the number of pixels gives a percentage. Different image sizes count as a visual mismatch.

The last assertion explains the expected test outcomes through pairs of Boolean values: both checks pass, only text passes, then neither passes.

[`snippet_20_03.py`](snippet_20_03.py)

```python
def extracted_text(path):
    document = PDF.read(path)
    if document is None:
        raise ValueError(f"Cannot open {path}")
    pages = Pipeline([Source(), GetText()]).process(document)
    return [" ".join(value.split()) for value in pages.values()]


def render(path):
    with TemporaryDirectory() as temp:
        target = Path(temp) / "page-%04d.png"
        subprocess.run([
            "gs", "-dSAFER", "-dBATCH", "-dNOPAUSE", "-dQUIET",
            "-sDEVICE=png16m", "-r72",
            "-dTextAlphaBits=4", "-dGraphicsAlphaBits=4",
            f"-sOutputFile={target}", str(path.resolve()),
        ], check=True)
        images = sorted(Path(temp).glob("page-*.png"))
        if len(images) != 1:
            raise ValueError("This small example expects one page per file.")
        with PILImage.open(images[0]) as image:
            return image.convert("RGB")


def compare_pixels(first, second):
    if (first.width, first.height) != (second.width, second.height):
        return 100.0
    before, after = first.tobytes(), second.tobytes()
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
    pictures[case.slug] = (before, after)

# Ensure our testing example can recognise the deliberately introduced bugs.
assert [(r["text_ok"], r["visual_ok"]) for r in results] == [
    (True, True), (True, False), (False, False)
], results
```

### Step 4: Summarize the tests in a useful report

The top of the report shows the number of cases and how many pass each check. A summary table and a results table keep numbers aligned and make failures easy to spot, and report the share of changed pixels. The values come directly from our comparison rather than being filled in by hand.

The report summary counts the Boolean pass indicators: in Python True counts as one and False as zero when summed. The results table adds one row for each of the three cases, with separate columns for text, appearance and changed-pixel percentage. The per-check color is chosen from the actual Boolean value. This turns the program's test data into a readable diagnostic rather than presenting a single global pass/fail count.

[`snippet_20_04.py`](snippet_20_04.py)

```python
report = Document()
page = Page()
report.append_page(page)
layout = SingleColumnLayout(
    page, margin_top=36, margin_bottom=36, margin_left=42, margin_right=42,
)
green = HexColor("18765D")
orange = HexColor("AD4B33")

header = FixedColumnWidthTable(3, 1, background_color=navy,
                               padding_left=16, padding_right=16,
                               padding_top=10, padding_bottom=10)
header.append_layout_element(Chunk("DOCUMENT QA  /  REGRESSION CHECK",
                                    font_size=11, font="Helvetica-Bold", font_color=white))
header.append_layout_element(Chunk("Did the documents change?",
                                    font_size=29, font="Helvetica-Bold", font_color=white))
header.append_layout_element(Chunk("Examples generated from a fixed, synthetic test collection",
                                    font_size=11, font_color=white))
layout.append_layout_element(header.no_borders().set_padding_on_all_cells(4, 0, 0, 4))

summary = FixedColumnWidthTable(2, 3, background_color=paper)
for number in (len(results), sum(r["text_ok"] for r in results),
               sum(r["visual_ok"] for r in results)):
    summary.append_layout_element(Chunk(str(number), font="Helvetica-Bold",
                                         font_size=32, font_color=teal))
for label in ("TEST CASES", "TEXT PASSES", "VISUAL PASSES"):
    summary.append_layout_element(Chunk(label, font="Helvetica-Bold",
                                         font_size=10, font_color=muted))
layout.append_layout_element(summary.no_borders().set_padding_on_all_cells(6, 14, 14, 6))

checks = FixedColumnWidthTable(1 + len(results), 4, column_widths=[39, 20, 20, 21])
for label in ("CASE", "TEXT", "LOOK", "PIXELS"):
    checks.append_layout_element(Table.TableCell(
        Chunk(label, font="Helvetica-Bold", font_size=10, font_color=white),
        background_color=navy,
    ))
for index, result in enumerate(results):
    background = paper if index % 2 == 0 else white
    checks.append_layout_element(Table.TableCell(
        Chunk(result["case"].capitalize(), font="Helvetica-Bold",
              font_size=12, font_color=navy), background_color=background,
    ))
    for ok in (result["text_ok"], result["visual_ok"]):
        checks.append_layout_element(Table.TableCell(
            Chunk("PASS" if ok else "FAIL", font="Helvetica-Bold",
                  font_size=11, font_color=green if ok else orange),
            background_color=background,
        ))
    checks.append_layout_element(Table.TableCell(
        Chunk(f'{result["pixel_change"]:.2f}%', font_size=12, font_color=navy),
        background_color=background,
    ))
layout.append_layout_element(checks.no_borders().set_padding_on_all_cells(9, 10, 10, 9))
```

### Step 5: Show readers exactly what went wrong

A two-column table places the rendered delivery notes side by side. Someone can now see the effect of the change, without having to search the original documents manually or position the pictures individually. The caption explains why the change was missed by the text comparison.

The comparison table has two columns and two rows; the top row labels the versions. We retrieve the rendered delivery-note pictures by their case ID and pass the Pillow images to borb's `Image` element. Both use the same display size and border, so the difference remains visible without positioning the images individually. The caption explains how a text-only test missed this problem. Keep the Ghostscript version, fonts and settings fixed when using exact pixel comparisons in real tests.

[`snippet_20_05.py`](snippet_20_05.py)

```python
# The delivery note demonstrates why text checks alone are not sufficient.
layout.append_layout_element(
    Chunk("Spot the layout regression", font="Helvetica-Bold", font_size=21, font_color=navy)
)
comparison = FixedColumnWidthTable(2, 2)
for label, color in (("APPROVED", muted), ("CANDIDATE", orange)):
    comparison.append_layout_element(Chunk(label, font="Helvetica-Bold",
                                            font_size=10, font_color=color))

before, after = pictures["delivery"]
for picture in (before, after):
    comparison.append_layout_element(Image(
        picture, size=(240, 163), border_color=HexColor("C7D3D3"),
        border_width_top=1, border_width_bottom=1,
        border_width_left=1, border_width_right=1,
    ))
layout.append_layout_element(comparison.no_borders().set_padding_on_all_cells(5, 6, 6, 5))

layout.append_layout_element(Paragraph(
    "Both delivery notes contain identical words, but the second layout "
    "shifts the recorded-value panel to the right. A separate visual check "
    "captures that change. The certificate also changes a meaningful word.",
    font_color=navy, font_size=12, margin_top=8,
))

layout.append_layout_element(Paragraph(
    "TEST SCOPE  /  Exact comparisons using the same rendering settings.",
    font_color=muted, font_size=10, margin_top=12,
))
```

### Step 6: Save the report and reusable results

The same test results are written to CSV and attached to the PDF. In a continuous testing process, the results could inform whether a release is accepted; this teaching example instead verifies that all intentionally introduced failures are recognised.

`DictWriter` derives the CSV column names from the result dictionaries and writes the same rows the report uses. The saved CSV bytes become an attachment, giving automated tooling and human readers two ways of using the result. The terminal message confirms that the intended differences were detected; the failed checks printed in the PDF are expected. In production, a separate test runner could fail the build when a candidate differs unexpectedly.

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
