agenda_page = new_page(pack)
branded_header(agenda_page, "MEETING AGENDA", "03")
section_heading(agenda_page, "Meeting agenda")
show_rows(
    agenda_page, ("Time", "Topic", "Owner", "Duration"),
    agenda,
    (50, 116, 365, 470), (60, 240, 95, 78), 160,
)
text(agenda_page, "Open action register", 40, 365, 515, 18, INK, True)
for i, (action, owner, due) in enumerate([
    ("Confirm inventory count", "Operations", "19 Feb"),
    ("Prepare training schedule", "People team", "26 Feb"),
]):
    y = 407 + i * 70
    block(agenda_page, 40, y, 515, 56, PALE)
    text(agenda_page, action, 54, y + 9, 487, 14, INK, True)
    text(agenda_page, f"Owner: {owner}  |  Due: {due}", 54, y + 32, 487, 11, MUTED)

performance = new_page(pack)
branded_header(performance, "PERFORMANCE SUMMARY", "04")
section_heading(performance, "Operating performance")
for i, (label, actual, target, unit) in enumerate(measures):
    y = 155 + i * 136
    block(performance, 40, y, 515, 115, "F0F3F4")
    text(performance, label, 54, y + 12, 487, 14, INK, True)
    text(performance, f"{actual} {unit}", 54, y + 37, 220, 24, INK, True)
    text(performance, f"Target: {target} {unit}", 54, y + 83, 220, 11, MUTED)
    track_width = 184
    block(performance, 348, y + 48, track_width, 13, "DFE5E7")
    proportion = min(actual / target, 1.0)
    status_color = "36786E" if actual >= target else ACCENT
    block(performance, 348, y + 48,
          max(1, round(track_width * proportion)), 13, status_color)
    text(performance, "Target met" if actual >= target else "Below target",
         348, y + 69, 184, 10, status_color, True)
text(performance, "The raw numbers are attached as performance.csv, so they can be checked.",
     40, 620, 515, 11, MUTED)
