# ![borb logo](../logo/borb_square_64_64.png) article 02: The self-contained audit evidence pack

**Difficulty:** Intermediate  
**Other libraries needed:** None (Python standard library only)  
**Time to complete:** 25–35 minutes  
**What you will learn:** file attachments, audit evidence, file checksums, clickable contents, document packaging, read-back verification

## What we are going to build

When a fictional company closes a supplier-payment review, the reviewer needs to assemble the evidence with a clear record of what was examined. A folder of loose files is easy to separate from the summary, and emailing the same supporting documents back and forth causes confusion.

We'll create a three-page review pack with a clickable front-page index, findings, and an evidence register. It contains the original fictional purchase, approval and reconciliation records as separate attached files. A checksum (a short fingerprint of a file) helps the reader verify that the source record has not changed.

## Preview

![Preview of the PDF created by the example](preview.png)

[Download the finished PDF](output.pdf).

## Before you start

Install borb using the [repository setup instructions](../README.md#get-started).

## Build the example step by step

The numbered snippets are consecutive parts of one program. You can paste them into one Python file in order, or run the included `main.py`, which contains all of them.

### Step 1: Collect the review records

For this demonstration, three fictional records represent a purchase register, an approval note and a bank reconciliation. In a real project, collect the approved source records before running the script. Keep the original file bytes rather than reformatting the evidence.

[`snippet_02_01.py`](snippet_02_01.py)

```python
import csv
import hashlib
from pathlib import Path
from borb.pdf import Document, Page, PDF, Chunk, Paragraph, Shape, HexColor, Heading, TableOfContents, UsageStatistics

UsageStatistics.opt_out()
HERE = Path(__file__).resolve().parent
evidence = [
    ("E01", "purchase-register.csv", "Purchase ledger", "Finance operations"),
    ("E02", "approval-note.txt", "Approval record", "Procurement"),
    ("E03", "reconciliation.csv", "Bank reconciliation", "Treasury"),
]
files = {name: (HERE / name).read_bytes() for _, name, _, _ in evidence}
checksums = {name: hashlib.sha256(data).hexdigest() for name, data in files.items()}
with (HERE / "purchase-register.csv").open(newline="", encoding="utf-8") as fp:
    purchases = list(csv.DictReader(fp))
with (HERE / "reconciliation.csv").open(newline="", encoding="utf-8") as fp:
    reconciliation = list(csv.DictReader(fp))
ledger_total = sum(int(row["amount_cents"]) for row in purchases)
bank_total = sum(int(row["amount_cents"]) for row in reconciliation)
assert {row["purchase_id"] for row in purchases} == {row["purchase_id"] for row in reconciliation}
assert ledger_total == bank_total
```

### Step 2: Create the pack and its visual design

Use three pages: a special contents page, a record of the checks and an evidence register. A common header and footer make the pack easy to recognize even if someone prints individual pages. We use a calm navy and gold color scheme and the same placement helpers throughout.

[`snippet_02_02.py`](snippet_02_02.py)

```python
INK, MUTED, ACCENT, LIGHT, PAPER = "1A314B", "687B91", "9C7538", "E9EFEF", "FFFFFF"
W, H = 595, 842

def box(page, x, top, width, height, color):
    Shape(
        coordinates=[(0, 0), (width, 0), (width, height), (0, height), (0, 0)],
        fill_color=HexColor(color), stroke_color=None,
    ).paint((x, H - top - height, width, height), page)


def label(page, value, x, top, width, size=11, color=INK, bold=False):
    text = Chunk(str(value), font="Helvetica-Bold" if bold else "Helvetica",
                 font_color=HexColor(color), font_size=size)
    text_width, text_height = text.get_size((width, 100))
    assert text_width <= width, f"Text too wide: {value}"
    text.paint((x, H - top - text_height, width, text_height), page)


def paragraph(page, value, x, top, width, size=11, color=INK):
    text = Paragraph(value, font_size=size, font_color=HexColor(color))
    _, height = text.get_size((width, 200))
    text.paint((x, H - top - height, width, height), page)
    return height

document = Document()
cover = TableOfContents(width_in_points=W, height_in_points=H,
                        table_of_contents_title="Evidence pack | Contents",
                        table_of_contents_font_color=HexColor(INK),
                        table_of_contents_font_size=24)
checks = Page(width_in_points=W, height_in_points=H)
register = Page(width_in_points=W, height_in_points=H)
pages = [cover, checks, register]
for page in pages:
    document.append_page(page)


def decorate_frame(page, index):
    box(page, 0, 0, W, 73, INK)
    label(page, "NORTHSTAR OPERATIONS   /   INTERNAL REVIEW", 34, 28, 527, 11, "FFFFFF", True)
    box(page, 34, 790, 527, 2, "DFE6EC")
    label(page, "DEMONSTRATION ONLY  |  Fictional company and records", 34, 808, 460, 9, MUTED)
    label(page, f"{index:02} / 03", 515, 808, 46, 9, MUTED)


def section_heading(page, title):
    heading = Heading(title, font_size=27, font_color=HexColor(INK), outline_level=0,
                      padding_top=1, padding_bottom=1)
    _, height = heading.get_size((527, 100))
    heading.paint((34, H - 111 - height, 527, height), page)
```

### Step 3: Build a clickable overview

Prepare the cover’s extra design: a short summary of the scope and a list of the records. The library will fill in the clickable contents as we paint the headings on the following pages. We will apply these cover decorations once those headings are complete, so they remain in the final cover.

[`snippet_02_03.py`](snippet_02_03.py)

```python
def decorate_cover():
    label(cover, "Supplier payment sample | December 2026", 34, 242, 527, 14, MUTED)
    box(cover, 34, 280, 527, 118, "EAF1F7")
    label(cover, "REVIEW SCOPE", 49, 297, 497, 10, ACCENT, True)
    label(cover, f"{len(purchases)} purchases  /  ${ledger_total / 100:,.2f}", 49, 322, 497, 26, INK, True)
    paragraph(cover, "The demonstration reconciles purchase records against the bank list and preserves the records reviewed.",
              49, 358, 497, 11, MUTED)
    label(cover, "Supporting records", 34, 433, 527, 20, INK, True)
    for i, (identifier, filename, description, owner) in enumerate(evidence):
        top = 471 + i * 34
        box(cover, 34, top, 527, 30, "F1F4F7")
        box(cover, 34, top, 4, 30, ACCENT)
        label(cover, identifier + "  |  " + description, 48, top + 8, 499, 12, INK, True)
    box(cover, 34, 607, 527, 109, INK)
    label(cover, "ALL 3 RECORDS ARE ATTACHED", 50, 628, 495, 12, "F5CA79", True)
    paragraph(cover, "Open the attachments panel in your PDF viewer to save the purchase register, approval note and reconciliation. Their fingerprints are listed in the evidence register.",
              50, 656, 495, 12, "FFFFFF")
```

### Step 4: Explain the checks and list every attachment

Show which purchase records match the list from the bank, report the total from each, and identify every attachment by its file name and fingerprint. Use Heading for the two page titles, then refresh the cover so every section appears in the clickable contents. Finish by decorating the pages. This is a simple demonstration of a review checklist, not a financial or legal audit certification.

[`snippet_02_04.py`](snippet_02_04.py)

```python
section_heading(checks, "Checks and observations")
label(checks, "Ledger total", 34, 158, 250, 12, MUTED, True)
label(checks, f"${ledger_total / 100:,.2f}", 34, 181, 250, 25, INK, True)
label(checks, "Bank list total", 310, 158, 250, 12, MUTED, True)
label(checks, f"${bank_total / 100:,.2f}", 310, 181, 250, 25, INK, True)
bank_by_id = {row["purchase_id"]: int(row["amount_cents"]) for row in reconciliation}
for i, purchase in enumerate(purchases):
    top = 244 + i * 56
    matched = int(purchase["amount_cents"]) == bank_by_id[purchase["purchase_id"]]
    box(checks, 34, top, 527, 48, "EAF1F7" if i % 2 == 0 else "F5F6F8")
    label(checks, purchase["purchase_id"], 48, top + 7, 90, 13, INK, True)
    label(checks, purchase["supplier"], 150, top + 7, 210, 13, INK)
    label(checks, f"${int(purchase['amount_cents']) / 100:,.2f}", 380, top + 7, 160, 13)
    label(checks, "Matched amount" if matched else "Investigate amount", 150, top + 27, 375, 10, ACCENT)
paragraph(checks, "The approval note records the sample selection and reviewer. A real review would also check dates, source completeness and company-specific rules.",
          34, 478, 527, 12)

section_heading(register, "Evidence register")
for i, (identifier, filename, description, owner) in enumerate(evidence):
    top = 175 + i * 166
    box(register, 34, top, 527, 151, "F1F4F7")
    label(register, f"{identifier}  |  {description}", 48, top + 13, 499, 15, INK, True)
    label(register, filename, 48, top + 43, 499, 12, INK)
    label(register, f"Owner: {owner}  |  {len(files[filename])} bytes", 48, top + 63, 499, 11, MUTED)
    label(register, "SHA-256 fingerprint", 48, top + 89, 499, 10, ACCENT, True)
    label(register, checksums[filename][:32], 48, top + 107, 499, 10, MUTED)
    label(register, checksums[filename][32:], 48, top + 124, 499, 10, MUTED)
# The two headings add clickable entries to the contents page.
cover.refresh(document)
decorate_cover()
for index, page in enumerate(pages, 1):
    decorate_frame(page, index)
```

### Step 5: Save the package and verify its evidence

Attach each original file, write the pack, then open it again with borb. Recompute the file fingerprints from the extracted attachments. This checks that the records inside the pack match the records we read at the beginning.

[`snippet_02_05.py`](snippet_02_05.py)

```python
for filename, data in files.items():
    document.append_file(filename, data)
output = HERE / "output.pdf"
PDF.write(what=document, where_to=output)
restored = PDF.read(output)
assert restored is not None and restored.get_number_of_pages() == 3
saved_files = restored.get_files()
assert saved_files == files
for filename, data in saved_files.items():
    assert hashlib.sha256(data).hexdigest() == checksums[filename]
print("Saved and checked three attached evidence files.")
```

## Run the complete example

From this article’s directory, run:

```bash
python main.py
```

Open `output.pdf`. The index lets you navigate to the checks and evidence register. The example verifies the three attached files against their inputs after writing. The amounts are fictional, and the pack is not an audit opinion.

## Take it further

Add a signed-off reviewer field or include further evidence types such as images and PDF records. Generate a separate pack for each project rather than mixing unrelated reviews.

## Want to learn more?

If you want to learn more, check out the [borb examples](https://github.com/borb-pdf/borb_examples), the [borb source code](https://github.com/borb-pdf/borb), and the [other articles in this collection](../README.md).
