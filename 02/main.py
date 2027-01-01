import csv
import hashlib
from pathlib import Path
from borb.pdf import (
    Document, Page, PDF, Paragraph, HexColor, Heading, TableOfContents,
    SingleColumnLayout, FixedColumnWidthTable, Table, UsageStatistics,
)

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

INK = HexColor("1A314B")
MUTED = HexColor("687B91")
ACCENT = HexColor("9C7538")
LIGHT = HexColor("EAF1F7")

document = Document()
cover = TableOfContents(
    table_of_contents_title="Northstar | Evidence pack",
    table_of_contents_font_color=INK,
    table_of_contents_font_size=25,
)
checks = Page()
register = Page()
for page in (cover, checks, register):
    document.append_page(page)


def review_section(page, title):
    layout = SingleColumnLayout(page, margin_top=44, margin_bottom=40)
    layout.append_layout_element(Paragraph(
        "NORTHSTAR OPERATIONS   /   INTERNAL REVIEW",
        font="Helvetica-Bold", font_size=10, font_color=ACCENT,
        margin_bottom=8,
    ))
    layout.append_layout_element(Heading(
        title, font_size=27, font_color=INK, outline_level=0, margin_top=8,
    ))
    return layout

layout = review_section(checks, "Checks and observations")
totals = FixedColumnWidthTable(number_of_rows=2, number_of_columns=2,
                              background_color=LIGHT)
for label in ("LEDGER TOTAL", "BANK LIST TOTAL"):
    totals.append_layout_element(Paragraph(
        label, font="Helvetica-Bold", font_size=10, font_color=MUTED,
    ))
for total in (ledger_total, bank_total):
    totals.append_layout_element(Paragraph(
        f"${total / 100:,.2f}", font="Helvetica-Bold", font_size=25, font_color=INK,
    ))
totals.no_borders().set_padding_on_all_cells(8, 12, 12, 8)
layout.append_layout_element(totals)

bank_by_id = {row["purchase_id"]: int(row["amount_cents"]) for row in reconciliation}
table = FixedColumnWidthTable(
    number_of_rows=len(purchases) + 1, number_of_columns=4,
    column_widths=[2, 4, 3, 3],
)
for title in ("ID", "SUPPLIER", "AMOUNT", "RESULT"):
    table.append_layout_element(Table.TableCell(
        Paragraph(title, font_size=10, font="Helvetica-Bold",
                  font_color=HexColor("FFFFFF")),
        background_color=INK,
    ))
for index, purchase in enumerate(purchases):
    amount = int(purchase["amount_cents"])
    matched = amount == bank_by_id[purchase["purchase_id"]]
    values = (purchase["purchase_id"], purchase["supplier"],
              f"${amount / 100:,.2f}", "Matched" if matched else "Investigate")
    for value in values:
        table.append_layout_element(Table.TableCell(
            Paragraph(value, font_size=11, font_color=INK),
            background_color=LIGHT if index % 2 == 0 else HexColor("F5F6F8"),
        ))
table.no_borders().set_padding_on_all_cells(9, 8, 8, 9)
layout.append_layout_element(table)
layout.append_layout_element(Paragraph(
    "The approval note records the sample selection and reviewer. "
    "A real review would also check dates, source completeness and company-specific rules.",
    font_color=MUTED,
))

layout = review_section(register, "Evidence register")
for identifier, filename, description, owner in evidence:
    card = FixedColumnWidthTable(
        number_of_rows=4, number_of_columns=1, background_color=LIGHT,
        border_color=ACCENT, border_width_left=3,
        padding_top=10, padding_bottom=10, padding_left=12, padding_right=12,
    )
    card.append_layout_element(Paragraph(
        f"{identifier}  |  {description}", font="Helvetica-Bold",
        font_size=15, font_color=INK,
    ))
    card.append_layout_element(Paragraph(
        filename, font_size=12, font_color=INK,
    ))
    card.append_layout_element(Paragraph(
        f"Owner: {owner}  |  {len(files[filename])} bytes",
        font_size=11, font_color=MUTED,
    ))
    card.append_layout_element(Paragraph(
        f"SHA-256 fingerprint: {checksums[filename]}",
        font="Courier", font_size=9, font_color=MUTED,
    ))
    card.no_borders().set_padding_on_all_cells(3, 0, 0, 3)
    layout.append_layout_element(card)

# The headings on pages 2 and 3 fill the clickable contents page.
cover.refresh(document)

# Leave room at the top for this example's two-entry contents list.
layout = SingleColumnLayout(cover, margin_top=225, margin_bottom=40)
layout.append_layout_element(Paragraph(
    "Supplier payment sample | December 2026", font_size=13, font_color=MUTED,
))
layout.append_layout_element(Paragraph(
    "REVIEW SCOPE", font="Helvetica-Bold", font_size=10,
    font_color=ACCENT, margin_bottom=5,
))
layout.append_layout_element(Paragraph(
    f"{len(purchases)} purchases  /  ${ledger_total / 100:,.2f}",
    font="Helvetica-Bold", font_size=26, font_color=INK,
    margin_top=5, margin_bottom=5,
))
layout.append_layout_element(Paragraph(
    "The demonstration reconciles purchase records against the bank list "
    "and preserves the records reviewed.", font_color=MUTED, margin_top=5,
))
layout.append_layout_element(Paragraph(
    "Supporting records", font="Helvetica-Bold", font_size=18, font_color=INK,
))
table = FixedColumnWidthTable(number_of_rows=len(evidence), number_of_columns=2,
                              column_widths=[1, 5], background_color=LIGHT)
for identifier, filename, description, owner in evidence:
    table.append_layout_element(Paragraph(identifier, font="Helvetica-Bold",
                                          font_color=ACCENT))
    table.append_layout_element(Paragraph(description, font_color=INK))
table.no_borders().set_padding_on_all_cells(8, 10, 10, 8)
layout.append_layout_element(table)
layout.append_layout_element(Paragraph(
    "All three records are attached. Open the attachments panel in your PDF "
    "viewer to save the purchase register, approval note and reconciliation. "
    "Their fingerprints are listed in the evidence register.",
    font_color=HexColor("FFFFFF"), background_color=INK, padding_top=12,
    padding_bottom=12, padding_left=12, padding_right=12,
))
layout.append_layout_element(Paragraph(
    "DEMONSTRATION ONLY  |  Fictional company and records",
    font_size=9, font_color=MUTED,
))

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
