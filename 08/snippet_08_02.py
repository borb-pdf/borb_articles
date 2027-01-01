rect(cover, 0, 0, WIDTH, 290, INK)
text(cover, "N O R T H L I N E    S T U D I O", 40, 36, 515, 14, "B6E5DD", True)
text(cover, "Welcome to", 40, 93, 515, 43, WHITE, True)
text(cover, "your first week.", 40, 149, 515, 43, WHITE, True)
paragraph(cover, "A simple plan for finding your feet, getting access and meeting the people who will help you succeed.",
          40, 218, 490, 60, 13, WHITE)
text(cover, "YOUR FIRST-WEEK ROADMAP", 40, 318, 515, 11, TEAL, True)
for i, (number, title, detail) in enumerate([
    ("01", "Get settled", "Meet your buddy, check your schedule and get your equipment."),
    ("02", "Get connected", "Request the accounts you need and confirm the security steps."),
    ("03", "Make a first contribution", "Choose a small task with your buddy and review what you learned."),
]):
    y = 354 + 115 * i
    rect(cover, 40, y, 515, 100, LIGHT)
    text(cover, number, 55, y + 14, 80, 33, TEAL, True)
    text(cover, title, 124, y + 16, 410, 18, INK, True)
    paragraph(cover, detail, 124, y + 47, 410, 46, 11)

text(cover, "How to use this handbook", 40, 709, 515, 18, INK, True)
paragraph(cover, "Use the contents on page 2 to jump to a chapter. Fill in the check-in on the last page and save a personal copy.",
          40, 740, 515, 43, 11)
footer(cover, 1)
