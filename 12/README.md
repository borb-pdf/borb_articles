# ![borb logo](../logo/borb_square_64_64.png) article 12: Replace paperwork with a digital application workflow

**Difficulty:** Advanced  
**Other libraries needed:** `pypdf`  
**Time to complete:** 35–45 minutes  
**What you will learn:** Fillable PDF forms, Text fields, Dropdown choices, Saved form answers, Reading responses, CSV reports

## What we are going to build

A small team runs an internal skills workshop. It receives application forms by email and spends hours copying names, selected sessions and availability into a spreadsheet. We'd like to keep an easy-to-share form but remove the manual retyping.

We'll build a reusable form that people can fill out in a supporting PDF reader, create four fictional completed responses so the example is runnable offline, read the saved answers, and produce a consolidated report for the organizer. The same field names connect the form to the later reporting step.

## Preview

![Preview of the PDF created by the example](preview.png)

[Download the finished PDF](output.pdf).

## Before you start

Install borb using the [repository setup instructions](../README.md#get-started).

Install the extra libraries used in this example:

```bash
python -m pip install "pypdf"
```

Some browser PDF viewers cannot fill or save forms. Open the blank application in a PDF reader that supports forms if you want to try it yourself. Our four completed forms are generated as sample files to make the walkthrough reproducible. pypdf is a free library used to simulate filling the blank form and read the saved answers; borb creates every document.

## Build the example step by step

The numbered snippets are consecutive parts of one program. You can paste them into one Python file in order, or run the included `main.py`, which contains all of them.

### Step 1: Decide what the organizer needs

Use a small set of fields: name, team, requested workshop and a yes-or-no choice confirming availability. Stable names for these fields make it easy to recover the answers from the returned documents. Our examples are fictional; no personal records are collected.

[`snippet_12_01.py`](snippet_12_01.py)

```python
from pathlib import Path
from collections import Counter
import csv

from borb.pdf import (
    Chunk, Document, DropDownList, HexColor, Page, Paragraph,
    PDF, Shape, TextBox,
)
from pypdf import PdfReader, PdfWriter

OUTPUT = Path(__file__).resolve().parent
RESPONSES = OUTPUT / "responses"
RESPONSES.mkdir(exist_ok=True)
choices = ["Select a workshop", "Python basics", "Data visualization", "Testing"]
samples = [
    dict(name="Avery Stone", team="Operations", workshop="Python basics", available=True),
    dict(name="Riley Brooks", team="Engineering", workshop="Testing", available=True),
    dict(name="Morgan Chen", team="Analytics", workshop="Data visualization", available=True),
    dict(name="Sam Patel", team="Operations", workshop="Python basics", available=False),
]
WIDTH, HEIGHT = 595, 842
INK = HexColor("23364B")
VIOLET = HexColor("674CA2")
PALE = HexColor("F0EAF8")
MUTED = HexColor("627082")
WHITE = HexColor("FFFFFF")
GRAY = HexColor("F2F4F7")

def text(page, value, x, top, size=12, color=INK, bold=False, width=515):
    Chunk(value, font="Helvetica-Bold" if bold else "Helvetica",
          font_size=size, font_color=color).paint(
        (x, HEIGHT - top - size - 4, width, size + 4), page)

def block(page, x, top, width, height, color):
    Shape([(0, 0), (width, 0), (width, height), (0, height), (0, 0)],
          fill_color=color, stroke_color=None).paint(
        (x, HEIGHT - top - height, width, height), page)
```

### Step 2: Build a reusable interactive application

Use TextBox for names and teams, and DropDownList for choosing a workshop and recording availability. The same field names connect the blank template to the response reports.

[`snippet_12_02.py`](snippet_12_02.py)

```python
def add_application(document, answers):
    page = Page(width_in_points=WIDTH, height_in_points=HEIGHT)
    document.append_page(page)
    block(page, 0, 0, WIDTH, 144, INK)
    text(page, "NORTHSTAR / LEARNING WEEK", 40, 24, 13, WHITE, True)
    text(page, "Workshop application", 40, 51, 34, WHITE, True)
    text(page, "INTERNAL TRAINING / FICTIONAL EXAMPLE", 40, 110, 11, WHITE)
    Paragraph("Please enter your name and team, select one workshop and tell us whether you are available for the full session.",
              font_size=14, font_color=INK).paint((40, HEIGHT - 232, 515, 60), page)

    for label, field, top in [
        ("PARTICIPANT NAME", "name", 256), ("TEAM", "team", 346)
    ]:
        text(page, label, 40, top, 13, VIOLET, True)
        TextBox(field_name=field, font_size=15, border_color=VIOLET,
                padding_top=10, padding_bottom=10,
                value=str(answers.get(field, ""))).paint(
            (40, HEIGHT - top - 69, 515, 48), page
        )
    text(page, "PREFERRED WORKSHOP", 40, 436, 13, VIOLET, True)
    DropDownList(field_name="workshop", options=choices, font_size=15,
                 default_value=choices[0], value=str(answers.get("workshop", choices[0])),
                 border_color=VIOLET, padding_top=10, padding_bottom=10).paint(
        (40, HEIGHT - 505, 515, 48), page
    )
    block(page, 40, 551, 515, 75, PALE)
    text(page, "AVAILABLE FOR THE FULL WORKSHOP?", 54, 558, 12, VIOLET, True)
    availability = "Yes" if answers.get("available") else "No" if answers else "Select"
    DropDownList(field_name="available", options=["Select", "Yes", "No"],
                 default_value="Select", value=availability, font_size=13,
                 border_color=VIOLET, padding_top=5, padding_bottom=5).paint(
        (54, HEIGHT - 614, 487, 32), page
    )
    Paragraph("Save your completed form and send it back to the training organizer. Your selection is a request, not a confirmed booking.",
              font_size=12, font_color=MUTED).paint((40, HEIGHT - 718, 515, 65), page)
    text(page, "FICTIONAL DATA / Generated with borb", 40, 790, 10, MUTED)
    return page
```

### Step 3: Generate a blank form and example submissions

Write the blank application for participants. Use pypdf to open a fresh copy for each fictional participant and simulate typing and selecting answers, then save each response. This exercise avoids any real personal information and uses the same blank form that a participant receives.

[`snippet_12_03.py`](snippet_12_03.py)

```python
blank = Document()
add_application(blank, {})
PDF.write(what=blank, where_to=OUTPUT / "application.pdf")

for i, response in enumerate(samples, 1):
    writer = PdfWriter(clone_from=OUTPUT / "application.pdf")
    answers = {**response, "available": "Yes" if response["available"] else "No"}
    writer.update_page_form_field_values(writer.pages[0], answers, auto_regenerate=False)
    with (RESPONSES / f"response-{i:02}.pdf").open("wb") as file:
        writer.write(file)
```

### Step 4: Read the submitted answers

Read the four saved documents using the same stable field names. Convert the yes-or-no choice to a Boolean, then export these actual saved answers to CSV. Unanswered availability is sent for review instead of being silently treated as no.

[`snippet_12_04.py`](snippet_12_04.py)

```python
rows = []
for path in sorted(RESPONSES.glob("response-*.pdf")):
    fields = PdfReader(path).get_fields()
    assert fields is not None
    row = {
        key: str(fields[key].value)
        for key in ["name", "team", "workshop"]
    }
    selected = str(fields["available"].value)
    if selected not in ("Yes", "No"):
        raise ValueError(f"Missing availability answer in {path.name}")
    row["available"] = selected == "Yes"
    rows.append(row)

with (OUTPUT / "applications.csv").open("w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["name", "team", "workshop", "available"])
    writer.writeheader()
    writer.writerows(rows)

ready = sum(row["available"] for row in rows)
demand = Counter(row["workshop"] for row in rows if row["available"])
assert rows == samples
```

### Step 5: Create the organizer's dashboard

Show how many responses were received, which participants confirmed their availability and how much demand there is for each workshop. The report includes a reusable blank form on the next page, and the results are attached as a CSV for further work.

[`snippet_12_05.py`](snippet_12_05.py)

```python
report = Document()
page = Page(width_in_points=WIDTH, height_in_points=HEIGHT)
report.append_page(page)
block(page, 0, 0, WIDTH, 144, INK)
text(page, "NORTHSTAR / LEARNING WEEK", 40, 27, 13, WHITE, True)
text(page, "Application dashboard", 40, 53, 32, WHITE, True)
text(page, "JUNE 2026  /  DEMO RESPONSES", 40, 108, 11, WHITE)

for i, (title, value) in enumerate([
    ("APPLICATIONS", len(rows)), ("AVAILABLE", ready), ("FOLLOW UP", len(rows) - ready)
]):
    x = 40 + 174 * i
    block(page, x, 172, 164, 95, PALE)
    text(page, title, x + 12, 185, 11, VIOLET, True)
    text(page, str(value), x + 12, 214, 30, INK, True)

text(page, "Who can attend?", 40, 302, 22, INK, True)
block(page, 40, 344, 515, 34, VIOLET)
for label, x in [("Name / team", 52), ("Requested workshop", 253), ("Availability", 450)]:
    text(page, label, x, 354, 10, WHITE, True)
for i, row in enumerate(rows):
    top = 384 + i * 55
    block(page, 40, top, 515, 49, GRAY)
    text(page, row["name"], 52, top + 6, 14, INK, True)
    text(page, row["team"], 52, top + 27, 10, MUTED)
    text(page, row["workshop"], 253, top + 15, 13)
    text(page, "Yes" if row["available"] else "Follow up", 450, top + 15,
         11, VIOLET, True, 95)

text(page, "Confirmed availability by workshop", 40, 628, 20, INK, True)
for i, workshop in enumerate(choices[1:]):
    top = 672 + i * 30
    text(page, workshop, 40, top, 12, INK, False, 180)
    block(page, 225, top + 3, 250, 13, GRAY)
    if demand[workshop]:
        block(page, 225, top + 3, int(250 * demand[workshop] / max(ready, 1)), 13, VIOLET)
    text(page, str(demand[workshop]), 493, top, 12, VIOLET, True, 45)

text(page, "The blank form is on the next page. / CSV attached.", 40, 790, 10, MUTED)
add_application(report, {})
report.append_file("applications.csv", (OUTPUT / "applications.csv").read_bytes())
PDF.write(what=report, where_to=OUTPUT / "output.pdf")
print(f"{len(rows)} responses collected; {ready} available.")
```

## Run the complete example

From this article’s directory, run:

```bash
python main.py
```

Open `application.pdf` to see the blank form and `responses/` to see the four filled samples. Open `output.pdf` for the two-page report and blank reusable form. The file `applications.csv` contains the exact field values read from the sample PDFs. Rerunning the example rebuilds the four sample responses but does not touch files outside its own folder.

## Take it further

Add a validation rule for mandatory answers or report duplicates using a stable identifier. In production, store submitted forms and their personal information in a secure folder, and get consent before processing them.

## Want to learn more?

If you want to learn more, check out the [borb examples](https://github.com/borb-pdf/borb_examples), the [borb source code](https://github.com/borb-pdf/borb), and the [other articles in this collection](../README.md).
