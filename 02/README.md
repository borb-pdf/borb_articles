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

Use the GitHub version of borb described in the [setup instructions](../README.md#get-started) until the recently added features in this example are available in a released package.

## Build the example step by step

The numbered snippets are consecutive parts of one program. You can paste them into one Python file in order, or run the included `main.py`, which contains all of them.

### Step 1: Collect the review records

For this demonstration, three fictional records represent a purchase register, an approval note and a bank reconciliation. In a real project, collect the approved source records before running the script. Keep the original file bytes rather than reformatting the evidence.

Each item in `evidence` has four parts: an identifier, filename, description and responsible team. The first dictionary comprehension opens each file and maps its name to its bytes. The second uses SHA-256 to produce a short, repeatable identifier for those exact bytes; even a tiny edit should change that fingerprint. We independently read the two CSV tables and add amounts in whole cents. Comparing the sets of purchase IDs and the totals is a starting point, not the entire review. We compare amounts record by record in step 3.

[`snippet_02_01.py`](snippet_02_01.py)

```python
import csv
import hashlib
from pathlib import Path
from borb.pdf import (
    Document, Page, PDF, Paragraph, HexColor, Heading, TableOfContents,
    SingleColumnLayout, FixedColumnWidthTable, Table,
)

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

Use three pages: a special contents page, a record of the checks and an evidence register. A common header and SingleColumnLayout keep the two sections consistent. Heading makes each section appear in the contents list automatically.

Unlike an ordinary `Page`, a `TableOfContents` is designed to collect headings from the document. Put all three pages into the document in their final order first. The `review_section` function creates a layout for the page it receives, adds the same brand line, and creates a `Heading` at outline level 0. A heading looks like text but also supplies a navigation entry. Returning the layout lets the next step keep adding content on that same page.

[`snippet_02_02.py`](snippet_02_02.py)

```python
INK = HexColor("1A314B")
MUTED = HexColor("687B91")
ACCENT = HexColor("9C7538")
LIGHT = HexColor("EAF1F7")

document = Document()
cover = TableOfContents(
    table_of_contents_title="Northstar | Evidence pack",
    table_of_contents_font_color=INK,
    table_of_contents_font_size=25,
)
checks = Page()
register = Page()
for page in (cover, checks, register):
    document.append_page(page)


def review_section(page, title):
    layout = SingleColumnLayout(page, margin_top=44, margin_bottom=40)
    layout.append_layout_element(Paragraph(
        "NORTHSTAR OPERATIONS   /   INTERNAL REVIEW",
        font="Helvetica-Bold", font_size=10, font_color=ACCENT,
        margin_bottom=8,
    ))
    layout.append_layout_element(Heading(
        title, font_size=27, font_color=INK, outline_level=0, margin_top=8,
    ))
    return layout
```

### Step 3: Report the checks

Put the ledger total and bank total side by side using a small table. A second table lists each purchase alongside its amount and match status. The result is a simple demonstration of a review checklist, not a financial or legal audit certification.

The first table fills its top row with labels and the second with the corresponding amounts. Dividing by 100 changes cents into dollars for display, and `:,.2f` keeps two decimal places. `bank_by_id` is a lookup dictionary, so the purchase loop can find the matching bank amount without searching every row again. Each result is four cells, one per value in the tuple. A mismatch becomes Investigate rather than being hidden by a matching overall total. The sample assumes unique purchase IDs in both lists.

[`snippet_02_03.py`](snippet_02_03.py)

```python
layout = review_section(checks, "Checks and observations")
totals = FixedColumnWidthTable(number_of_rows=2, number_of_columns=2,
                              background_color=LIGHT)
for label in ("LEDGER TOTAL", "BANK LIST TOTAL"):
    totals.append_layout_element(Paragraph(
        label, font="Helvetica-Bold", font_size=10, font_color=MUTED,
    ))
for total in (ledger_total, bank_total):
    totals.append_layout_element(Paragraph(
        f"${total / 100:,.2f}", font="Helvetica-Bold", font_size=25, font_color=INK,
    ))
totals.no_borders().set_padding_on_all_cells(8, 12, 12, 8)
layout.append_layout_element(totals)

bank_by_id = {row["purchase_id"]: int(row["amount_cents"]) for row in reconciliation}
table = FixedColumnWidthTable(
    number_of_rows=len(purchases) + 1, number_of_columns=4,
    column_widths=[2, 4, 3, 3],
)
for title in ("ID", "SUPPLIER", "AMOUNT", "RESULT"):
    table.append_layout_element(Table.TableCell(
        Paragraph(title, font_size=10, font="Helvetica-Bold",
                  font_color=HexColor("FFFFFF")),
        background_color=INK,
    ))
for index, purchase in enumerate(purchases):
    amount = int(purchase["amount_cents"])
    matched = amount == bank_by_id[purchase["purchase_id"]]
    values = (purchase["purchase_id"], purchase["supplier"],
              f"${amount / 100:,.2f}", "Matched" if matched else "Investigate")
    for value in values:
        table.append_layout_element(Table.TableCell(
            Paragraph(value, font_size=11, font_color=INK),
            background_color=LIGHT if index % 2 == 0 else HexColor("F5F6F8"),
        ))
table.no_borders().set_padding_on_all_cells(9, 8, 8, 9)
layout.append_layout_element(table)
layout.append_layout_element(Paragraph(
    "The approval note records the sample selection and reviewer. "
    "A real review would also check dates, source completeness and company-specific rules.",
    font_color=MUTED,
))
```

### Step 4: List every attachment and complete the contents page

Identify every supporting file by its name, owner and fingerprint. Use one small table per record to keep its information together. Once the headings are in place, refresh the clickable contents list and add the scope summary below it using a page layout. For this two-entry demonstration, leave extra top margin for the list.

For each item we create one card with four text rows and a colored left border. `len(files[filename])` gives the original file size; the hash is printed in a fixed-width font so it is easier to compare.

When all the headings have been added, `cover.refresh(document)` updates the contents and page links. The second layout starts further down the cover using its top margin (not manual coordinates); if you add more sections, allow more room for the contents or leave it on a separate page.

[`snippet_02_04.py`](snippet_02_04.py)

```python
layout = review_section(register, "Evidence register")
for identifier, filename, description, owner in evidence:
    card = FixedColumnWidthTable(
        number_of_rows=4, number_of_columns=1, background_color=LIGHT,
        border_color=ACCENT, border_width_left=3,
        padding_top=10, padding_bottom=10, padding_left=12, padding_right=12,
    )
    card.append_layout_element(Paragraph(
        f"{identifier}  |  {description}", font="Helvetica-Bold",
        font_size=15, font_color=INK,
    ))
    card.append_layout_element(Paragraph(
        filename, font_size=12, font_color=INK,
    ))
    card.append_layout_element(Paragraph(
        f"Owner: {owner}  |  {len(files[filename])} bytes",
        font_size=11, font_color=MUTED,
    ))
    card.append_layout_element(Paragraph(
        f"SHA-256 fingerprint: {checksums[filename]}",
        font="Courier", font_size=9, font_color=MUTED,
    ))
    card.no_borders().set_padding_on_all_cells(3, 0, 0, 3)
    layout.append_layout_element(card)

# The headings on pages 2 and 3 fill the clickable contents page.
cover.refresh(document)

# Leave room at the top for this example's two-entry contents list.
layout = SingleColumnLayout(cover, margin_top=225, margin_bottom=40)
layout.append_layout_element(Paragraph(
    "Supplier payment sample | December 2026", font_size=13, font_color=MUTED,
))
layout.append_layout_element(Paragraph(
    "REVIEW SCOPE", font="Helvetica-Bold", font_size=10,
    font_color=ACCENT, margin_bottom=5,
))
layout.append_layout_element(Paragraph(
    f"{len(purchases)} purchases  /  ${ledger_total / 100:,.2f}",
    font="Helvetica-Bold", font_size=26, font_color=INK,
    margin_top=5, margin_bottom=5,
))
layout.append_layout_element(Paragraph(
    "The demonstration reconciles purchase records against the bank list "
    "and preserves the records reviewed.", font_color=MUTED, margin_top=5,
))
layout.append_layout_element(Paragraph(
    "Supporting records", font="Helvetica-Bold", font_size=18, font_color=INK,
))
table = FixedColumnWidthTable(number_of_rows=len(evidence), number_of_columns=2,
                              column_widths=[1, 5], background_color=LIGHT)
for identifier, filename, description, owner in evidence:
    table.append_layout_element(Paragraph(identifier, font="Helvetica-Bold",
                                          font_color=ACCENT))
    table.append_layout_element(Paragraph(description, font_color=INK))
table.no_borders().set_padding_on_all_cells(8, 10, 10, 8)
layout.append_layout_element(table)
layout.append_layout_element(Paragraph(
    "All three records are attached. Open the attachments panel in your PDF "
    "viewer to save the purchase register, approval note and reconciliation. "
    "Their fingerprints are listed in the evidence register.",
    font_color=HexColor("FFFFFF"), background_color=INK, padding_top=12,
    padding_bottom=12, padding_left=12, padding_right=12,
))
layout.append_layout_element(Paragraph(
    "DEMONSTRATION ONLY  |  Fictional company and records",
    font_size=9, font_color=MUTED,
))
```

### Step 5: Save the package and verify its evidence

Attach each original file, write the pack, then open it again with borb. Recompute the file fingerprints from the extracted attachments. This checks that the records inside the pack match the records we read at the beginning.

The attachment loop walks the filename-to-bytes dictionary and adds its entries to the document. Writing does not change the original evidence files. Reopening the report is a different check from inspecting the in-memory document: it confirms the attachments actually survived saving. Dictionary equality checks both filenames and contents; recalculating the hashes demonstrates how someone receiving the report can check its evidence against the printed fingerprints. A hash is not a signature and does not prove who originally created the file.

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
