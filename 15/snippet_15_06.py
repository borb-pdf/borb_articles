proposal = new_page(pack)
branded_header(proposal, "DECISION PAPER", "05")
section_heading(proposal, "Capacity proposal")
text(proposal, "Why now?", 40, 155, 515, 18, INK, True)
text(proposal, "The dispatch team is operating below its monthly volume target. "
     "A second packing station would let two teams prepare orders in parallel.",
     40, 192, 515, 13)
block(proposal, 40, 268, 515, 104, PALE)
text(proposal, "PROPOSED SPENDING LIMIT", 55, 282, 485, 10, ACCENT, True)
text(proposal, f"EUR {requested_budget:,}", 55, 302, 485, 30, INK, True)
text(proposal, "Includes equipment, installation, training and contingency.",
     55, 345, 485, 11)
text(proposal, "Requested decision", 40, 414, 515, 18, INK, True)
text(proposal, "Approve the spending limit in principle, subject to a final "
     "supplier quotation and the usual purchasing review.", 40, 451, 515, 13)
text(proposal, "Supporting cost estimate follows.", 40, 532, 515, 12,
     MUTED, True)

# Read the original supporting paper and add its pages to the pack.
supporting_document = PDF.read(estimate_file)
assert supporting_document is not None
pack.append_document(supporting_document)
last_page = pack.get_page(pack.get_number_of_pages() - 1)
section_heading(last_page, "Appendix: cost estimate")

pack.append_file(estimate_file.name, estimate_file.read_bytes())
pack.append_file(csv_file.name, csv_file.read_bytes())
contents.refresh(pack)
PDF.write(pack, HERE / "output.pdf")
assert pack.get_number_of_pages() == 6
