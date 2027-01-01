def extracted_text(path):
    document = PDF.read(path)
    if document is None:
        raise ValueError(f"Cannot open {path}")
    pages = Pipeline([Source(), GetText()]).process(document)
    return [" ".join(value.split()) for value in pages.values()]


def render(path):
    with fitz.open(path) as document:
        if len(document) != 1:
            raise ValueError("This small example expects one page per file.")
        return document[0].get_pixmap(matrix=fitz.Matrix(1, 1), alpha=False)


def compare_pixels(first, second):
    if (first.width, first.height) != (second.width, second.height):
        return 100.0
    before, after = first.samples, second.samples
    changed = sum(
        before[i:i + 3] != after[i:i + 3]
        for i in range(0, len(before), 3)
    )
    return changed / (first.width * first.height) * 100


results = []
pictures = {}
for case in cases:
    reference_path = reference_dir / f"{case.slug}.pdf"
    candidate_path = candidate_dir / f"{case.slug}.pdf"
    reference_text = extracted_text(reference_path)
    candidate_text = extracted_text(candidate_path)
    before, after = render(reference_path), render(candidate_path)
    difference = compare_pixels(before, after)
    results.append({
        "case": case.slug,
        "text_ok": reference_text == candidate_text,
        "pixel_change": difference,
        "visual_ok": difference == 0,
    })
    pictures[case.slug] = (before.tobytes("png"), after.tobytes("png"))

# Ensure our testing example can recognise the deliberately introduced bugs.
assert [(r["text_ok"], r["visual_ok"]) for r in results] == [
    (True, True), (True, False), (False, False)
], results
