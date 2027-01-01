def timed_report(destination, reuse):
    # Give each timed run the same starting conditions.
    gc.collect()
    start = perf_counter()
    generate_report(destination, reuse)
    return perf_counter() - start


def compare_pages(first, second):
    with fitz.open(first) as a, fitz.open(second) as b:
        if a.page_count != b.page_count:
            return False
        for page_a, page_b in zip(a, b):
            image_a = page_a.get_pixmap(dpi=144, alpha=False)
            image_b = page_b.get_pixmap(dpi=144, alpha=False)
            if (image_a.width, image_a.height, image_a.samples) != (image_b.width, image_b.height, image_b.samples):
                return False
            if page_a.get_text() != page_b.get_text():
                return False
    return True


baseline = []
optimized = []
with TemporaryDirectory() as temp:
    a = Path(temp) / "baseline.pdf"
    b = Path(temp) / "reused.pdf"
    # Warm up both paths with a short report before measuring.
    generate_report(a, False, rows[:ROWS_PER_PAGE])
    generate_report(b, True, rows[:ROWS_PER_PAGE])
    # Alternate which version goes first to reduce order effects.
    for pair in range(3):
        if pair % 2 == 0:
            baseline.append(timed_report(a, False))
            optimized.append(timed_report(b, True))
        else:
            optimized.append(timed_report(b, True))
            baseline.append(timed_report(a, False))
        if not compare_pages(a, b):
            raise AssertionError("A page's rendered appearance or text changed.")
    (HERE / "sample_report.pdf").write_bytes(b.read_bytes())

before, after = median(baseline), median(optimized)
change = (before - after) / before * 100
measurement = {"pages": PAGES, "rows": len(rows), "baseline_seconds": baseline,
               "reuse_seconds": optimized, "baseline_median": before, "reuse_median": after,
               "reduction_percent": change, "identical_render_and_text": True}
(HERE / "benchmark.json").write_text(json.dumps(measurement, indent=2), encoding="utf-8")
print(json.dumps(measurement, indent=2))
