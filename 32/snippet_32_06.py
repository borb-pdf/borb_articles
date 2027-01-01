output = HERE / "output.pdf"
PDF.write(
    what=reviewed,
    where_to=output,
    field_name="DeliveryApproval",
    password=password,
    pkcs12_data=pkcs12_data,
)

signed = PDF.read(output)
assert signed is not None
assert signed.get_number_of_pages() == reviewed.get_number_of_pages()
before = Pipeline([Source(), GetText()]).process(reviewed)
after = Pipeline([Source(), GetText()]).process(signed)
assert before == after, "Text changed during the signed write"

print(f"Saved signed delivery {reference}: {received} units")
