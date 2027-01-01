# The same loop creates a reference page for every endpoint in the specification.
for number, endpoint in enumerate(endpoints, start=2):
    endpoint_page(endpoint, number)

manual.append_file(specification_file.name, specification_file.read_bytes())
PDF.write(manual, HERE / "output.pdf")
assert manual.get_number_of_pages() == 1 + len(endpoints)
