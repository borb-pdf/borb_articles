# ![borb logo](../logo/borb_square_64_64.png) article 15: Assemble an executive board meeting pack with Python

**Difficulty:** Intermediate  
**Other libraries needed:** None (Python standard library only)  
**Time to complete:** 30–40 minutes  
**What you will learn:** document assembly, meeting agendas, performance reports, page navigation, file attachments, CSV

## What we are going to build

Every month a board secretary needs to collect meeting agendas, reports and supporting papers from different teams. The result should be consistent and convenient to read, with a way to jump straight to each decision. In this example we assemble a fictional logistics company's six-page meeting pack, including a cover, clickable contents, agenda, operating summary, investment decision and supporting cost estimate. The original estimate and spreadsheet data are attached for review.

## Preview

![Preview of the PDF created by the example](preview.png)

[Download the finished PDF](output.pdf).

## Before you start

Install borb using the [repository setup instructions](../README.md#get-started).

## Build the example step by step

The numbered snippets are consecutive parts of one program. You can paste them into one Python file in order, or run the included `main.py`, which contains all of them.

### Step 1: Gather the meeting material

Start with the meeting date, agenda, performance figures and estimated costs. Calculate the investment amount from the individual lines, rather than entering the total separately.

[`snippet_15_01.py`](snippet_15_01.py)

```python
from pathlib import Path
import csv

from borb.pdf import (
    Document, Heading, HexColor, Paragraph, Page, PDF, Shape, TableOfContents,
)

HERE = Path(__file__).resolve().parent
W, H = 595, 842
INK = "21354C"
MUTED = "62748A"
ACCENT = "A96836"
PALE = "F4EEE5"
WHITE = "FFFFFF"

meeting_date = "Monday, 15 February 2027"
agenda = [
    ("09:00", "Consent and action register", "Chair", "5 min"),
    ("09:05", "Operating performance", "Finance", "15 min"),
    ("09:20", "Capacity proposal", "Operations", "20 min"),
    ("09:40", "Other business", "All", "10 min"),
]
measures = [
    ("Orders dispatched", 920, 1000, "orders"),
    ("On-time deliveries", 96, 95, "%"),
    ("Customer satisfaction", 89, 90, "%"),
]
costs = [
    ("Packing station", 12000),
    ("Installation", 2200),
    ("Training", 1800),
    ("Contingency", 1600),
]
requested_budget = sum(value for _, value in costs)
assert requested_budget == 17600
```

### Step 2: Create a consistent visual style

Give each page the same colors, headings, footer and table design. The small drawing functions place elements using distances from the left and top of the page. Section headings will also appear in the contents list.

[`snippet_15_02.py`](snippet_15_02.py)

```python
def block(page, x, top, width, height, color):
    Shape(
        coordinates=[(0, 0), (width, 0), (width, height),
                     (0, height), (0, 0)],
        fill_color=HexColor(color),
        stroke_color=None,
    ).paint((x, H - top - height, width, height), page)


def text(page, value, x, top, width, size=12, color=INK, bold=False,
         font=None):
    item = Paragraph(
        value, font_size=size, font_color=HexColor(color),
        font=font or ("Helvetica-Bold" if bold else "Helvetica"),
        multiplied_leading=1.35,
    )
    _, height = item.get_size((width, 500))
    item.paint((x, H - top - height, width, height), page)


def new_page(document):
    page = Page(width_in_points=W, height_in_points=H)
    document.append_page(page)
    return page


def branded_header(page, section, number):
    block(page, 0, 0, W, 9, INK)
    text(page, "R I D G E W A Y   /   B O A R D", 40, 24, 515, 10, INK, True)
    text(page, section, 40, 46, 515, 10, MUTED)
    block(page, 40, 779, 515, 1, ACCENT)
    text(page, f"FICTIONAL BOARD MATERIAL   |   {meeting_date}   |   {number}",
         40, 790, 515, 9, MUTED)


def section_heading(page, title, top=85):
    Heading(
        title, outline_level=0, font_size=25,
        font_color=HexColor(INK),
    ).paint((40, H - top - 48, 515, 48), page)


def show_rows(page, headers, rows, x_positions, widths, top):
    block(page, 40, top, 515, 31, INK)
    for x, width, value in zip(x_positions, widths, headers):
        text(page, str(value), x, top + 8, width, 10, WHITE, True)
    for i, row in enumerate(rows):
        y = top + 31 + 34 * i
        block(page, 40, y, 515, 34, "F0F3F4" if i % 2 == 0 else WHITE)
        for x, width, value in zip(x_positions, widths, row):
            text(page, str(value), x, y + 9, width, 11)
```

### Step 3: Prepare the supporting documents

Simulate a cost estimate prepared by the operations team and a spreadsheet supplied by finance. Save them as separate files so they can be incorporated later, just as real meeting papers would be.

[`snippet_15_03.py`](snippet_15_03.py)

```python
# Create a supporting paper as a separate document, as an operations team might.
appendix = Document()
appendix_page = new_page(appendix)
branded_header(appendix_page, "OPERATIONS ESTIMATE / SUPPLIER BREAKDOWN", "A1")
# Leave a space above the table for the final board pack heading.
text(appendix_page, "Indicative estimate for the proposed packing station.",
     40, 150, 515, 12, MUTED)
show_rows(
    appendix_page, ("Cost item", "Amount (EUR)"),
    [(item, f"{value:,}") for item, value in costs],
    (52, 420), (340, 120), 192,
)
block(appendix_page, 40, 378, 515, 45, PALE)
text(appendix_page, "Total requested", 52, 391, 300, 14, INK, True)
text(appendix_page, f"EUR {requested_budget:,}", 420, 391, 120, 14,
     INK, True)
estimate_file = HERE / "capacity_estimate.pdf"
PDF.write(appendix, estimate_file)

csv_file = HERE / "performance.csv"
with csv_file.open("w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["measure", "actual", "target", "unit"])
    writer.writerows(measures)
```

### Step 4: Create the cover and contents

Lead with the decision that requires attention. Add a dedicated contents page to the pack; the section headings will populate it automatically as the other pages are created.

[`snippet_15_04.py`](snippet_15_04.py)

```python
pack = Document()
cover = new_page(pack)
block(cover, 0, 0, W, 390, INK)
block(cover, 40, 45, 80, 5, "D9A675")
text(cover, "R I D G E W A Y   L O G I S T I C S", 40, 70, 515, 12, WHITE, True)
text(cover, "February", 40, 113, 515, 34, WHITE, font="Times-Roman")
text(cover, "Board meeting pack", 40, 165, 515, 43, WHITE, font="Times-Roman")
text(cover, meeting_date, 40, 265, 515, 16, "C5D3DF")
text(cover, "Board discussion copy  /  Fictional example", 40, 305, 515, 11,
     "C5D3DF")

text(cover, "Decision at a glance", 40, 422, 515, 22, INK, True)
block(cover, 40, 468, 515, 116, PALE)
text(cover, "CAPACITY PROPOSAL", 56, 483, 483, 10, ACCENT, True)
text(cover, f"EUR {requested_budget:,}", 56, 507, 220, 28, INK, True)
text(cover, "Requested investment in one additional packing station.",
     56, 550, 483, 12)
text(cover, "What to read before the meeting", 40, 613, 515, 17, INK, True)
for index, value in enumerate([
    "Agenda and open actions",
    "Operating performance against targets",
    "Capacity proposal and supporting cost estimate",
]):
    top = 655 + index * 31
    block(cover, 40, top + 5, 6, 6, ACCENT)
    text(cover, value, 55, top, 500, 12)
block(cover, 40, 779, 515, 1, ACCENT)
text(cover, "Turn the page for a clickable contents list.", 40, 790, 515, 10, MUTED)

contents = TableOfContents(
    table_of_contents_title="Meeting contents",
    table_of_contents_font_size=16,
    table_of_contents_font_color=HexColor(INK),
)
pack.append_page(contents)
```

### Step 5: Build the agenda and operating report

Show each discussion item in a table and include outstanding actions. The operating report places each result beside its target and uses a small bar to help readers identify whether the target was reached.

[`snippet_15_05.py`](snippet_15_05.py)

```python
agenda_page = new_page(pack)
branded_header(agenda_page, "MEETING AGENDA", "03")
section_heading(agenda_page, "Meeting agenda")
show_rows(
    agenda_page, ("Time", "Topic", "Owner", "Duration"),
    agenda,
    (50, 116, 365, 470), (60, 240, 95, 78), 160,
)
text(agenda_page, "Open action register", 40, 365, 515, 18, INK, True)
for i, (action, owner, due) in enumerate([
    ("Confirm inventory count", "Operations", "19 Feb"),
    ("Prepare training schedule", "People team", "26 Feb"),
]):
    y = 407 + i * 70
    block(agenda_page, 40, y, 515, 56, PALE)
    text(agenda_page, action, 54, y + 9, 487, 14, INK, True)
    text(agenda_page, f"Owner: {owner}  |  Due: {due}", 54, y + 32, 487, 11, MUTED)

performance = new_page(pack)
branded_header(performance, "PERFORMANCE SUMMARY", "04")
section_heading(performance, "Operating performance")
for i, (label, actual, target, unit) in enumerate(measures):
    y = 155 + i * 136
    block(performance, 40, y, 515, 115, "F0F3F4")
    text(performance, label, 54, y + 12, 487, 14, INK, True)
    text(performance, f"{actual} {unit}", 54, y + 37, 220, 24, INK, True)
    text(performance, f"Target: {target} {unit}", 54, y + 83, 220, 11, MUTED)
    track_width = 184
    block(performance, 348, y + 48, track_width, 13, "DFE5E7")
    proportion = min(actual / target, 1.0)
    status_color = "36786E" if actual >= target else ACCENT
    block(performance, 348, y + 48,
          max(1, round(track_width * proportion)), 13, status_color)
    text(performance, "Target met" if actual >= target else "Below target",
         348, y + 69, 184, 10, status_color, True)
text(performance, "The raw numbers are attached as performance.csv, so they can be checked.",
     40, 620, 515, 11, MUTED)
```

### Step 6: Add the decision and supporting paper

Write the proposal and its requested decision. Read the stored cost-estimate PDF and append its pages, then label the appendix so it can also be found through the contents list. Attach the original evidence files and save the complete pack.

[`snippet_15_06.py`](snippet_15_06.py)

```python
proposal = new_page(pack)
branded_header(proposal, "DECISION PAPER", "05")
section_heading(proposal, "Capacity proposal")
text(proposal, "Why now?", 40, 155, 515, 18, INK, True)
text(proposal, "The dispatch team is operating below its monthly volume target. "
     "A second packing station would let two teams prepare orders in parallel.",
     40, 192, 515, 13)
block(proposal, 40, 268, 515, 104, PALE)
text(proposal, "PROPOSED SPENDING LIMIT", 55, 282, 485, 10, ACCENT, True)
text(proposal, f"EUR {requested_budget:,}", 55, 302, 485, 30, INK, True)
text(proposal, "Includes equipment, installation, training and contingency.",
     55, 345, 485, 11)
text(proposal, "Requested decision", 40, 414, 515, 18, INK, True)
text(proposal, "Approve the spending limit in principle, subject to a final "
     "supplier quotation and the usual purchasing review.", 40, 451, 515, 13)
text(proposal, "Supporting cost estimate follows.", 40, 532, 515, 12,
     MUTED, True)

# Read the original supporting paper and add its pages to the pack.
supporting_document = PDF.read(estimate_file)
assert supporting_document is not None
pack.append_document(supporting_document)
last_page = pack.get_page(pack.get_number_of_pages() - 1)
section_heading(last_page, "Appendix: cost estimate")

pack.append_file(estimate_file.name, estimate_file.read_bytes())
pack.append_file(csv_file.name, csv_file.read_bytes())
contents.refresh(pack)
PDF.write(pack, HERE / "output.pdf")
assert pack.get_number_of_pages() == 6
```

## Run the complete example

From this article’s directory, run:

```bash
python main.py
```

Open output.pdf and click an entry on its second page to jump to the relevant section. The pack includes the six planned pages and two attached source files, which are also available separately in the example folder. Run the program again to rebuild the pack after editing the source data.

## Take it further

Load an agenda from a meeting calendar, read existing departmental reports instead of generating them, or add a cover that highlights overdue actions automatically. In real organizations, apply your usual confidential document handling rules.

## Want to learn more?

If you want to learn more, check out the [borb examples](https://github.com/borb-pdf/borb_examples), the [borb source code](https://github.com/borb-pdf/borb), and the [other articles in this collection](../README.md).
