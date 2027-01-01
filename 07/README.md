# ![borb logo](../logo/borb_square_64_64.png) article 07: Create certificates that point back to a record

**Difficulty:** Intermediate  
**Other libraries needed:** `Pillow`, `segno`  
**Time to complete:** 20–30 minutes  
**What you will learn:** CSV roster, unique certificate IDs, QR codes, batch generation, manifest CSV, print layout

## What we are going to build

A training provider wants to issue a certificate to each graduate. Manually typing each name and date into a template is slow and makes mismatched records easy to create. A certificate should also carry a clear reference to the record behind it.

We will use a fictional course roster to generate one landscape certificate per person. Every certificate gets a unique ID and a QR code pointing to an explicitly illustrative verification address. We also export a CSV manifest of all issued IDs and their corresponding names, courses and dates. The result is a reproducible batch and an obvious next step toward a real verification service.

## Preview

![Preview of the PDF created by the example](preview.png)

[Download the finished PDF](output.pdf).

## Before you start

Install borb using the [repository setup instructions](../README.md#get-started).

Install the extra libraries used in this example:

```bash
python -m pip install "Pillow" "segno"
```

The training provider and graduates are fictional. The QR codes encode addresses under `verify.example.invalid`, a deliberately non-working demo domain. A QR code is not proof of authenticity: in production the verification page must be implemented, protect personal information appropriately and return a trusted record.

## Build the example step by step

The numbered snippets are consecutive parts of one program. You can paste them into one Python file in order, or run the included `main.py`, which contains all of them.

### Step 1: Read the course roster

The roster contains one line per graduate. The certificate ID is provided by the fictional course management system so it stays stable if the CSV is reordered. Reject repeated IDs rather than producing certificates that cannot be distinguished.

We read the CSV with named columns and collect the existing IDs instead of numbering certificates by their position. The condition checks that every ID is present and each one is unique. The verification address is the base URL joined to the individual ID. This is deliberately an illustrative address, not a working verification website; in a real system it would resolve to an authoritative record.

[`snippet_07_01.py`](snippet_07_01.py)

```python
from pathlib import Path
import csv
from io import BytesIO
import segno
from urllib.parse import quote

from borb.pdf import (
    Chunk, Document, FixedColumnWidthTable, HexColor, Image, LayoutElement,
    Page, PDF, SingleColumnLayout, Table,
)

HERE = Path(__file__).resolve().parent
with (HERE / "roster.csv").open(newline="", encoding="utf-8") as file:
    roster = list(csv.DictReader(file))

ids = [row["certificate_id"] for row in roster]
if len(ids) != len(set(ids)) or not all(ids):
    raise ValueError("Certificate IDs must be present and unique")

base_url = "https://verify.example.invalid/certificate/"
for row in roster:
    row["verification_url"] = base_url + quote(row["certificate_id"], safe="")
```

### Step 2: Create the landscape certificate template

A landscape page offers room for a formal, centered certificate. A cream-colored table with a gold border frames the contents, and its padding creates breathing room. Each text row is horizontally centered; borb handles the positioning.

`Page(width_in_points=842, height_in_points=595)` swaps the usual portrait proportions for a landscape A4 sheet; points are the units used for page sizes and spacing (72 per inch). The template creates the page, its layout and the certificate frame. The `text` helper creates a `Chunk` for a short line with centered alignment, and `centered_row` wraps an element with padding. Returning both the layout and the unfinished frame lets the next function add personalized rows without knowing where on the page they will sit.

[`snippet_07_02.py`](snippet_07_02.py)

```python
NAVY = HexColor("233A54")
GOLD = HexColor("AF8C4B")
CREAM = HexColor("F9F6EE")
MUTED = HexColor("627080")
CENTER = LayoutElement.HorizontalAlignment.MIDDLE
document = Document()


def text(value, size, color=NAVY, font="Helvetica", alignment=CENTER):
    return Chunk(str(value), font=font, font_size=size, font_color=color,
                 horizontal_alignment=alignment)


def centered_row(element, padding=6):
    return Table.TableCell(element, padding_top=padding, padding_bottom=padding,
                           padding_left=12, padding_right=12)


def template():
    # A landscape page with a framed table that holds the complete certificate.
    page = Page(width_in_points=842, height_in_points=595)
    document.append_page(page)
    layout = SingleColumnLayout(page, margin_top=32, margin_bottom=32,
                                margin_left=32, margin_right=32)
    frame = FixedColumnWidthTable(
        number_of_rows=9, number_of_columns=1, background_color=CREAM,
        border_color=GOLD, border_width_top=3, border_width_bottom=3,
        border_width_left=3, border_width_right=3,
        padding_top=42, padding_bottom=42, padding_left=28, padding_right=28,
    )
    frame.append_layout_element(centered_row(text(
        "N O R T H L I N E   /   S T U D I O   A C A D E M Y", 12, NAVY, "Helvetica-Bold")))
    frame.append_layout_element(centered_row(text("Certificate of completion", 35, NAVY, "Times-Roman"), 14))
    return layout, frame
```

### Step 3: Personalize the certificate

We add the name, course, hours and completion date to the frame. Larger serif type makes the recipient the focal point. At the bottom, a smaller table keeps the academy record on the left and the QR code on the right. Segno creates the QR code in memory with its recommended white margin. Borb places it like any other picture.

The `certificate` function receives a single roster dictionary and calls `template` for a new sheet. The personalized text reads the name and other course data directly from the row. The `BytesIO` buffer receives the QR PNG, including four empty modules around the edge; `Image` inserts that picture without requiring any external file. The record and QR code are separate inner tables within the two-column details table. Appending the finished frame to the layout puts everything on the same certificate. Repeating the function once per graduate keeps the design and record identifiers consistent.

[`snippet_07_03.py`](snippet_07_03.py)

```python
def certificate(row):
    layout, frame = template()
    for element in (text("This example recognizes", 13, MUTED),
                    text(row["name"], 43, NAVY, "Times-Bold"),
                    text("for completing the course", 13, MUTED),
                    text(row["course"], 23, NAVY, "Helvetica-Bold"),
                    text(f'{row["hours"]} learning hours  |  Completed {row["date"]}', 13)):
        frame.append_layout_element(centered_row(element))

    qr_image = BytesIO()
    segno.make_qr(row["verification_url"]).save(qr_image, kind="png", scale=8, border=4)
    record = FixedColumnWidthTable(number_of_rows=3, number_of_columns=1)
    left = LayoutElement.HorizontalAlignment.LEFT
    for label, size, color, font in (("ACADEMY RECORD", 10, MUTED, "Helvetica-Bold"),
                                     (row["certificate_id"], 16, NAVY, "Helvetica-Bold"),
                                     ("Demo reference only", 10, MUTED, "Helvetica")):
        record.append_layout_element(centered_row(text(label, size, color, font, left), 4))

    code = FixedColumnWidthTable(number_of_rows=2, number_of_columns=1)
    code.append_layout_element(centered_row(Image(qr_image.getvalue(), size=(100, 100),
                                                  horizontal_alignment=CENTER), 2))
    code.append_layout_element(centered_row(text("DEMO QR LINK", 9, MUTED, "Helvetica-Bold"), 2))
    details = FixedColumnWidthTable(number_of_rows=1, number_of_columns=2,
                                    column_widths=[75, 25])
    details.append_layout_element(centered_row(record.no_borders(), 4))
    details.append_layout_element(centered_row(code.no_borders(), 4))
    frame.append_layout_element(centered_row(details.no_borders(), 10))
    frame.append_layout_element(centered_row(text(
        "FICTIONAL SAMPLE / NOT AN OFFICIAL CREDENTIAL", 10, MUTED, "Helvetica-Bold")))
    layout.append_layout_element(frame.no_borders())


for row in roster:
    certificate(row)
```

### Step 4: Write the batch and the matching register

The PDF is only one part of the workflow. The matching CSV records exactly which ID, address and data were printed, so the training team can check the batch and a future verification service can connect an address to a trusted record. The example uses no online service.

`PDF.write` saves all the pages together and the count check confirms one page for each graduate. `csv.DictWriter` creates another file with a chosen order of column names; its header describes the contents and `writerows` writes the records, including the generated addresses. This register is useful even if visitors do not have a PDF scanner. It is not a replacement for a secure verification database or the institution's approval process.

[`snippet_07_04.py`](snippet_07_04.py)

```python
PDF.write(what=document, where_to=HERE / "output.pdf")
assert document.get_number_of_pages() == len(roster)

fields = ["certificate_id", "name", "course", "hours", "date", "verification_url"]
with (HERE / "manifest.csv").open("w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()
    writer.writerows(roster)

print(f"Created {len(roster)} certificates and the matching manifest.")
```

## Run the complete example

From this article’s directory, run:

```bash
python main.py
```

Open `output.pdf` to see a landscape certificate for each row in `roster.csv`. The program also produces `manifest.csv`. Compare the printed ID and the QR address with the corresponding row of the manifest. Each ID must occur exactly once. Repeating the program with an unchanged roster produces the same mappings; adding a graduate requires adding a row with a new ID.

## Take it further

Have your organization issue stable IDs in its existing system. Replace the demo URLs with a real, access-controlled verification service, decide what information is shown publicly, and keep the manifest in that system. Add an issuance log instead of overwriting records if you need to track reissues.

## Want to learn more?

If you want to learn more, check out the [borb examples](https://github.com/borb-pdf/borb_examples), the [borb source code](https://github.com/borb-pdf/borb), and the [other articles in this collection](../README.md).
