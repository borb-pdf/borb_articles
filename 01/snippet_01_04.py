cards = [
    ("REVENUE", f"${revenue[-1]:,}", revenue, f"{change:+.1f}% vs. last month"),
    ("ORDERS", f"{orders[-1]:,}", orders, "Orders in latest month"),
    ("GROSS MARGIN", f"{margin[-1]:.1f}%", margin, "Revenue after listed costs"),
]
for index, (title, value, trend, note) in enumerate(cards):
    x = 34 + index * 179
    box(page, x, 153, 169, 137, "FFFFFF")
    label(page, title, x + 12, 168, 145, 10, MUTED, True)
    label(page, value, x + 12, 189, 145, 23, INK, True)
    Sparkline(trend, size=(142, 31), stroke_color=HexColor(ACCENT),
              fill_color=HexColor(LIGHT), line_width=2).paint(
                  (x + 12, H - 246, 145, 31), page)
    label(page, note, x + 12, 258, 145, 9, MUTED)
