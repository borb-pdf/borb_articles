from pathlib import Path
from decimal import Decimal, InvalidOperation
import csv

from borb.pdf import (
    Document, FixedColumnWidthTable, GetTables, HexColor, Page,
    Paragraph, PDF, Pipeline, SingleColumnLayout, Source, Table,
)

folder = Path(__file__).resolve().parent
invoice_paths = sorted((folder / "invoices").glob("*.pdf"))
if not invoice_paths:
    raise ValueError("No PDF invoices found in invoices/")

expected_headers = ("Item", "Quantity", "Unit EUR", "Amount EUR")
cent = Decimal("0.01")
