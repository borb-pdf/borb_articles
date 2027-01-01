page = new_page(workbook, "02", "Try it yourself", "Three challenges. Write your own code before reading the solutions.")
exercises = [
    ("1. Add a new expense", "The team buys another train ticket costing 7. Add the row to expenses. What is the new train total?"),
    ("2. Filter the rows", "Create a list containing only expenses with an amount greater than 10. Run totals_by_category on that list and check the new totals."),
    ("3. Find the biggest category", "Use the dictionary returned by totals_by_category to find the category with the largest total. Return the name and the amount."),
]
for i, (title, problem) in enumerate(exercises):
    top = 136 + i * 207
    label(page, title, top, 18, TEAL, True)
    paragraph(page, problem, top + 32, 52)
    for line in range(4):
        box(page, 48, top + 94 + line * 20, 499, 1, HexColor("D6E0E2"))

page = new_page(workbook, "03", "Check your answers", "Compare the result and the approach, not the exact wording.")
label(page, "1. Adding a row", 135, 18, TEAL, True)
code(page, 'expenses.append(("train", 7))\nprint(totals_by_category(expenses)["train"])', 165, 79)
paragraph(page, "The result is 27. The loop adds the new ticket to the train total, which was 20.", 249, 35)
label(page, "2. Filtering purchases", 295, 18, TEAL, True)
code(page, 'large = [row for row in expenses if row[1] > 10]\nprint(totals_by_category(large))', 325, 79)
paragraph(page, "The result is {'train': 12, 'lunch': 32}. Only the two lunches and the first train ticket cost more than 10.", 410, 45)
label(page, "3. The biggest category", 474, 18, TEAL, True)
code(page, 'totals = totals_by_category(expenses)\ncategory = max(totals, key=totals.get)\nprint(category, totals[category])', 504, 100)
paragraph(page, "The result is lunch 32. Pass totals.get to max so Python compares each category's amount rather than its name.", 610, 60)
PDF.write(what=workbook, where_to=HERE / "output.pdf")
