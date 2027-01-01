from pathlib import Path
from math import exp
import random
import csv
import io
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from borb.pdf import (
    Chart, Document, Equation, HexColor, Page, Paragraph, PDF,
    FixedColumnWidthTable, SingleColumnLayout, Table,
)

OUTPUT = Path(__file__).resolve().parent
random.seed(42)
minutes = list(range(0, 31, 5))
rooms = {"Cool room": 18, "Warm room": 26}
measurements = {}
for label, ambient in rooms.items():
    measurements[label] = [
        round(ambient + (80 - ambient) * exp(-0.055 * t) + random.uniform(-0.3, 0.3), 2)
        for t in minutes
    ]
csv_data = io.StringIO()
writer = csv.writer(csv_data)
writer.writerow(["minute", *rooms])
for i, t in enumerate(minutes):
    writer.writerow([t, *[f"{measurements[room][i]:.2f}" for room in rooms]])
print(csv_data.getvalue())
