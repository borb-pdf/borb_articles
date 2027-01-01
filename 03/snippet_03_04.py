paragraph(page, brief["summary"], 34, 264, 527, 12, INK)
label(page, "Scope and investment", 34, 321, 527, 18, INK, True)
box(page, 34, 357, 527, 29, INK)
columns = [34 + 11, 328, 385, 484]
for x, heading, width in zip(columns, ["SERVICE", "QTY", "UNIT", "TOTAL"], [270, 50, 90, 70]):
    label(page, heading, x, 367, width, 9, "FFFFFF", True)
for i, (name, quantity, unit, amount) in enumerate(lines):
    top = 386 + i * 42
    if top + 42 > 565:
        raise ValueError("This single-page example allows at most four services")
    box(page, 34, top, 527, 41, LIGHT if i % 2 == 0 else "FFFFFF")
    for x, value, width in zip(columns, [name, str(quantity), money(unit), money(amount)], [270, 50, 90, 70]):
        label(page, value, x, top + 14, width, 11)
