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

[`snippet_07_01.py`](snippet_07_01.py)

```python
from pathlib import Path
import csv
from io import BytesIO
import segno
from urllib.parse import quote

from borb.pdf import Chunk, Document, HexColor, Image, LayoutElement, Page, PDF, Shape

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

A formal certificate needs breathing room and a clear reading order. We use a horizontal page, a double frame and a restrained navy and gold color palette. The text helper can center a phrase across the page, so each recipient’s name remains the focal point.

[`snippet_07_02.py`](snippet_07_02.py)

```python
WIDTH, HEIGHT = 842, 595
NAVY = "233A54"
GOLD = "AF8C4B"
CREAM = "F9F6EE"
WHITE = "FFFFFF"
MUTED = "627080"
document = Document()

def box(top, x, w, h):
    return (x, HEIGHT - top - h, w, h)

def rect(page, x, top, w, h, color):
    Shape(
        coordinates=[(0, 0), (w, 0), (w, h), (0, h), (0, 0)],
        fill_color=HexColor(color), stroke_color=HexColor(color),
    ).paint(box(top, x, w, h), page)

def text(page, value, x, top, w, size, color=NAVY, font="Helvetica", center=True):
    element = Chunk(
        str(value), font=font, font_size=size, font_color=HexColor(color),
        horizontal_alignment=LayoutElement.HorizontalAlignment.MIDDLE
        if center else LayoutElement.HorizontalAlignment.LEFT,
    )
    element.paint(box(top, x, w, size + 8), page)

def template():
    page = Page(width_in_points=WIDTH, height_in_points=HEIGHT)
    document.append_page(page)
    rect(page, 0, 0, WIDTH, HEIGHT, CREAM)
    rect(page, 18, 18, WIDTH - 36, HEIGHT - 36, NAVY)
    rect(page, 23, 23, WIDTH - 46, HEIGHT - 46, CREAM)
    rect(page, 30, 30, WIDTH - 60, HEIGHT - 60, GOLD)
    rect(page, 32, 32, WIDTH - 64, HEIGHT - 64, CREAM)
    for x in (47, WIDTH - 55):
        for y in (47, HEIGHT - 55):
            rect(page, x, y, 8, 8, GOLD)
    text(page, "N O R T H L I N E   /   S T U D I O   A C A D E M Y",
         60, 65, 722, 12, NAVY, "Helvetica-Bold")
    text(page, "Certificate of completion", 60, 104, 722, 35, NAVY, "Times-Roman")
    rect(page, 315, 156, 212, 2, GOLD)
    return page
```

### Step 3: Personalize the certificate

For each graduate, we add the name, course, hours and completion date. The gold rule and larger serif name create a clear visual hierarchy. The lower-left record reference is readable without a phone, while the white box at the lower right leaves enough room around the QR code for scanning. Segno creates the QR code as a small PNG in memory, including the recommended white margin. We place it in the document like any other picture.

[`snippet_07_03.py`](snippet_07_03.py)

```python
def certificate(row):
    page = template()
    text(page, "This example recognizes", 60, 190, 722, 13, MUTED)
    text(page, row["name"], 60, 218, 722, 43, NAVY, "Times-Bold")
    rect(page, 188, 280, 466, 1, GOLD)
    text(page, "for completing the course", 60, 301, 722, 13, MUTED)
    text(page, row["course"], 60, 325, 722, 23, NAVY, "Helvetica-Bold")
    text(page, f'{row["hours"]} learning hours  |  Completed {row["date"]}',
         60, 368, 722, 13)
    text(page, "ACADEMY RECORD", 66, 438, 215, 10, MUTED, "Helvetica-Bold", False)
    text(page, row["certificate_id"], 66, 460, 250, 16, NAVY, "Helvetica-Bold", False)
    text(page, "Demo reference only", 66, 487, 250, 10, MUTED, center=False)
    rect(page, 668, 418, 106, 106, WHITE)
    qr_image = BytesIO()
    segno.make_qr(row["verification_url"]).save(qr_image, kind="png", scale=8, border=4)
    Image(qr_image.getvalue(), size=(106, 106)).paint(box(418, 668, 106, 106), page)
    text(page, "DEMO QR LINK", 655, 529, 132, 9, MUTED, "Helvetica-Bold")
    text(page, "FICTIONAL SAMPLE  /  NOT AN OFFICIAL CREDENTIAL",
         140, 542, 500, 10, MUTED, "Helvetica-Bold")

for row in roster:
    certificate(row)
```

### Step 4: Write the batch and the matching register

The PDF is only one part of the workflow. The matching CSV records exactly which ID, address and data were printed, so the training team can check the batch and a future verification service can connect an address to a trusted record. The example uses no online service.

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
