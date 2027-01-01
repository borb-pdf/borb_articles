box(page, 34, 306, 527, 248, "FFFFFF")
label(page, "Six months of sales", 48, 320, 495, 15, INK, True)
fig, axis = plt.subplots(figsize=(7, 2.45), dpi=128)
axis.bar([m[-2:] for m in months], [v / 1000 for v in revenue],
         color=["#7CAEA9"] * (len(months) - 1) + ["#137F78"])
axis.axhline(target / 1000, color="#A35D36", linestyle="--", linewidth=1.5, label="Target")
axis.set_ylabel("Revenue ($000)")
axis.set_xlabel("Month")
axis.spines[["top", "right"]].set_visible(False)
axis.grid(axis="y", alpha=0.15)
axis.set_axisbelow(True)
axis.legend(loc="upper left", frameon=False)
fig.tight_layout()
Chart(plt, size=(495, 174)).paint((48, H - 530, 495, 174), page)
plt.close(fig)

box(page, 34, 570, 527, 192, "FFFFFF")
label(page, "Latest month by region", 48, 585, 495, 15, INK, True)
label(page, "REGION", 48, 614, 170, 9, MUTED, True)
label(page, "REVENUE", 294, 614, 130, 9, MUTED, True)
label(page, "SHARE", 441, 614, 95, 9, MUTED, True)
for i, (region, amount) in enumerate(sorted(region_totals.items(), key=lambda p: -p[1])):
    top = 635 + i * 25
    box(page, 48, top - 4, 499, 23, LIGHT if i % 2 == 0 else "F5F7F9")
    label(page, region, 57, top, 225, 11)
    label(page, f"${amount:,}", 294, top, 130, 11)
    label(page, f"{100 * amount / revenue[-1]:.1f}%", 441, top, 95, 11)
status = "above" if revenue[-1] >= target else "below"
label(page, f"Result: sales are ${abs(revenue[-1] - target):,} {status} target.",
      48, 723, 495, 11, ACCENT, True)
