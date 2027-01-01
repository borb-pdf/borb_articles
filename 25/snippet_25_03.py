def timed_report(destination, reuse):
    # Give each timed run the same starting conditions.
    gc.collect()
    start = perf_counter()
    generate_report(destination, reuse)
    return perf_counter() - start


def rendered_pages(path, directory):
    subprocess.run([
        "gs", "-dSAFER", "-dBATCH", "-dNOPAUSE", "-dQUIET",
        "-sDEVICE=png16m", "-r144",
        "-dTextAlphaBits=4", "-dGraphicsAlphaBits=4",
        f"-sOutputFile={directory / 'page-%04d.png'}", str(path.resolve()),
    ], check=True)
    return sorted(directory.glob("page-*.png"))


def compare_pages(first, second):
    a, b = PDF.read(first), PDF.read(second)
    if a is None or b is None or a.get_number_of_pages() != b.get_number_of_pages():
        return False
    if Pipeline([Source(), GetText()]).process(a) != Pipeline([Source(), GetText()]).process(b):
        return False
    with TemporaryDirectory() as temp:
        left, right = Path(temp) / "left", Path(temp) / "right"
        left.mkdir()
        right.mkdir()
        pictures_a = rendered_pages(first, left)
        pictures_b = rendered_pages(second, right)
        if len(pictures_a) != len(pictures_b) or len(pictures_a) != a.get_number_of_pages():
            return False
        for path_a, path_b in zip(pictures_a, pictures_b):
            with PILImage.open(path_a) as image_a, PILImage.open(path_b) as image_b:
                if image_a.size != image_b.size:
                    return False
                if ImageChops.difference(image_a, image_b).getbbox() is not None:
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
