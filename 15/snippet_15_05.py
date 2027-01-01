layout = new_layout(pack)
branded_header(layout, "MEETING AGENDA")
section_heading(layout, "Meeting agenda")
layout.append_layout_element(table(
    ("Time", "Topic", "Owner", "Duration"), agenda, [1, 4, 2, 1],
))
layout.append_layout_element(paragraph(
    "Open action register", 18, INK, True, margin_top=22,
))
for action, owner, due in [
    ("Confirm inventory count", "Operations", "19 Feb"),
    ("Prepare training schedule", "People team", "26 Feb"),
]:
    layout.append_layout_element(panel([
        paragraph(action, 14, INK, True),
        paragraph(f"Owner: {owner}  |  Due: {due}", 11, MUTED),
    ]))
footer(layout, "03")

layout = new_layout(pack)
branded_header(layout, "PERFORMANCE SUMMARY")
section_heading(layout, "Operating performance")
for label, actual, target, unit in measures:
    status_color = "36786E" if actual >= target else ACCENT
    # The progress bar fills to the target, even when actual results exceed it.
    card = FixedColumnWidthTable(
        number_of_rows=3, number_of_columns=2, column_widths=[3, 2],
        margin_bottom=18,
    )
    for element, span in [
        (paragraph(label, 14, INK, True), 2),
        (paragraph(f"{actual} {unit}", 24, INK, True), 1),
        (ProgressBar(
            value=min(actual, target), max_value=target, size=(178, 13),
            stroke_color=HexColor(status_color), fill_color=HexColor("DFE5E7"),
        ), 1),
        (paragraph(f"Target: {target} {unit}", 11, MUTED), 1),
        (paragraph("Target met" if actual >= target else "Below target",
                   10, status_color, True), 1),
    ]:
        card.append_layout_element(Table.TableCell(
            element, column_span=span, background_color=HexColor("F0F3F4"),
            padding_top=8, padding_bottom=8, padding_left=14, padding_right=14,
        ))
    layout.append_layout_element(card.no_borders())
layout.append_layout_element(paragraph(
    "The raw numbers are attached as performance.csv, so they can be checked.",
    11, MUTED,
))
footer(layout, "04")
