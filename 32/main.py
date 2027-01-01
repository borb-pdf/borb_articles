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
