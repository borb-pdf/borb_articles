brochure = Document()
for listing in listings:
    layout = property_page(brochure, listing)
    add_details(layout, listing)

PDF.write(brochure, HERE / "output.pdf")
assert brochure.get_number_of_pages() == len(listings)
