report = Document()
page = Page()
report.append_page(page)
green = HexColor("18765D")
orange = HexColor("AD4B33")

rectangle(page, 0, 0, 595, 842, paper)
rectangle(page, 0, 705, 595, 137, navy)
text(page, "DOCUMENT QA    /    REGRESSION CHECK", 42, 792, 511, 11, white, True)
text(page, "Did the documents change?", 42, 743, 511, 30, white, True)
text(page, "Examples generated from a fixed, synthetic test collection", 42, 714, 511, 11, white)

for x, number, label in [
    (42, len(results), "TEST CASES"),
    (217, sum(r["text_ok"] for r in results), "TEXT PASSES"),
    (392, sum(r["visual_ok"] for r in results), "VISUAL PASSES"),
]:
    rectangle(page, x, 591, 161, 91, white)
    text(page, str(number), x + 12, 629, 135, 32, teal, True)
    text(page, label, x + 12, 602, 145, 10, muted, True)

rectangle(page, 42, 439, 511, 136, white)
text(page, "CASE", 54, 550, 170, 10, muted, True)
text(page, "TEXT", 247, 550, 90, 10, muted, True)
text(page, "LOOK", 343, 550, 90, 10, muted, True)
text(page, "PIXELS", 442, 550, 110, 10, muted, True)

for i, result in enumerate(results):
    y = 520 - i * 31
    text(page, result["case"].capitalize(), 54, y, 170, 12, navy, True)
    for x, ok in [(247, result["text_ok"]), (343, result["visual_ok"])]:
        text(page, "PASS" if ok else "FAIL", x, y, 80, 11, green if ok else orange, True)
    text(page, f'{result["pixel_change"]:.2f}%', 442, y, 100, 12, navy)
