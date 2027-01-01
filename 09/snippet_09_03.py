overview = Page(width_in_points=WIDTH, height_in_points=HEIGHT)
document.append_page(overview)
block(overview, 0, 0, WIDTH, 195, INK)
block(overview, 40, 30, 66, 4, BLUE)
label(overview, "SIGNAL", 40, 52, 48, WHITE, True)
label(overview, "The human side of software.", 42, 116, 22, WHITE)
label(overview, "18-19 JUNE 2026  /  FICTIONAL EVENT", 42, 160, 12, WHITE, True)
label(overview, "At a glance", 40, 222, 28, INK, True)
label(overview, "Two days / Six sessions / Three rooms", 40, 262, 12, MUTED)

for index, day in enumerate(days):
    top = 295 + index * 205
    block(overview, 40, top, 515, 32, BLUE)
    label(overview, day, 52, top + 8, 12, WHITE, True)
    for row, session in enumerate(s for s in sessions if s["day"] == day):
        y = top + 38 + row * 47
        block(overview, 40, y, 515, 43, SOFT)
        label(overview, session["time"], 52, y + 13, 14, BLUE, True, 60)
        label(overview, session["title"], 126, y + 7, 13, INK, True, 348)
        label(overview, f'{session["speaker"]}  /  {session["room"]}',
              126, y + 24, 10, MUTED, width=420)

body(overview, "Open the session index on the next page to jump directly to a day's program.",
     40, 726, 515, 50, 12)
footer(overview, 1)
