section_heading(checks, "Checks and observations")
label(checks, "Ledger total", 34, 158, 250, 12, MUTED, True)
label(checks, f"${ledger_total / 100:,.2f}", 34, 181, 250, 25, INK, True)
label(checks, "Bank list total", 310, 158, 250, 12, MUTED, True)
label(checks, f"${bank_total / 100:,.2f}", 310, 181, 250, 25, INK, True)
bank_by_id = {row["purchase_id"]: int(row["amount_cents"]) for row in reconciliation}
for i, purchase in enumerate(purchases):
    top = 244 + i * 56
    matched = int(purchase["amount_cents"]) == bank_by_id[purchase["purchase_id"]]
    box(checks, 34, top, 527, 48, "EAF1F7" if i % 2 == 0 else "F5F6F8")
    label(checks, purchase["purchase_id"], 48, top + 7, 90, 13, INK, True)
    label(checks, purchase["supplier"], 150, top + 7, 210, 13, INK)
    label(checks, f"${int(purchase['amount_cents']) / 100:,.2f}", 380, top + 7, 160, 13)
    label(checks, "Matched amount" if matched else "Investigate amount", 150, top + 27, 375, 10, ACCENT)
paragraph(checks, "The approval note records the sample selection and reviewer. A real review would also check dates, source completeness and company-specific rules.",
          34, 478, 527, 12)

section_heading(register, "Evidence register")
for i, (identifier, filename, description, owner) in enumerate(evidence):
    top = 175 + i * 166
    box(register, 34, top, 527, 151, "F1F4F7")
    label(register, f"{identifier}  |  {description}", 48, top + 13, 499, 15, INK, True)
    label(register, filename, 48, top + 43, 499, 12, INK)
    label(register, f"Owner: {owner}  |  {len(files[filename])} bytes", 48, top + 63, 499, 11, MUTED)
    label(register, "SHA-256 fingerprint", 48, top + 89, 499, 10, ACCENT, True)
    label(register, checksums[filename][:32], 48, top + 107, 499, 10, MUTED)
    label(register, checksums[filename][32:], 48, top + 124, 499, 10, MUTED)
# The two headings add clickable entries to the contents page.
cover.refresh(document)
decorate_cover()
for index, page in enumerate(pages, 1):
    decorate_frame(page, index)
