layout = chapter(access, "Get connected", "A simple route from a request to usable access")
layout.append_layout_element(text(
    "Start with your buddy. Request only the accounts needed for your role. Confirm that your access works before beginning a task.", 13))

diagram = """flowchart TD
    A[Agree tools and request access] --> B{Approved?}
    B -->|Yes| C[Activate and verify]
    B -->|No| D[Ask buddy]
    D --> A
"""
layout.append_layout_element(Mermaid(diagram, size=(235, 300),
                                     horizontal_alignment=LayoutElement.HorizontalAlignment.MIDDLE))
steps = FixedColumnWidthTable(number_of_rows=3, number_of_columns=2,
                              column_widths=[23, 77])
for title, detail in [
    ("Request", "Ask your buddy which tools your role actually needs."),
    ("Activate", "Use the invitation from the approved account owner."),
    ("Verify", "Check that you can open the shared project and report any issue."),
]:
    steps.append_layout_element(cell(text(title, 13, TEAL, True), LIGHT))
    steps.append_layout_element(cell(text(detail, 11), LIGHT))
layout.append_layout_element(steps.no_borders())
footer(layout, 4)
