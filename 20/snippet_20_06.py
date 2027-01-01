csv_path = folder / "test-results.csv"
with csv_path.open("w", newline="", encoding="utf-8") as handle:
    writer = csv.DictWriter(handle, fieldnames=list(results[0]))
    writer.writeheader()
    writer.writerows(results)

report.append_file(csv_path.name, csv_path.read_bytes())
PDF.write(what=report, where_to=folder / "output.pdf")
print("Detected the intended text and layout regressions.")
print(f"Results saved in {csv_path.name} and output.pdf")
