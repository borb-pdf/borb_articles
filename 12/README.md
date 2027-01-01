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
    Document, DropDownList, HexColor, Page, Paragraph,
    PDF, TextBox, FixedColumnWidthTable, SingleColumnLayout, Table, ProgressBar,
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

INK = HexColor("23364B")
VIOLET = HexColor("674CA2")
PALE = HexColor("F0EAF8")
MUTED = HexColor("627082")
WHITE = HexColor("FFFFFF")
GRAY = HexColor("F2F4F7")


def title_banner(title, subtitle):
    table = FixedColumnWidthTable(3, 1, background_color=INK)
    for value, size, bold in [
        ("NORTHSTAR / LEARNING WEEK", 12, True),
        (title, 30, True),
        (subtitle, 11, False),
    ]:
        table.append_layout_element(Table.TableCell(
            Paragraph(value, font_size=size, font_color=WHITE,
                      font="Helvetica-Bold" if bold else "Helvetica"),
            padding_top=10, padding_bottom=10, padding_left=16, padding_right=16,
        ))
    return table.no_borders()
```

### Step 2: Build a reusable interactive application

Use TextBox for names and teams, and DropDownList for choosing a workshop and recording availability. Append each label and its field to a single-column layout. Borb automatically gives each field the width of the available space and positions the next element below it. The same field names connect the blank template to the response reports.

[`snippet_12_02.py`](snippet_12_02.py)

```python
def add_application(document):
    page = Page()
    document.append_page(page)
    layout = SingleColumnLayout(page, margin_top=40, margin_bottom=40)
    layout.append_layout_element(title_banner(
        "Workshop application", "INTERNAL TRAINING / FICTIONAL EXAMPLE",
    ))
    layout.append_layout_element(Paragraph(
        "Please enter your name and team, select one workshop and tell us whether "
        "you are available for the full session.",
        font_size=14, font_color=INK, margin_bottom=16,
    ))

    # Each field takes the width of the layout, with no positioning calculations.
    fields = [
        ("PARTICIPANT NAME", TextBox(
            field_name="name", font_size=15, border_color=VIOLET,
            padding_top=12, padding_bottom=12,
        )),
        ("TEAM", TextBox(
            field_name="team", font_size=15, border_color=VIOLET,
            padding_top=12, padding_bottom=12,
        )),
        ("PREFERRED WORKSHOP", DropDownList(
            field_name="workshop", options=choices, font_size=15,
            default_value=choices[0], value=choices[0],
            border_color=VIOLET, padding_top=12, padding_bottom=12,
        )),
        ("AVAILABLE FOR THE FULL WORKSHOP?", DropDownList(
            field_name="available", options=["Select", "Yes", "No"],
            default_value="Select", font_size=15, border_color=VIOLET,
            value="Select",
            padding_top=12, padding_bottom=12,
        )),
    ]
    for label, field in fields:
        layout.append_layout_element(Paragraph(
            label, font_size=13, font="Helvetica-Bold", font_color=VIOLET,
            margin_top=20, margin_bottom=6,
        ))
        layout.append_layout_element(field)

    layout.append_layout_element(Paragraph(
        "Save your completed form and send it back to the training organizer. "
        "Your selection is a request, not a confirmed booking.",
        font_size=12, font_color=MUTED, margin_top=24,
    ))
    layout.append_layout_element(Paragraph(
        "FICTIONAL DATA / Generated with borb", font_size=10, font_color=MUTED,
        border_width_top=1, border_color=VIOLET, padding_top=8,
    ))
    return page
```

### Step 3: Generate a blank form and example submissions

Write the blank application for participants. Use pypdf to open a fresh copy for each fictional participant and simulate typing and selecting answers, then save each response. This exercise avoids any real personal information and uses the same blank form that a participant receives.

[`snippet_12_03.py`](snippet_12_03.py)

```python
blank = Document()
add_application(blank)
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

Show how many responses were received using a small table of summary numbers, followed by a three-column table of applications. A built-in ProgressBar represents the demand for each workshop. The report includes a reusable blank form on the next page, and the results are attached as a CSV for further work.

[`snippet_12_05.py`](snippet_12_05.py)

```python
report = Document()
page = Page()
report.append_page(page)
layout = SingleColumnLayout(page, margin_top=40, margin_bottom=40)
layout.append_layout_element(title_banner(
    "Application dashboard", "JUNE 2026  /  DEMO RESPONSES",
))

metrics = FixedColumnWidthTable(2, 3)
for title in ("APPLICATIONS", "AVAILABLE", "FOLLOW UP"):
    metrics.append_layout_element(Table.TableCell(
        Paragraph(title, font_size=11, font="Helvetica-Bold", font_color=VIOLET),
        background_color=PALE, padding_left=12, padding_top=9, padding_bottom=9,
    ))
for value in (len(rows), ready, len(rows) - ready):
    metrics.append_layout_element(Table.TableCell(
        Paragraph(str(value), font_size=32, font="Helvetica-Bold", font_color=INK),
        background_color=PALE, padding_left=12, padding_top=9, padding_bottom=9,
    ))
layout.append_layout_element(metrics.no_borders())

layout.append_layout_element(Paragraph(
    "Who can attend?", font_size=22, font="Helvetica-Bold", font_color=INK,
    margin_bottom=8,
))
table = FixedColumnWidthTable(len(rows) + 1, 3, column_widths=[37, 39, 24])
for title in ("Name / team", "Requested workshop", "Availability"):
    table.append_layout_element(Table.TableCell(
        Paragraph(title, font_size=11, font="Helvetica-Bold", font_color=WHITE),
        background_color=VIOLET,
    ))
for row in rows:
    for value in (f'{row["name"]} / {row["team"]}', row["workshop"],
                  "Yes" if row["available"] else "Follow up"):
        table.append_layout_element(Table.TableCell(
            Paragraph(value, font_size=11, font_color=INK), background_color=GRAY,
        ))
layout.append_layout_element(table.no_borders().set_padding_on_all_cells(10, 10, 10, 10))

layout.append_layout_element(Paragraph(
    "Confirmed availability by workshop", font_size=20,
    font="Helvetica-Bold", font_color=INK, margin_bottom=6,
))
demand_table = FixedColumnWidthTable(3, 3, column_widths=[38, 50, 12])
for workshop in choices[1:]:
    demand_table.append_layout_element(Paragraph(workshop, font_color=INK, font_size=12))
    demand_table.append_layout_element(ProgressBar(
        value=demand[workshop], max_value=max(ready, 1), size=(195, 13),
        stroke_color=VIOLET, fill_color=GRAY,
    ))
    demand_table.append_layout_element(Paragraph(
        str(demand[workshop]), font_color=VIOLET, font_size=12, font="Helvetica-Bold",
    ))
layout.append_layout_element(demand_table.no_borders().set_padding_on_all_cells(6, 6, 6, 6))
layout.append_layout_element(Paragraph(
    "The blank form is on the next page. / CSV attached.",
    font_color=MUTED, font_size=10,
))
add_application(report)
report.append_file("applications.csv", (OUTPUT / "applications.csv").read_bytes())
PDF.write(what=report, where_to=OUTPUT / "output.pdf")
assert report.get_number_of_pages() == 2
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
