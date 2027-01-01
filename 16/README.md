# ![borb logo](../logo/borb_square_64_64.png) article 16: Turn an API specification into a developer handbook

**Difficulty:** Intermediate  
**Other libraries needed:** `Pillow`, `mermaidx>=0.11.4,<0.12`, `Pygments`  
**Time to complete:** 25–40 minutes  
**What you will learn:** JSON, technical documentation, Mermaid diagrams, tables, formatted code, document navigation

## What we are going to build

When an API changes, developers need accurate examples, paths, response formats and status codes. Keeping a separate handbook up to date by hand can lead to incorrect instructions. In this example a single local JSON file describes a fictional parcel-tracking API. A Python program turns the specification into a polished four-page developer handbook with an overview, a workflow diagram, a quick reference table and a separate page for each endpoint. The original specification is attached to the PDF.

## Preview

![Preview of the PDF created by the example](preview.png)

[Download the finished PDF](output.pdf).

## Before you start

Install borb using the [repository setup instructions](../README.md#get-started).

Install the extra libraries used in this example:

```bash
python -m pip install "Pillow" "mermaidx>=0.11.4,<0.12" "Pygments"
```

The example renders the Mermaid diagram locally and makes no network requests. The displayed API address and token are illustrative placeholders; there is no real ParcelTrack service. To run the document generator you do not need to call any of the displayed endpoints.

## Build the example step by step

The numbered snippets are consecutive parts of one program. You can paste them into one Python file in order, or run the included `main.py`, which contains all of them.

### Step 1: Read the local API description

Open the included api_spec.json file. It contains the API name, version, endpoint paths, example requests and responses. The generator and the handbook will use the same information, so changing one field updates its appearance throughout the document.

[`snippet_16_01.py`](snippet_16_01.py)

```python
from pathlib import Path
import json
from pprint import pformat

from borb.pdf import (
    CodeSnippet, Document, FixedColumnWidthTable, Heading, HexColor,
    Mermaid, Page, Paragraph, PDF, Shape, Table,
)

HERE = Path(__file__).resolve().parent
specification_file = HERE / "api_spec.json"
spec = json.loads(specification_file.read_text(encoding="utf-8"))
endpoints = spec["endpoints"]

W, H = 595, 842
DARK = "16283A"
INK = "263848"
MUTED = "627485"
TEAL = "14877C"
PALE = "E7F4F0"
WHITE = "FFFFFF"
```

### Step 2: Define a reusable documentation style

Define functions that place text and colored panels, build a neatly spaced table, and add a version label at the bottom of every page. All positions are measured from the top-left corner in points. The placement helper measures an element before drawing it so later sections know how much space remains.

[`snippet_16_02.py`](snippet_16_02.py)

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


def place(page, element, x, top, width):
    _, height = element.get_size((width, 500))
    element.paint((x, H - top - height, width, height), page)
    return top + height


def table(headers, rows, widths):
    result = FixedColumnWidthTable(
        number_of_rows=len(rows) + 1,
        number_of_columns=len(headers),
        column_widths=widths,
    )
    for index, row in enumerate([headers] + rows):
        for value in row:
            result.append_layout_element(Table.TableCell(
                Paragraph(
                    str(value), font_size=11,
                    font="Helvetica-Bold" if index == 0 else "Helvetica",
                    font_color=HexColor(WHITE if index == 0 else INK),
                ),
                background_color=HexColor(
                    DARK if index == 0 else "EDF3F4" if index % 2 else WHITE
                ),
                padding_top=7, padding_bottom=7,
                padding_left=7, padding_right=7,
            ))
    return result.no_borders()


def footer(page, number):
    block(page, 40, 785, 515, 1, TEAL)
    text(page, f"{spec['name'].upper()}  /  v{spec['version']}  /  DEMO ONLY  /  {number:02}",
         40, 797, 515, 9, MUTED)
```

### Step 3: Create an overview page with a workflow diagram

Welcome readers with a short introduction and the API address. Turn the Mermaid text from the specification into a graphic using MermaidX. Then create a table of endpoints, so developers can quickly find the appropriate route.

[`snippet_16_03.py`](snippet_16_03.py)

```python
manual = Document()
overview = Page(width_in_points=W, height_in_points=H)
manual.append_page(overview)
block(overview, 0, 0, W, 136, DARK)
text(overview, "DEVELOPER HANDBOOK", 40, 26, 515, 11, "86D0C2", True)
text(overview, f"{spec['name']} API", 40, 48, 515, 32, WHITE, True)
text(overview, f"Version {spec['version']}  |  Fictional API specification",
     40, 99, 515, 11, "BCD5D5")

text(overview, "Get started", 40, 161, 515, 18, DARK, True)
text(overview, spec["description"], 40, 192, 515, 12)
text(overview, f"Demo base address: {spec['base_url']}", 40, 232, 515, 11,
     TEAL, True)

text(overview, "The shipment workflow", 40, 263, 515, 17, DARK, True)
diagram = Mermaid(spec["workflow"], size=(500, 60))
place(overview, diagram, 47, 300, 500)
text(overview, "Register a shipment, save its ID, then check its progress.",
     40, 367, 515, 11, MUTED)

text(overview, "Endpoints at a glance", 40, 405, 515, 17, DARK, True)
endpoint_rows = [(e["method"], e["path"], e["title"]) for e in endpoints]
bottom = place(overview, table(
    ("Method", "Path", "Purpose"), endpoint_rows, [74, 232, 209]),
    40, 437, 515)

text(overview, "Authentication", 40, bottom + 26, 515, 17, DARK, True)
text(overview, spec["authentication"], 40, bottom + 56, 515, 12)
block(overview, 40, 680, 515, 72, PALE)
text(overview, "This is a documentation example, not a live service.", 54,
     694, 487, 12, TEAL, True)
text(overview, "The next pages show each endpoint with its example request, "
     "response and expected status codes.", 54, 717, 487, 11)
footer(overview, 1)
```

### Step 4: Generate a reference page for one endpoint

A good reference page explains what the endpoint does, its example request, what the response looks like and which status codes to expect. Format those examples using CodeSnippet, and use the same table design for every endpoint. Adding a Heading also gives the reader a clickable navigation entry in the document viewer.

[`snippet_16_04.py`](snippet_16_04.py)

```python
def endpoint_page(endpoint, number):
    page = Page(width_in_points=W, height_in_points=H)
    manual.append_page(page)
    block(page, 0, 0, W, 9, DARK)
    text(page, f"{spec['name']} API  /  ENDPOINT REFERENCE",
         40, 29, 515, 10, MUTED, True)

    # A navigation entry is added automatically when we render the heading.
    Heading(
        endpoint["title"], outline_level=0, font_size=25,
        font_color=HexColor(DARK),
    ).paint((40, H - 55 - 48, 515, 48), page)

    block(page, 40, 118, 515, 43, PALE)
    text(page, endpoint["method"], 52, 132, 80, 14, TEAL, True)
    text(page, endpoint["path"], 139, 132, 404, 14, DARK,
         font="Courier-Bold")
    text(page, endpoint["description"], 40, 180, 515, 12)

    text(page, "Example request", 40, 245, 515, 16, DARK, True)
    concrete_path = endpoint["path"].replace("{id}", "SH-0081")
    request_example = (
        f'method = "{endpoint["method"]}"\n'
        f'url = "{spec["base_url"]}{concrete_path}"\n'
        'headers = {"Authorization": "Bearer YOUR_TOKEN"}'
    )
    if endpoint["request"]:
        request_example += "\npayload = " + pformat(endpoint["request"], width=55)

    bottom = place(page, CodeSnippet(request_example, font_size=10),
                   40, 275, 515)
    text(page, "Example response", 40, bottom + 23, 515, 16, DARK, True)
    response_example = "response = " + pformat(endpoint["response"], width=52)
    bottom = place(page, CodeSnippet(response_example, font_size=10),
                   40, bottom + 52, 515)
    text(page, "Expected status codes", 40, bottom + 23, 515, 16, DARK, True)
    status_bottom = place(
        page, table(("Code", "Meaning"), endpoint["statuses"], [82, 433]),
        40, bottom + 52, 515,
    )
    assert status_bottom < 775, f"Endpoint page too long: {endpoint['title']}"
    footer(page, number)
```

### Step 5: Create all reference pages and attach the source

Loop over every endpoint using the same page-building function. Include the specification as a downloadable attachment and save the complete handbook. The final check ensures there is one overview and one page per endpoint.

[`snippet_16_05.py`](snippet_16_05.py)

```python
# The same loop creates a reference page for every endpoint in the specification.
for number, endpoint in enumerate(endpoints, start=2):
    endpoint_page(endpoint, number)

manual.append_file(specification_file.name, specification_file.read_bytes())
PDF.write(manual, HERE / "output.pdf")
assert manual.get_number_of_pages() == 1 + len(endpoints)
```

## Run the complete example

From this article’s directory, run:

```bash
python main.py
```

Open output.pdf. The first page contains the workflow and endpoint overview, and the next three pages contain the endpoint reference. You can jump to an endpoint using the viewer's bookmarks and recover the original JSON from the attachment list. Edit the included api_spec.json and run the program again.

## Take it further

Adapt the JSON-loading step to read an existing OpenAPI description. Add more routes, request field explanations and authentication examples specific to your own service. For lengthy schemas, allocate multiple reference pages rather than squeezing the text into one page.

## Want to learn more?

If you want to learn more, check out the [borb examples](https://github.com/borb-pdf/borb_examples), the [borb source code](https://github.com/borb-pdf/borb), and the [other articles in this collection](../README.md).
