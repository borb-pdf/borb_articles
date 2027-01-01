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
