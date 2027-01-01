from pathlib import Path
from textwrap import dedent

from borb.pdf import (CodeSnippet, Document, FixedColumnWidthTable, HexColor,
    Page, Paragraph, PDF, SingleColumnLayout, Space, Table)

HERE = Path(__file__).resolve().parent
# The code that students will see and run in the workbook.
example = dedent('''
    expenses = [
        ("coffee", 4), ("train", 12),
        ("lunch", 18), ("train", 8),
        ("coffee", 5), ("lunch", 14),
    ]

    def totals_by_category(rows):
        totals = {}
        for category, amount in rows:
            totals[category] = totals.get(category, 0) + amount
        return totals

    print(totals_by_category(expenses))
''').strip()
(HERE / "expense_lab.py").write_text(example + "\n", encoding="utf-8")
namespace = {}
exec(example, namespace)
expected = namespace["totals_by_category"](namespace["expenses"])
assert expected == {"coffee": 9, "train": 20, "lunch": 32}
