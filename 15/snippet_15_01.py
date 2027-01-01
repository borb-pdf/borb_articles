from pathlib import Path
import csv

from borb.pdf import (
    Document, FixedColumnWidthTable, Heading, HexColor, Paragraph, Page, PDF,
    ProgressBar, SingleColumnLayout, Table, TableOfContents, UnorderedList,
)

HERE = Path(__file__).resolve().parent
INK = "21354C"
MUTED = "62748A"
ACCENT = "A96836"
PALE = "F4EEE5"
WHITE = "FFFFFF"

meeting_date = "Monday, 15 February 2027"
agenda = [
    ("09:00", "Consent and action register", "Chair", "5 min"),
    ("09:05", "Operating performance", "Finance", "15 min"),
    ("09:20", "Capacity proposal", "Operations", "20 min"),
    ("09:40", "Other business", "All", "10 min"),
]
measures = [
    ("Orders dispatched", 920, 1000, "orders"),
    ("On-time deliveries", 96, 95, "%"),
    ("Customer satisfaction", 89, 90, "%"),
]
costs = [
    ("Packing station", 12000),
    ("Installation", 2200),
    ("Training", 1800),
    ("Contingency", 1600),
]
requested_budget = sum(value for _, value in costs)
assert requested_budget == 17600
