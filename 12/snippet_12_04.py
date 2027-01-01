rows = []
for path in sorted(RESPONSES.glob("response-*.pdf")):
    fields = PdfReader(path).get_fields()
    assert fields is not None
    row = {
        key: str(fields[key].value)
        for key in ["name", "team", "workshop"]
    }
    selected = str(fields["available"].value)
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
