import csv
import hashlib
from pathlib import Path
from borb.pdf import Document, Page, PDF, Chunk, Paragraph, Shape, HexColor, Heading, TableOfContents, UsageStatistics

UsageStatistics.opt_out()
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

INK, MUTED, ACCENT, LIGHT, PAPER = "1A314B", "687B91", "9C7538", "E9EFEF", "FFFFFF"
W, H = 595, 842

def box(page, x, top, width, height, color):
    Shape(
        coordinates=[(0, 0), (width, 0), (width, height), (0, height), (0, 0)],
        fill_color=HexColor(color), stroke_color=None,
    ).paint((x, H - top - height, width, height), page)


def label(page, value, x, top, width, size=11, color=INK, bold=False):
    text = Chunk(str(value), font="Helvetica-Bold" if bold else "Helvetica",
                 font_color=HexColor(color), font_size=size)
    text_width, text_height = text.get_size((width, 100))
    assert text_width <= width, f"Text too wide: {value}"
    text.paint((x, H - top - text_height, width, text_height), page)


def paragraph(page, value, x, top, width, size=11, color=INK):
    text = Paragraph(value, font_size=size, font_color=HexColor(color))
    _, height = text.get_size((width, 200))
    text.paint((x, H - top - height, width, height), page)
    return height

document = Document()
cover = TableOfContents(width_in_points=W, height_in_points=H,
                        table_of_contents_title="Evidence pack | Contents",
                        table_of_contents_font_color=HexColor(INK),
                        table_of_contents_font_size=24)
checks = Page(width_in_points=W, height_in_points=H)
register = Page(width_in_points=W, height_in_points=H)
pages = [cover, checks, register]
for page in pages:
    document.append_page(page)


def decorate_frame(page, index):
    box(page, 0, 0, W, 73, INK)
    label(page, "NORTHSTAR OPERATIONS   /   INTERNAL REVIEW", 34, 28, 527, 11, "FFFFFF", True)
    box(page, 34, 790, 527, 2, "DFE6EC")
    label(page, "DEMONSTRATION ONLY  |  Fictional company and records", 34, 808, 460, 9, MUTED)
    label(page, f"{index:02} / 03", 515, 808, 46, 9, MUTED)


def section_heading(page, title):
    heading = Heading(title, font_size=27, font_color=HexColor(INK), outline_level=0,
                      padding_top=1, padding_bottom=1)
    _, height = heading.get_size((527, 100))
    heading.paint((34, H - 111 - height, 527, height), page)

def decorate_cover():
    label(cover, "Supplier payment sample | December 2026", 34, 242, 527, 14, MUTED)
    box(cover, 34, 280, 527, 118, "EAF1F7")
    label(cover, "REVIEW SCOPE", 49, 297, 497, 10, ACCENT, True)
    label(cover, f"{len(purchases)} purchases  /  ${ledger_total / 100:,.2f}", 49, 322, 497, 26, INK, True)
    paragraph(cover, "The demonstration reconciles purchase records against the bank list and preserves the records reviewed.",
              49, 358, 497, 11, MUTED)
    label(cover, "Supporting records", 34, 433, 527, 20, INK, True)
    for i, (identifier, filename, description, owner) in enumerate(evidence):
        top = 471 + i * 34
        box(cover, 34, top, 527, 30, "F1F4F7")
        box(cover, 34, top, 4, 30, ACCENT)
        label(cover, identifier + "  |  " + description, 48, top + 8, 499, 12, INK, True)
    box(cover, 34, 607, 527, 109, INK)
    label(cover, "ALL 3 RECORDS ARE ATTACHED", 50, 628, 495, 12, "F5CA79", True)
    paragraph(cover, "Open the attachments panel in your PDF viewer to save the purchase register, approval note and reconciliation. Their fingerprints are listed in the evidence register.",
              50, 656, 495, 12, "FFFFFF")

section_heading(checks, "Checks and observations")
label(checks, "Ledger total", 34, 158, 250, 12, MUTED, True)
label(checks, f"${ledger_total / 100:,.2f}", 34, 181, 250, 25, INK, True)
label(checks, "Bank list total", 310, 158, 250, 12, MUTED, True)
label(checks, f"${bank_total / 100:,.2f}", 310, 181, 250, 25, INK, True)
bank_by_id = {row["purchase_id"]: int(row["amount_cents"]) for row in reconciliation}
for i, purchase in enumerate(purchases):
    top = 244 + i * 56
    matched = int(purchase["amount_cents"]) == bank_by_id[purchase["purchase_id"]]
    box(checks, 34, top, 527, 48, "EAF1F7" if i % 2 == 0 else "F5F6F8")
    label(checks, purchase["purchase_id"], 48, top + 7, 90, 13, INK, True)
    label(checks, purchase["supplier"], 150, top + 7, 210, 13, INK)
    label(checks, f"${int(purchase['amount_cents']) / 100:,.2f}", 380, top + 7, 160, 13)
    label(checks, "Matched amount" if matched else "Investigate amount", 150, top + 27, 375, 10, ACCENT)
paragraph(checks, "The approval note records the sample selection and reviewer. A real review would also check dates, source completeness and company-specific rules.",
          34, 478, 527, 12)

section_heading(register, "Evidence register")
for i, (identifier, filename, description, owner) in enumerate(evidence):
    top = 175 + i * 166
    box(register, 34, top, 527, 151, "F1F4F7")
    label(register, f"{identifier}  |  {description}", 48, top + 13, 499, 15, INK, True)
    label(register, filename, 48, top + 43, 499, 12, INK)
    label(register, f"Owner: {owner}  |  {len(files[filename])} bytes", 48, top + 63, 499, 11, MUTED)
    label(register, "SHA-256 fingerprint", 48, top + 89, 499, 10, ACCENT, True)
    label(register, checksums[filename][:32], 48, top + 107, 499, 10, MUTED)
    label(register, checksums[filename][32:], 48, top + 124, 499, 10, MUTED)
# The two headings add clickable entries to the contents page.
cover.refresh(document)
decorate_cover()
for index, page in enumerate(pages, 1):
    decorate_frame(page, index)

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
