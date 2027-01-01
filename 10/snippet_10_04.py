columns = [44, 584, 1124]
for x, heading in zip(columns, ["01 / QUESTION & METHOD", "02 / MEASUREMENTS", "03 / RESULTS"]):
    block(x, 236, 516, 51, TEAL)
    text(heading, x + 17, 246, 490, 22, WHITE, True)

x = columns[0]
text("Research question", x, 319, 510, 34, INK, True)
paragraph("Does a warmer room keep hot water warmer after thirty minutes?",
          x, 368, 500, 140, 27)
text("Simulation model", x, 500, 510, 32, INK, True)
paragraph("Both cups start at 80 C. We model cooling toward either 18 C or 26 C and sample the result every five minutes.",
          x, 550, 500, 200, 25)
Equation(r"T(t)=T_a+(T_0-T_a)e^{-kt}", font_size=34,
         font_color=INK, size=(500, 90)).paint((x, HEIGHT - 826, 500, 90), page)
paragraph("The same cooling constant k = 0.055 per minute is used in both simulations. Small seeded noise mimics measurement variation.",
          x, 857, 500, 210, 24)

x = columns[1]
Chart(matplotlib_plt=plt, size=(516, 395)).paint(
    (x, HEIGHT - 710, 516, 395), page
)
plt.close(fig)
paragraph("Figure 1. Simulated temperature at five-minute intervals. Both curves approach the room temperature, but the warmer room retains more heat.",
          x, 735, 516, 200, 24)
block(x, 955, 516, 96, PALE)
text("Transparent data", x + 16, 968, 480, 26, TEAL, True)
text("Open the attached CSV to inspect the values.", x + 16, 1007, 480, 20)

x = columns[2]
block(x, 320, 516, 146, PALE)
text(f"{difference:.2f} C", x + 17, 329, 470, 58, TEAL, True)
paragraph("Warmer cup after 30 minutes", x + 17, 407, 480, 55, 24)
text("Initial and final temperatures (C)", x, 502, 515, 27, INK, True)
for i, (room, values) in enumerate(measurements.items()):
    top = 560 + 85 * i
    block(x, top, 516, 75, LIGHT)
    text(room, x + 12, top + 7, 240, 24, INK, True)
    text(f"{values[0]:.2f} to {values[-1]:.2f}", x + 260, top + 7, 245, 24)
    text(f"Drop: {drops[room]:.2f} C", x + 12, top + 42, 470, 19, GRAY)
text("Conclusion", x, 785, 510, 32, INK, True)
paragraph(f"The warm-room cup finished {difference:.2f} C hotter. This result is consistent with the cooling model under the chosen assumptions.",
          x, 832, 510, 182, 25)
paragraph("Limitation: this is a simulation, not a measured physical experiment.",
          x, 1018, 510, 88, 20)
block(44, 1114, 1596, 3, TEAL)
text("SIMULATED EXAMPLE / Python + borb + Matplotlib", 44, 1135, 1596, 22, GRAY)
