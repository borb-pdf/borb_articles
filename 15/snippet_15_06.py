layout = new_layout(pack)
branded_header(layout, "DECISION PAPER")
section_heading(layout, "Capacity proposal")
layout.append_layout_element(paragraph("Why now?", 18, INK, True))
layout.append_layout_element(paragraph(
    "The dispatch team is operating below its monthly volume target. "
    "A second packing station would let two teams prepare orders in parallel.",
    13,
))
layout.append_layout_element(panel([
    paragraph("PROPOSED SPENDING LIMIT", 10, ACCENT, True),
    paragraph(f"EUR {requested_budget:,}", 30, INK, True),
    paragraph("Includes equipment, installation, training and contingency.", 11),
]))
layout.append_layout_element(paragraph(
    "Requested decision", 18, INK, True, margin_top=26,
))
layout.append_layout_element(paragraph(
    "Approve the spending limit in principle, subject to a final "
    "supplier quotation and the usual purchasing review.", 13,
))
layout.append_layout_element(paragraph(
    "Supporting cost estimate follows.", 12, MUTED, True,
))
footer(layout, "05")

# Read the original supporting paper and add its pages to the pack.
supporting_document = PDF.read(estimate_file)
assert supporting_document is not None
pack.append_document(supporting_document)
last_page = pack.get_page(pack.get_number_of_pages() - 1)
# Use the top margin reserved in the original paper for the new heading.
appendix_heading = SingleColumnLayout(
    last_page, margin_left=40, margin_right=40, margin_top=40, margin_bottom=40,
)
branded_header(appendix_heading, "APPENDIX")
section_heading(appendix_heading, "Appendix: cost estimate")

pack.append_file(estimate_file.name, estimate_file.read_bytes())
pack.append_file(csv_file.name, csv_file.read_bytes())
contents.refresh(pack)
PDF.write(pack, HERE / "output.pdf")
assert pack.get_number_of_pages() == 6
