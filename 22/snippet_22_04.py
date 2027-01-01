layout = lesson_page(workbook, "02", "Try it yourself",
                     "Three challenges. Write your own code before reading the solutions.")
exercises = [
    ("1. Add a new expense", "The team buys another train ticket costing 7. Add the row to expenses. What is the new train total?"),
    ("2. Filter the rows", "Create a list containing only expenses with an amount greater than 10. Run totals_by_category on that list and check the new totals."),
    ("3. Find the biggest category", "Use the dictionary returned by totals_by_category to find the category with the largest total. Return the name and the amount."),
]
for title, problem in exercises:
    layout.append_layout_element(heading(title))
    layout.append_layout_element(Paragraph(problem, font_size=12, font_color=INK,
                                           margin_bottom=12))
    for _ in range(4):
        layout.append_layout_element(rule(HexColor("D6E0E2"), margin_top=18))

layout = lesson_page(workbook, "03", "Check your answers",
                     "Compare the result and the approach, not the exact wording.")
for title, solution, explanation in [
    ("1. Adding a row",
     'expenses.append(("train", 7))\nprint(totals_by_category(expenses)["train"])',
     "The result is 27. The loop adds the new ticket to the train total, which was 20."),
    ("2. Filtering purchases",
     'large = [row for row in expenses if row[1] > 10]\nprint(totals_by_category(large))',
     "The result is {'train': 12, 'lunch': 32}. Only the two lunches and the first train ticket cost more than 10."),
    ("3. The biggest category",
     'totals = totals_by_category(expenses)\ncategory = max(totals, key=totals.get)\nprint(category, totals[category])',
     "The result is lunch 32. Pass totals.get to max so Python compares each category's amount rather than its name."),
]:
    layout.append_layout_element(heading(title))
    layout.append_layout_element(code(solution))
    layout.append_layout_element(Paragraph(explanation, font_size=12, font_color=INK,
                                          margin_bottom=8))
PDF.write(what=workbook, where_to=HERE / "output.pdf")
assert workbook.get_number_of_pages() == 3
