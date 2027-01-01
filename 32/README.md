# ![borb logo](../logo/borb_square_64_64.png) article 32: Turn a delivery record into a digitally signed PDF

**Difficulty:** Intermediate  
**Other libraries needed:** `cryptography>=41`  
**Time to complete:** 25–35 minutes  
**What you will learn:** digital signatures, PDF reading and writing, PKCS#12 credentials, certificate trust, table layout, document verification

## What we are going to build

A receiving team checks three line items against an order, records the counts and sends a final acceptance document to its supplier. Once the document has been reviewed, how can the recipient tell whether the file has been changed? A digital signature provides evidence of the integrity of the signed file and identifies the signing certificate. Unlike a picture of a handwritten signature, it can be checked mathematically.

We will create a one-page fictional delivery acceptance record, save an unsigned version, then use borb to write a signed version. We will create an in-memory demonstration credential so the entire example works locally without buying a certificate or sharing a private key. The signed file is an actual signed PDF, but the certificate identifies only a fictional demo approver and has no independently established identity.

## Preview

![Preview of the PDF created by the example](preview.png)

[Download the finished PDF](output.pdf).

## Before you start

Install borb using the [repository setup instructions](../README.md#get-started).

Install the extra libraries used in this example:

```bash
python -m pip install "cryptography>=41"
```

The example uses a self-signed demonstration certificate. It is not evidence that any real person or business approved anything, and it makes no claim about legal validity. A PDF reader may report that the signature is valid but the signer's certificate is not trusted. You need a reader with PDF signature validation support to tell the difference. For an optional terminal check, install the `pdfsig` command from Poppler (for example, the `poppler-utils` package on Debian or Ubuntu). The script itself does not require that command.

This version of borb supports signing new or previously unsigned, unencrypted PDFs by writing the whole document. It does not append successive signatures through incremental updates. A full rewrite of an already signed PDF can invalidate its existing signatures, and this signing operation rejects such input. These signed files are for distribution, not for editing in place.

## Build the example step by step

The numbered snippets are consecutive parts of one program. You can paste them into one Python file in order, or run the included `main.py`, which contains all of them.

### Step 1: Record the quantities that were checked

Start with ordinary Python data: a reference, supplier, recipient, delivery date and a list of item records. Each record contains the item name, ordered quantity and actual received quantity. All details are fictional.

The expressions passed to `sum()` select the quantities in the second and third positions respectively and add them, giving 44 ordered and 44 received. The expression inside `all()` compares both counts separately for each item. Two errors could balance out in the total, so comparing each row is better than relying on the totals alone. The result chooses the status wording printed on the document. For a real workflow, the person responsible must review the delivery record before authorizing a signature; matching quantities alone cannot establish that the delivery is acceptable.

[`snippet_32_01.py`](snippet_32_01.py)

```python
from pathlib import Path
from borb.pdf import (
    Document, FixedColumnWidthTable, GetText, HexColor, Page, Paragraph,
    PDF, Pipeline, SingleColumnLayout, Source, Table,
)

HERE = Path(__file__).resolve().parent
reference = "DEL-1042"
supplier = "Harbor & Pine"
recipient = "Juniper Works"
delivery_date = "01 January 2027"

items = [
    ("Desk organizers", 24, 24),
    ("Cable trays", 12, 12),
    ("Monitor stands", 8, 8),
]
ordered = sum(item[1] for item in items)
received = sum(item[2] for item in items)
complete = all(expected == actual for _, expected, actual in items)
status = "COMPLETE" if complete else "REVIEW REQUIRED"
```

### Step 2: Give the document a clear identity

We choose five colors for the page and create a `Document` containing a single `Page`. `SingleColumnLayout` places headings, tables and paragraphs below each other within the page margins. It avoids having to calculate any coordinates. The reference and date are added to the title with an f-string.

The two-column table makes the supplier and receiver easy to find. Its first row contains the labels and its second row contains their values. Borb fills the cells from left to right, then moves to the next row. Both columns receive equal width because we have not specified different proportions. Removing borders, applying a pale background and adding padding creates a single clearly grouped information panel. Padding is space inside each cell; margins create space outside the element.

[`snippet_32_02.py`](snippet_32_02.py)

```python
INK = HexColor("19374A")
TEAL = HexColor("167D78")
MUTED = HexColor("647784")
PALE = HexColor("EAF4F2")
WHITE = HexColor("FFFFFF")

document = Document()
page = Page()
document.append_page(page)
layout = SingleColumnLayout(
    page, margin_bottom=40, margin_left=42, margin_right=42, margin_top=40,
)
layout.append_layout_element(Paragraph(
    "HARBOR & PINE   /   GOODS RECEIVING",
    font="Helvetica-Bold", font_size=11, font_color=TEAL, margin_bottom=7,
))
layout.append_layout_element(Paragraph(
    "Delivery acceptance", font="Helvetica-Bold", font_size=33,
    font_color=INK, margin_bottom=1,
))
layout.append_layout_element(Paragraph(
    f"{reference}   |   {delivery_date}", font_size=12,
    font_color=MUTED, margin_bottom=24,
))

details = FixedColumnWidthTable(
    number_of_rows=2, number_of_columns=2, background_color=PALE,
    margin_bottom=20,
)
for label in ("SUPPLIER", "RECEIVED BY"):
    details.append_layout_element(Paragraph(
        label, font="Helvetica-Bold", font_size=10, font_color=TEAL,
    ))
for value in (supplier, recipient):
    details.append_layout_element(Paragraph(
        value, font="Helvetica-Bold", font_size=18, font_color=INK,
    ))
details.no_borders().set_padding_on_all_cells(
    padding_bottom=8, padding_left=12, padding_right=12, padding_top=8,
)
layout.append_layout_element(details)
```

### Step 3: Show the results and the approval statement

The goods table has one row for the headings and one for each item in our data. The column widths `[6, 2, 2]` mean that the name uses six parts of the available width and both count columns use two parts each. We add the labels to the first row and then loop through the records, converting quantities into text. The dark heading row, alternating pale rows and padding keep the result easy to scan.

The prominent summary displays both totals and the recorded delivery status. Its color indicates whether the quantities match. The acceptance statement below explains exactly what the document records. Another paragraph reminds the recipient to inspect the digital signature in a compatible PDF reader. It is just printed text, not the signature itself, so we never treat that label as evidence of authenticity. Finally, the page is clearly marked as a fictional training document.

[`snippet_32_03.py`](snippet_32_03.py)

```python
layout.append_layout_element(Paragraph(
    "Goods received", font="Helvetica-Bold", font_size=20,
    font_color=INK, margin_bottom=8,
))
table = FixedColumnWidthTable(
    number_of_rows=len(items) + 1, number_of_columns=3,
    column_widths=[6, 2, 2], margin_bottom=16,
)
for label in ("ITEM", "ORDERED", "RECEIVED"):
    table.append_layout_element(Table.TableCell(
        Paragraph(label, font="Helvetica-Bold", font_size=11, font_color=WHITE),
        background_color=INK,
    ))
for index, (description, expected, actual) in enumerate(items):
    for value in (description, str(expected), str(actual)):
        table.append_layout_element(Table.TableCell(
            Paragraph(value, font_size=12, font_color=INK),
            background_color=HexColor("F3F7F8") if index % 2 == 0 else WHITE,
        ))
table.no_borders()
table.set_padding_on_all_cells(
    padding_bottom=9, padding_left=10, padding_right=10, padding_top=9,
)
layout.append_layout_element(table)

layout.append_layout_element(Paragraph(
    f"{received}/{ordered} units received    |    {status}",
    font="Helvetica-Bold", font_size=16,
    font_color=WHITE, background_color=TEAL if complete else HexColor("A65326"),
    padding_bottom=12, padding_left=12, padding_right=12, padding_top=12,
    margin_bottom=22,
))
layout.append_layout_element(Paragraph(
    "Acceptance statement", font="Helvetica-Bold", font_size=18,
    font_color=INK, margin_bottom=3,
))
layout.append_layout_element(Paragraph(
    "The quantities above are the recorded delivery counts. "
    "This document records the receiving team's review of those counts.",
    font_color=INK, font_size=12, margin_bottom=20,
))
layout.append_layout_element(Paragraph(
    "DIGITAL SIGNATURE", font="Helvetica-Bold", font_size=10,
    font_color=TEAL, margin_bottom=3,
))
layout.append_layout_element(Paragraph(
    "The signed version includes a digital signature in the PDF itself. "
    "Inspect it in a PDF reader that supports signature validation.",
    font_color=INK, font_size=11, margin_bottom=18,
))
layout.append_layout_element(Paragraph(
    "FICTIONAL TRAINING DOCUMENT  /  NOT A REAL DELIVERY",
    font="Helvetica-Bold", font_size=9, font_color=MUTED,
    border_color=HexColor("D5E1E3"), border_width_top=1, padding_top=10,
))
```

### Step 4: Save a reviewable unsigned version

The first `PDF.write()` saves `unsigned.pdf`, without any credentials, as an ordinary document. We then read this file back with borb. This models a useful workflow: the person creating the document and the person approving it could be different people. What matters is that the approved content is final before signing.

The one-page check helps us notice if the layout unexpectedly grows. The two error checks stop if the saved file cannot be read or if any item quantity differs. The second check applies to our fictional acceptance workflow, not a requirement of PDF signing. If you try changing a received count, the program will produce a reviewable unsigned document but will refuse to create a fresh signed file. It will not remove any signed file from a previous successful run.

[`snippet_32_04.py`](snippet_32_04.py)

```python
# Keep an unsigned copy, as if it had been sent to the person approving it.
unsigned_file = HERE / "unsigned.pdf"
assert document.get_number_of_pages() == 1
PDF.write(what=document, where_to=unsigned_file)

reviewed = PDF.read(unsigned_file)
if reviewed is None:
    raise ValueError("Could not read the delivery document.")

# For this workflow, sign only after every quantity has been checked.
if not complete:
    raise ValueError("Resolve the quantity discrepancy before signing.")
```

### Step 5: Prepare a disposable signing credential

The digital signature needs a private key and its associated certificate. The private key is the secret used to create the signature; the certificate contains the public information that a recipient can use to check it. Python's cryptography package lets us make a practice credential without a paid service.

We generate a fresh RSA key, make a certificate carrying the fictional name Demo Delivery Approver, and give it a random serial number and a one-year validity period. The subject and issuer are both the same because this is a self-signed certificate. The basic constraints mark it as an end-entity certificate, not a certificate authority. SHA-256 is used when signing the certificate. No real organization has vouched for this identity.

A PKCS#12 container (often saved as a .p12 or .pfx file) can hold the private key, the certificate and any additional certificates together. Here we serialize that container to bytes in memory, using a fresh random password to encrypt it. Neither the private key nor the container is written to disk or bundled with the example. This credential is disposable and a new one is generated on each run.

In a real authorized workflow, replace this whole demonstration step with the bytes of your existing PKCS#12 credential and its password, obtained securely. Do not copy real credentials into source code, email them with documents, or put them in the article's folder. Keep them protected and use a dedicated document-signing certificate whose identity the intended recipient can validate, rather than reusing a key for another purpose.

[`snippet_32_05.py`](snippet_32_05.py)

```python
from datetime import datetime, timedelta, timezone
from secrets import token_hex
from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives.serialization import pkcs12
from cryptography.x509.oid import NameOID

# Create a disposable demonstration credential, not a production identity.
key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
identity = x509.Name([
    x509.NameAttribute(NameOID.COMMON_NAME, "Demo Delivery Approver"),
])
now = datetime.now(timezone.utc)
certificate = (
    x509.CertificateBuilder()
    .subject_name(identity)
    .issuer_name(identity)
    .public_key(key.public_key())
    .serial_number(x509.random_serial_number())
    .not_valid_before(now - timedelta(minutes=5))
    .not_valid_after(now + timedelta(days=365))
    .add_extension(x509.BasicConstraints(ca=False, path_length=None), critical=True)
    .sign(key, hashes.SHA256())
)
password = token_hex(24).encode("ascii")
pkcs12_data = pkcs12.serialize_key_and_certificates(
    name=b"Demo Delivery Approver",
    key=key,
    cert=certificate,
    cas=None,
    encryption_algorithm=serialization.BestAvailableEncryption(password),
)
```

### Step 6: Write the signed PDF and check its contents

We call the same `PDF.write()` method again, this time passing the reviewed document, destination, PKCS#12 bytes, password and the name DeliveryApproval for the signature field. Borb writes the document and produces the digital signature as part of that operation. Do not change the PDF afterward: a signature covers the signed file bytes, so editing or re-saving the PDF can invalidate it.

Notice that we do not draw a handwritten signature or alter the page appearance. Borb writes an invisible signature field; its details can be inspected in a capable PDF reader. A reader can check both the integrity of the signature and the trust it places in the associated certificate. Those are two separate questions.

Finally, we reopen the signed file with borb and compare its page count and text against the unsigned version. The pipelines collect text from each page, so the equality check helps catch unexpected differences in content. This is a useful sanity check, not a cryptographic signature verification. For that, use your reader's signature panel or the optional command shown below.

[`snippet_32_06.py`](snippet_32_06.py)

```python
output = HERE / "output.pdf"
PDF.write(
    what=reviewed,
    where_to=output,
    field_name="DeliveryApproval",
    password=password,
    pkcs12_data=pkcs12_data,
)

signed = PDF.read(output)
assert signed is not None
assert signed.get_number_of_pages() == reviewed.get_number_of_pages()
before = Pipeline([Source(), GetText()]).process(reviewed)
after = Pipeline([Source(), GetText()]).process(signed)
assert before == after, "Text changed during the signed write"

print(f"Saved signed delivery {reference}: {received} units")
```

## Run the complete example

From this article’s directory, run:

```bash
python main.py
```

The script writes `unsigned.pdf` and `output.pdf`. Both should look like the preview and show 44 of 44 units received. The latter is the digitally signed document. Because the signature is invisible, a screenshot or printout cannot prove its presence. To inspect the real signature with the optional Poppler tool, run:

```bash
pdfsig unsigned.pdf
pdfsig output.pdf
```

The first file should have no signatures. The second should report the DeliveryApproval field and Demo Delivery Approver certificate, that the document is signed, and a valid signature. The reader may also report an untrusted, unverified or expired certificate. It is possible for the signature to be mathematically valid even when the certificate is not trusted. Each successful run replaces the example files and creates a fresh certificate and signature; file bytes and signing times will differ across runs.

If a changed delivery has a quantity discrepancy, the program writes a new unsigned review record and stops before signing. An existing `output.pdf` from an earlier successful run is not replaced on that failed run. Keep each real delivery in its own folder and confirm the current run succeeded before distributing its signed PDF.

## Take it further

Try changing the quantities and regenerate the unsigned record for review. In an authorized signing workflow, use your own unsigned reviewed PDF in place of unsigned.pdf and securely load your existing PKCS#12 bytes with `Path('/secure/location/approval.p12').read_bytes()` and its password from a secure prompt such as Python's `getpass`. Never distribute a private key. Consider keeping the unsigned source and final signed files separately, with further changes requiring a new authorized review and signature.

## Want to learn more?

If you want to learn more, check out the [borb examples](https://github.com/borb-pdf/borb_examples), the [borb source code](https://github.com/borb-pdf/borb), and the [other articles in this collection](../README.md).
