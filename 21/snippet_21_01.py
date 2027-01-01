from pathlib import Path

from borb.pdf import (Chunk, Document, FixedColumnWidthTable, HexColor,
    MapOfTheContiguousUnitedStatesOfAmerica, Page, Paragraph, PDF,
    ProgressBar, SingleColumnLayout, Space, Table)

HERE = Path(__file__).resolve().parent
# Fictional quarterly sales, in thousands of US dollars.
sales = {
    "California": (142, 175),
    "Texas": (97, 112),
    "New York": (66, 94),
    "Illinois": (83, 80),
    "Washington": (48, 71),
    "Florida": (35, 44),
    "Colorado": (24, 31),
    "Georgia": (16, 20),
}
previous_total = sum(previous for previous, current in sales.values())
current_total = sum(current for previous, current in sales.values())
growth = 100 * (current_total / previous_total - 1)
ranked = sorted(sales, key=lambda state: sales[state][1], reverse=True)
