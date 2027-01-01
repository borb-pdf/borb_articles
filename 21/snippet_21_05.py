text(page, "State ranking", 48, 551, 499, 18, NAVY, True)
text(page, "MARKET", 48, 579, 132, 9, MUTED, True)
text(page, "Q2 REVENUE", 180, 579, 217, 9, MUTED, True)
text(page, "USD k", 408, 579, 62, 9, MUTED, True)
text(page, "CHANGE", 480, 579, 70, 9, MUTED, True)
maximum = max(current for previous, current in sales.values())
for i, state in enumerate(ranked):
    previous, current = sales[state]
    y = 597 + i * 22
    text(page, state, 48, y, 128, 10)
    block(page, 180, y, round(210 * current / maximum), 11, TEAL)
    text(page, str(current), 408, y, 64, 10, NAVY, True)
    text(page, f"{100*(current/previous-1):+.1f}%", 480, y, 70, 10, MUTED)
text(page, "Q2 regional operations review", 48, 812, 460, 9, MUTED)
text(page, "01", 520, 812, 25, 9, MUTED)
PDF.write(what=document, where_to=HERE / "output.pdf")
print(f"Q2 revenue: USD {current_total:,}k ({growth:+.1f}%).")
