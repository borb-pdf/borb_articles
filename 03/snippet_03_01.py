import json
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
from borb.pdf import (
    Document, Page, PDF, Paragraph, HexColor, LayoutElement,
    SingleColumnLayout, FixedColumnWidthTable, Table, UsageStatistics,
)

UsageStatistics.opt_out()
HERE = Path(__file__).resolve().parent
brief = json.loads((HERE / "request.json").read_text(encoding="utf-8"))
catalog = json.loads((HERE / "catalog.json").read_text(encoding="utf-8"))
