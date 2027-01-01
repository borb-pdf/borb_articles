# Let a curator retrieve the original artwork as well as interact with it.
document.append_file(model.name, model.read_bytes())
PDF.write(what=document, where_to=output)

# Check that we can open the finished one-page document and recover the model.
saved = PDF.read(output)
assert saved is not None
assert saved.get_number_of_pages() == 1
assert saved.get_files()[model.name] == model.read_bytes()
print(f"Created {output.name} and verified the downloadable model.")
