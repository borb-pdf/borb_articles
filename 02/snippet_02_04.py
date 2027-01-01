layout = review_section(register, "Evidence register")
for identifier, filename, description, owner in evidence:
    card = FixedColumnWidthTable(
        number_of_rows=4, number_of_columns=1, background_color=LIGHT,
        border_color=ACCENT, border_width_left=3,
        padding_top=10, padding_bottom=10, padding_left=12, padding_right=12,
    )
    card.append_layout_element(Paragraph(
        f"{identifier}  |  {description}", font="Helvetica-Bold",
        font_size=15, font_color=INK,
    ))
    card.append_layout_element(Paragraph(
        filename, font_size=12, font_color=INK,
    ))
    card.append_layout_element(Paragraph(
        f"Owner: {owner}  |  {len(files[filename])} bytes",
        font_size=11, font_color=MUTED,
    ))
    card.append_layout_element(Paragraph(
        f"SHA-256 fingerprint: {checksums[filename]}",
        font="Courier", font_size=9, font_color=MUTED,
    ))
    card.no_borders().set_padding_on_all_cells(3, 0, 0, 3)
    layout.append_layout_element(card)

# The headings on pages 2 and 3 fill the clickable contents page.
cover.refresh(document)

# Leave room at the top for this example's two-entry contents list.
layout = SingleColumnLayout(cover, margin_top=225, margin_bottom=40)
layout.append_layout_element(Paragraph(
    "Supplier payment sample | December 2026", font_size=13, font_color=MUTED,
))
layout.append_layout_element(Paragraph(
    "REVIEW SCOPE", font="Helvetica-Bold", font_size=10,
    font_color=ACCENT, margin_bottom=5,
))
layout.append_layout_element(Paragraph(
    f"{len(purchases)} purchases  /  ${ledger_total / 100:,.2f}",
    font="Helvetica-Bold", font_size=26, font_color=INK,
    margin_top=5, margin_bottom=5,
))
layout.append_layout_element(Paragraph(
    "The demonstration reconciles purchase records against the bank list "
    "and preserves the records reviewed.", font_color=MUTED, margin_top=5,
))
layout.append_layout_element(Paragraph(
    "Supporting records", font="Helvetica-Bold", font_size=18, font_color=INK,
))
table = FixedColumnWidthTable(number_of_rows=len(evidence), number_of_columns=2,
                              column_widths=[1, 5], background_color=LIGHT)
for identifier, filename, description, owner in evidence:
    table.append_layout_element(Paragraph(identifier, font="Helvetica-Bold",
                                          font_color=ACCENT))
    table.append_layout_element(Paragraph(description, font_color=INK))
table.no_borders().set_padding_on_all_cells(8, 10, 10, 8)
layout.append_layout_element(table)
layout.append_layout_element(Paragraph(
    "All three records are attached. Open the attachments panel in your PDF "
    "viewer to save the purchase register, approval note and reconciliation. "
    "Their fingerprints are listed in the evidence register.",
    font_color=HexColor("FFFFFF"), background_color=INK, padding_top=12,
    padding_bottom=12, padding_left=12, padding_right=12,
))
layout.append_layout_element(Paragraph(
    "DEMONSTRATION ONLY  |  Fictional company and records",
    font_size=9, font_color=MUTED,
))
