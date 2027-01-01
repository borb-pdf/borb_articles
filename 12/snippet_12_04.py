rows = []
for path in sorted(RESPONSES.glob("response-*.pdf")):
    document = PDF.read(path)
    if document is None:
        raise ValueError(f"Cannot read {path.name}")
    # Our own template has a flat list of named fields on its first page.
    fields = {
        str(field["T"]): str(field.get("V", ""))
        for field in document.get_page(0).get("Annots", [])
        if field.get("Subtype") == "Widget" and "T" in field
    }
    row = {
        key: fields[key]
        for key in ["name", "team", "workshop"]
    }
    selected = fields["available"]
    if selected not in ("Yes", "No"):
        raise ValueError(f"Missing availability answer in {path.name}")
    row["available"] = selected == "Yes"
    rows.append(row)

with (OUTPUT / "applications.csv").open("w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["name", "team", "workshop", "available"])
    writer.writeheader()
    writer.writerows(rows)

ready = sum(row["available"] for row in rows)
demand = Counter(row["workshop"] for row in rows if row["available"])
assert rows == samples
