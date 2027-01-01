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
