import csv
from pathlib import Path
from collections import defaultdict

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from borb.pdf import (
    Document, Page, PDF, Paragraph, HexColor, Sparkline, Chart,
    SingleColumnLayout, FixedColumnWidthTable, Table, UsageStatistics,
)

UsageStatistics.opt_out()
HERE = Path(__file__).resolve().parent
sales_file = HERE / "sales.csv"
with sales_file.open(newline="", encoding="utf-8") as source:
    sales = list(csv.DictReader(source))
months = sorted({row["month"] for row in sales})
regions = sorted({row["region"] for row in sales})
for row in sales:
    for field in ("revenue", "orders", "cost"):
        row[field] = int(row[field])
