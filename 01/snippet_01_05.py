layout.append_layout_element(Paragraph(
    "Six months of sales", font="Helvetica-Bold", font_size=16,
    font_color=INK, margin_bottom=3,
))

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
layout.append_layout_element(Chart(plt, size=(510, 179), margin_top=3))
plt.close(fig)

layout.append_layout_element(Paragraph(
    "Latest month by region", font="Helvetica-Bold", font_size=16,
    font_color=INK, margin_bottom=5,
))
table = FixedColumnWidthTable(
    number_of_rows=len(regions) + 1, number_of_columns=3,
    column_widths=[5, 3, 2], margin_top=5, margin_bottom=6,
)
for title in ("REGION", "REVENUE", "SHARE"):
    table.append_layout_element(Table.TableCell(
        Paragraph(title, font_size=10, font="Helvetica-Bold",
                  font_color=HexColor("FFFFFF")),
        background_color=INK,
    ))
for index, (region, amount) in enumerate(sorted(region_totals.items(), key=lambda p: -p[1])):
    for value in (region, f"${amount:,}", f"{100 * amount / revenue[-1]:.1f}%"):
        table.append_layout_element(Table.TableCell(
            Paragraph(value, font_size=11, font_color=INK),
            background_color=LIGHT if index % 2 == 0 else HexColor("F5F7F9"),
        ))
table.no_borders().set_padding_on_all_cells(6, 10, 10, 6)
layout.append_layout_element(table)

status = "above" if revenue[-1] >= target else "below"
layout.append_layout_element(Paragraph(
    f"Result: sales are ${abs(revenue[-1] - target):,} {status} target.",
    font="Helvetica-Bold", font_color=ACCENT, font_size=11, margin_top=6,
))
