# Keep an unsigned copy, as if it had been sent to the person approving it.
unsigned_file = HERE / "unsigned.pdf"
assert document.get_number_of_pages() == 1
PDF.write(what=document, where_to=unsigned_file)

reviewed = PDF.read(unsigned_file)
if reviewed is None:
    raise ValueError("Could not read the delivery document.")

# For this workflow, sign only after every quantity has been checked.
if not complete:
    raise ValueError("Resolve the quantity discrepancy before signing.")
