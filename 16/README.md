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

Use the GitHub version of borb described in the [setup instructions](../README.md#get-started) until the recently added features in this example are available in a released package.

The example renders the Mermaid diagram locally and makes no network requests. The displayed API address and token are illustrative placeholders; there is no real ParcelTrack service. To run the document generator you do not need to call any of the displayed endpoints.

## Build the example step by step

The numbered snippets are consecutive parts of one program. You can paste them into one Python file in order, or run the included `main.py`, which contains all of them.

### Step 1: Read the local API description

Open the included api_spec.json file. It contains the API name, version, endpoint paths, example requests and responses. The generator and the handbook will use the same information, so changing one field updates its appearance throughout the document.

`json.loads` reads the supplied JSON specification into a dictionary. The endpoints list describes each available operation and its examples, including its method, route and responses. The generator accesses that list rather than hard-coding the individual reference pages. The specification is intentionally a small fictional API description, not a full parser for every OpenAPI document.

[`snippet_16_01.py`](snippet_16_01.py)

```python
from pathlib import Path
import json
from pprint import pformat

from borb.pdf import (
    CodeSnippet, Document, FixedColumnWidthTable, Heading, HexColor,
    Mermaid, Page, Paragraph, PDF, SingleColumnLayout, Table,
)

HERE = Path(__file__).resolve().parent
specification_file = HERE / "api_spec.json"
spec = json.loads(specification_file.read_text(encoding="utf-8"))
endpoints = spec["endpoints"]

DARK = "16283A"
INK = "263848"
MUTED = "627485"
TEAL = "14877C"
PALE = "E7F4F0"
WHITE = "FFFFFF"
```

### Step 2: Define a reusable documentation style

Define a small paragraph style, a reusable table, and a version label. SingleColumnLayout keeps all the elements in reading order and calculates their positions. The table sets the proportions of the columns, while padding and margins control the spacing.

The paragraph helper sets the most commonly used style values but allows individual callers to override them. The page helper creates and appends a page with the chosen margins. The table helper creates one row for its headers and one for every data row, iterating the values in order and styling the header differently. Returning the completed table lets the caller append it to any layout. The footer helper prints the same API version on each page so the document's version stays clear.

[`snippet_16_02.py`](snippet_16_02.py)

```python
def paragraph(value, size=12, color=INK, bold=False, **style):
    return Paragraph(
        str(value), font_size=size, font_color=HexColor(color),
        font="Helvetica-Bold" if bold else "Helvetica", **style,
    )


def new_layout(document):
    page = Page()
    document.append_page(page)
    return SingleColumnLayout(
        page, margin_left=40, margin_right=40, margin_top=36, margin_bottom=36,
    )


def table(headers, rows, widths):
    result = FixedColumnWidthTable(
        number_of_rows=len(rows) + 1,
        number_of_columns=len(headers),
        column_widths=widths,
    )
    for index, row in enumerate([headers] + rows):
        for value in row:
            result.append_layout_element(Table.TableCell(
                paragraph(value, 11, WHITE if index == 0 else INK, index == 0),
                background_color=HexColor(
                    DARK if index == 0 else "EDF3F4" if index % 2 else WHITE
                ),
                padding_top=7, padding_bottom=7,
                padding_left=7, padding_right=7,
            ))
    return result.no_borders()


def footer(layout, number):
    layout.append_layout_element(paragraph(
        f"{spec['name'].upper()}  /  v{spec['version']}  /  DEMO ONLY  /  {number:02}",
        9, MUTED, margin_top=22, padding_top=8,
        border_color=HexColor(TEAL), border_width_top=1,
    ))
```

### Step 3: Create an overview page with a workflow diagram

Welcome readers with a short introduction and the API address. Turn the Mermaid text from the specification into a graphic using MermaidX. Then create a table of endpoints, so developers can quickly find the appropriate route.

The overview starts with a one-column header table and explanatory text. The specification's workflow string describes nodes and connections in Mermaid syntax. Passing that string into borb's `Mermaid` element turns it into a diagram using the installed MermaidX renderer and the requested space. The endpoint rows are built with a comprehension over the same list that will drive the reference pages; passing them to the shared table helper gives the overview one line per operation.

[`snippet_16_03.py`](snippet_16_03.py)

```python
manual = Document()
layout = new_layout(manual)
header = FixedColumnWidthTable(number_of_rows=3, number_of_columns=1)
for value, size, color, bold in [
    ("DEVELOPER HANDBOOK", 11, "86D0C2", True),
    (f"{spec['name']} API", 32, WHITE, True),
    (f"Version {spec['version']}  |  Fictional API specification", 11, "BCD5D5", False),
]:
    header.append_layout_element(Table.TableCell(
        paragraph(value, size, color, bold),
        background_color=HexColor(DARK),
        padding_left=16, padding_right=16, padding_top=7, padding_bottom=7,
    ))
layout.append_layout_element(header.no_borders())

layout.append_layout_element(paragraph("Get started", 18, DARK, True))
layout.append_layout_element(paragraph(spec["description"]))
layout.append_layout_element(paragraph(
    f"Demo base address: {spec['base_url']}", 11, TEAL, True,
))
layout.append_layout_element(paragraph("The shipment workflow", 17, DARK, True))
layout.append_layout_element(Mermaid(spec["workflow"], size=(500, 60)))
layout.append_layout_element(paragraph(
    "Register a shipment, save its ID, then check its progress.", 11, MUTED,
))

layout.append_layout_element(paragraph("Endpoints at a glance", 17, DARK, True))
endpoint_rows = [(e["method"], e["path"], e["title"]) for e in endpoints]
layout.append_layout_element(table(
    ("Method", "Path", "Purpose"), endpoint_rows, [1, 3, 3],
))

layout.append_layout_element(paragraph("Authentication", 17, DARK, True))
layout.append_layout_element(paragraph(spec["authentication"]))
layout.append_layout_element(paragraph(
    "This is a documentation example, not a live service. "
    "The next pages show each endpoint with its request, response and status codes.",
    11, TEAL, True, background_color=HexColor(PALE),
    padding_top=10, padding_bottom=10, padding_left=12, padding_right=12,
))
footer(layout, 1)
```

### Step 4: Generate a reference page for one endpoint

A good reference page explains what the endpoint does, its example request, what the response looks like and which status codes to expect. Format those examples using CodeSnippet, and use the same table design for every endpoint. Adding a Heading also gives the reader a clickable navigation entry in the document viewer.

For each endpoint, a two-cell table places the HTTP method beside its route. Replacing the placeholder `{id}` with the fictional shipment identifier gives the reader a concrete example rather than a blank template. The standard library's `pformat` turns the request and response dictionaries into readable multiline Python text. `CodeSnippet` displays that text with code formatting, while the status table describes possible results. Both the endpoint heading and the code examples come from the same record, reducing the chance that the printed route and example disagree.

[`snippet_16_04.py`](snippet_16_04.py)

```python
def endpoint_page(endpoint, number):
    layout = new_layout(manual)
    layout.append_layout_element(paragraph(
        f"{spec['name']} API  /  ENDPOINT REFERENCE", 10, MUTED, True,
        border_color=HexColor(DARK), border_width_top=3, padding_top=10,
    ))
    # A navigation entry is added automatically when we add the heading.
    layout.append_layout_element(Heading(
        endpoint["title"], outline_level=0, font_size=25,
        font_color=HexColor(DARK), margin_bottom=12,
    ))
    route = FixedColumnWidthTable(number_of_rows=1, number_of_columns=2,
                                  column_widths=[1, 5])
    for element in [
        paragraph(endpoint["method"], 14, TEAL, True),
        Paragraph(endpoint["path"], font_size=14, font="Courier-Bold",
                  font_color=HexColor(DARK)),
    ]:
        route.append_layout_element(Table.TableCell(
            element, background_color=HexColor(PALE),
            padding_left=12, padding_right=12, padding_top=10, padding_bottom=10,
        ))
    layout.append_layout_element(route.no_borders())
    layout.append_layout_element(paragraph(endpoint["description"]))

    layout.append_layout_element(paragraph("Example request", 16, DARK, True))
    concrete_path = endpoint["path"].replace("{id}", "SH-0081")
    request_example = (
        f'method = "{endpoint["method"]}"\n'
        f'url = "{spec["base_url"]}{concrete_path}"\n'
        'headers = {"Authorization": "Bearer YOUR_TOKEN"}'
    )
    if endpoint["request"]:
        request_example += "\npayload = " + pformat(endpoint["request"], width=55)
    layout.append_layout_element(CodeSnippet(request_example, font_size=12))

    layout.append_layout_element(paragraph("Example response", 16, DARK, True))
    response_example = "response = " + pformat(endpoint["response"], width=52)
    layout.append_layout_element(CodeSnippet(response_example, font_size=12))

    layout.append_layout_element(paragraph("Expected status codes", 16, DARK, True))
    layout.append_layout_element(table(("Code", "Meaning"), endpoint["statuses"], [1, 5]))
    footer(layout, number)
```

### Step 5: Create all reference pages and attach the source

Loop over every endpoint using the same page-building function. Include the specification as a downloadable attachment and save the complete handbook. The final check ensures there is one overview and one page per endpoint.

`enumerate(endpoints, start=2)` supplies each endpoint together with the page number after the overview. The function creates one page per record. `specification_file.read_bytes()` returns the complete original input, which borb attaches unchanged under its filename. The count check compares the actual document with the expected overview plus reference pages before the reader opens it. No API connection is needed: all requests and responses are illustrations.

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
