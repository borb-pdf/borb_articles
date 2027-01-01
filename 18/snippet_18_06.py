with (folder / "findings.csv").open("w", newline="", encoding="utf-8") as handle:
    writer = csv.writer(handle)
    writer.writerow(["filename", "result", "issues"])
    for filename, issues in findings:
        writer.writerow([filename, "review" if issues else "pass", "; ".join(issues)])

report.append_file("findings.csv", (folder / "findings.csv").read_bytes())
PDF.write(what=report, where_to=folder / "output.pdf")

# Three controlled examples each violate a different rule.
assert [len(issues) for _, issues in findings] == [0, 1, 1, 1], findings
print(f"Reviewed {len(findings)} files: {passed} passed.")
