layout = review_section(checks, "Checks and observations")
totals = FixedColumnWidthTable(number_of_rows=2, number_of_columns=2,
                              background_color=LIGHT)
for label in ("LEDGER TOTAL", "BANK LIST TOTAL"):
    totals.append_layout_element(Paragraph(
        label, font="Helvetica-Bold", font_size=10, font_color=MUTED,
    ))
for total in (ledger_total, bank_total):
    totals.append_layout_element(Paragraph(
        f"${total / 100:,.2f}", font="Helvetica-Bold", font_size=25, font_color=INK,
    ))
totals.no_borders().set_padding_on_all_cells(8, 12, 12, 8)
layout.append_layout_element(totals)

bank_by_id = {row["purchase_id"]: int(row["amount_cents"]) for row in reconciliation}
table = FixedColumnWidthTable(
    number_of_rows=len(purchases) + 1, number_of_columns=4,
    column_widths=[2, 4, 3, 3],
)
for title in ("ID", "SUPPLIER", "AMOUNT", "RESULT"):
    table.append_layout_element(Table.TableCell(
        Paragraph(title, font_size=10, font="Helvetica-Bold",
                  font_color=HexColor("FFFFFF")),
        background_color=INK,
    ))
for index, purchase in enumerate(purchases):
    amount = int(purchase["amount_cents"])
    matched = amount == bank_by_id[purchase["purchase_id"]]
    values = (purchase["purchase_id"], purchase["supplier"],
              f"${amount / 100:,.2f}", "Matched" if matched else "Investigate")
    for value in values:
        table.append_layout_element(Table.TableCell(
            Paragraph(value, font_size=11, font_color=INK),
            background_color=LIGHT if index % 2 == 0 else HexColor("F5F6F8"),
        ))
table.no_borders().set_padding_on_all_cells(9, 8, 8, 9)
layout.append_layout_element(table)
layout.append_layout_element(Paragraph(
    "The approval note records the sample selection and reviewer. "
    "A real review would also check dates, source completeness and company-specific rules.",
    font_color=MUTED,
))
