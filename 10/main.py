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

drops = {
    room: values[0] - values[-1] for room, values in measurements.items()
}
difference = measurements["Warm room"][-1] - measurements["Cool room"][-1]
fig, ax = plt.subplots(figsize=(7, 5), dpi=160)
for label, color in zip(rooms, ["#197A89", "#D18A36"]):
    ax.plot(minutes, measurements[label], marker="o", linewidth=2.8,
            label=label, color=color)
ax.set(xlabel="Time (minutes)", ylabel="Temperature (°C)",
       xlim=(-1, 31))
ax.xaxis.label.set_size(16)
ax.yaxis.label.set_size(16)
ax.tick_params(labelsize=14)
ax.grid(axis="y", alpha=0.25)
ax.spines[["top", "right"]].set_visible(False)
ax.legend(frameon=False, fontsize=14)
fig.tight_layout()

INK = HexColor("15334B")
TEAL = HexColor("197A89")
PALE = HexColor("EAF4F4")
GRAY = HexColor("536877")
WHITE = HexColor("FFFFFF")
LIGHT = HexColor("F4F6F7")

document = Document()
page = Page(width_in_points=1684, height_in_points=1191)  # A2 landscape
document.append_page(page)
layout = SingleColumnLayout(
    page, margin_left=44, margin_right=44, margin_top=44, margin_bottom=44,
)

banner = FixedColumnWidthTable(3, 1, background_color=INK)
for value, size, bold in [
    ("THERMAL SYSTEMS  /  RESEARCH POSTER", 23, True),
    ("How a room changes the cooling of water", 58, True),
    ("A reproducible simulation  |  Method, measurements and results", 24, False),
]:
    banner.append_layout_element(Table.TableCell(
        Paragraph(value, font_size=size, font_color=WHITE,
                  font="Helvetica-Bold" if bold else "Helvetica"),
        padding_left=24, padding_right=24, padding_top=12, padding_bottom=12,
    ))
layout.append_layout_element(banner.no_borders())

# Each panel is a one-column table. Its rows grow to fit their own contents.
def panel(title, elements):
    table = FixedColumnWidthTable(len(elements) + 1, 1)
    table.append_layout_element(Table.TableCell(
        Paragraph(title, font_size=23, font_color=WHITE, font="Helvetica-Bold"),
        background_color=TEAL,
        padding_top=16, padding_bottom=16, padding_left=14, padding_right=14,
    ))
    for element in elements:
        table.append_layout_element(Table.TableCell(
            element, padding_top=15, padding_bottom=15,
        ))
    return table.no_borders()


method = panel("01 / QUESTION & METHOD", [
    Paragraph("Research question", font_size=34, font="Helvetica-Bold", font_color=INK),
    Paragraph("Does a warmer room keep hot water warmer after thirty minutes?",
              font_size=30, font_color=INK),
    Paragraph("Simulation model", font_size=32, font="Helvetica-Bold", font_color=INK),
    Paragraph("Both cups start at 80 C. We model cooling toward either 18 C or 26 C "
              "and sample the result every five minutes.", font_size=28, font_color=INK),
    Equation(r"T(t)=T_a+(T_0-T_a)e^{-kt}", font_size=34,
             font_color=INK, size=(480, 90)),
    Paragraph("The same cooling constant k = 0.055 per minute is used in both "
              "simulations. Small seeded noise mimics measurement variation.",
              font_size=26, font_color=GRAY),
])
chart = Chart(matplotlib_plt=plt, size=(492, 395))
plt.close(fig)
observations = panel("02 / MEASUREMENTS", [
    chart,
    Paragraph("Figure 1. Simulated temperature at five-minute intervals. Both "
              "curves approach the room temperature, but the warmer room retains more heat.",
              font_size=26, font_color=INK),
    Paragraph("Transparent data", font_size=30, font_color=TEAL,
              font="Helvetica-Bold"),
    Paragraph("Open the attached CSV to inspect the values.",
              font_size=24, font_color=GRAY),
])

temperatures = FixedColumnWidthTable(3, 4, column_widths=[34, 22, 22, 22])
for column in ["Room", "Initial", "Final", "Drop"]:
    temperatures.append_layout_element(Table.TableCell(
        Paragraph(column, font_size=21, font="Helvetica-Bold", font_color=WHITE),
        background_color=TEAL, padding_top=12, padding_bottom=12,
        padding_left=8, padding_right=8,
    ))
for room, values in measurements.items():
    for value in (room, f"{values[0]:.2f}", f"{values[-1]:.2f}", f"{drops[room]:.2f}"):
        temperatures.append_layout_element(Table.TableCell(
            Paragraph(value, font_size=21, font_color=INK),
            background_color=LIGHT, padding_top=12, padding_bottom=12,
            padding_left=8, padding_right=8,
        ))
temperatures.no_borders()
results = panel("03 / RESULTS", [
    Paragraph(f"{difference:.2f} C", font_size=58, font_color=TEAL,
              font="Helvetica-Bold", background_color=PALE,
              padding_top=12, padding_bottom=12, padding_left=14, padding_right=14),
    Paragraph("Warmer cup after 30 minutes", font_size=26, font_color=INK),
    Paragraph("Temperature change (C)", font_size=27,
              font="Helvetica-Bold", font_color=INK),
    temperatures,
    Paragraph("Conclusion", font_size=32, font="Helvetica-Bold", font_color=INK),
    Paragraph(f"The warm-room cup finished {difference:.2f} C hotter. This result is "
              "consistent with the cooling model under the chosen assumptions.",
              font_size=25, font_color=INK),
    Paragraph("Limitation: this is a simulation, not a measured physical experiment.",
              font_size=22, font_color=GRAY),
])

# Put the three panels side by side, with padding between them.
columns = FixedColumnWidthTable(1, 3)
for section in (method, observations, results):
    columns.append_layout_element(Table.TableCell(
        section, padding_left=16, padding_right=16,
    ))
layout.append_layout_element(columns.no_borders())
layout.append_layout_element(Paragraph(
    "SIMULATED EXAMPLE  /  Python + borb + Matplotlib",
    font_size=22, font_color=GRAY, margin_top=20,
    border_color=TEAL, border_width_top=3, padding_top=12,
))

assert difference > 0
document.append_file("simulated_measurements.csv", csv_data.getvalue().encode("utf-8"))
PDF.write(what=document, where_to=OUTPUT / "output.pdf")
print(f"Final temperature difference: {difference:.2f} C")
