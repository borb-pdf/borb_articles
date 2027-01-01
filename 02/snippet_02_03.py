def decorate_cover():
    label(cover, "Supplier payment sample | December 2026", 34, 242, 527, 14, MUTED)
    box(cover, 34, 280, 527, 118, "EAF1F7")
    label(cover, "REVIEW SCOPE", 49, 297, 497, 10, ACCENT, True)
    label(cover, f"{len(purchases)} purchases  /  ${ledger_total / 100:,.2f}", 49, 322, 497, 26, INK, True)
    paragraph(cover, "The demonstration reconciles purchase records against the bank list and preserves the records reviewed.",
              49, 358, 497, 11, MUTED)
    label(cover, "Supporting records", 34, 433, 527, 20, INK, True)
    for i, (identifier, filename, description, owner) in enumerate(evidence):
        top = 471 + i * 34
        box(cover, 34, top, 527, 30, "F1F4F7")
        box(cover, 34, top, 4, 30, ACCENT)
        label(cover, identifier + "  |  " + description, 48, top + 8, 499, 12, INK, True)
    box(cover, 34, 607, 527, 109, INK)
    label(cover, "ALL 3 RECORDS ARE ATTACHED", 50, 628, 495, 12, "F5CA79", True)
    paragraph(cover, "Open the attachments panel in your PDF viewer to save the purchase register, approval note and reconciliation. Their fingerprints are listed in the evidence register.",
              50, 656, 495, 12, "FFFFFF")
