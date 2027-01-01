brochure = Document()
for listing in listings:
    page = property_page(listing)
    brochure.append_page(page)
    add_details(page, listing)

PDF.write(brochure, HERE / "output.pdf")
assert brochure.get_number_of_pages() == len(listings)
