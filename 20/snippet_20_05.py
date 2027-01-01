# The delivery note demonstrates why text checks alone are not sufficient.
text(page, "Spot the layout regression", 42, 391, 511, 22, navy, True)
text(page, "APPROVED", 42, 361, 246, 10, muted, True)
text(page, "CANDIDATE", 307, 361, 246, 10, orange, True)

before, after = pictures["delivery"]
Image(before, size=(246, 167)).paint((42, 176, 246, 167), page)
Image(after, size=(246, 167)).paint((307, 176, 246, 167), page)

Paragraph(
    "Both delivery notes contain identical words, but the second layout "
    "shifts the recorded-value panel to the right. A separate visual check "
    "captures that change. The certificate also changes a meaningful word.",
    font_color=navy, font_size=12,
).paint((42, 89, 511, 78), page)

text(page, "TEST SCOPE", 42, 53, 511, 10, muted, True)
text(page, "Exact comparisons using one pinned rendering environment.", 42, 29, 511, 10, muted)
