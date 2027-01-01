workbook = Document()
layout = lesson_page(workbook, "01", "Group expenses with Python",
                     "A practical exercise in dictionaries, loops and reusable functions.")
layout.append_layout_element(heading("The challenge"))
layout.append_layout_element(Paragraph(
    "Imagine that your team tracks expenses as a list of purchases. "
    "You need one total for each category, not another list of individual purchases. "
    "Use a dictionary to keep a running total as you read each row.",
    font_color=INK, font_size=12, margin_bottom=12))

process = FixedColumnWidthTable(number_of_rows=2, number_of_columns=3,
                                margin_bottom=8)
for title in ("01 / INPUT", "02 / PROCESS", "03 / OUTPUT"):
    process.append_layout_element(Table.TableCell(
        Paragraph(title, font_size=10, font="Helvetica-Bold", font_color=TEAL),
        background_color=PAPER, padding_left=10, padding_top=5, padding_bottom=5, border_color=WHITE))
for detail in ("category + amount", "accumulate totals", "grouped totals"):
    process.append_layout_element(Table.TableCell(
        Paragraph(detail, font_size=11, font_color=INK),
        background_color=PAPER, padding_left=10, padding_top=5, padding_bottom=5, border_color=WHITE))
layout.append_layout_element(process)
layout.append_layout_element(heading("Read and run the example"))
layout.append_layout_element(code(example))

result = FixedColumnWidthTable(number_of_rows=3, number_of_columns=1,
                               background_color=PAPER)
for value, size, color, font in [
    ("EXPECTED RESULT", 10, TEAL, "Helvetica-Bold"),
    (str(expected), 13, INK, "Helvetica-Bold"),
    ("Run: python expense_lab.py", 10, SLATE, "Helvetica"),
]:
    result.append_layout_element(Paragraph(value, font_size=size, font_color=color,
                                           font=font))
layout.append_layout_element(result.no_borders().set_padding_on_all_cells(6, 12, 12, 6))
