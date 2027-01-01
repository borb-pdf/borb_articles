manual = Document()
overview = Page(width_in_points=W, height_in_points=H)
manual.append_page(overview)
block(overview, 0, 0, W, 136, DARK)
text(overview, "DEVELOPER HANDBOOK", 40, 26, 515, 11, "86D0C2", True)
text(overview, f"{spec['name']} API", 40, 48, 515, 32, WHITE, True)
text(overview, f"Version {spec['version']}  |  Fictional API specification",
     40, 99, 515, 11, "BCD5D5")

text(overview, "Get started", 40, 161, 515, 18, DARK, True)
text(overview, spec["description"], 40, 192, 515, 12)
text(overview, f"Demo base address: {spec['base_url']}", 40, 232, 515, 11,
     TEAL, True)

text(overview, "The shipment workflow", 40, 263, 515, 17, DARK, True)
diagram = Mermaid(spec["workflow"], size=(500, 60))
place(overview, diagram, 47, 300, 500)
text(overview, "Register a shipment, save its ID, then check its progress.",
     40, 367, 515, 11, MUTED)

text(overview, "Endpoints at a glance", 40, 405, 515, 17, DARK, True)
endpoint_rows = [(e["method"], e["path"], e["title"]) for e in endpoints]
bottom = place(overview, table(
    ("Method", "Path", "Purpose"), endpoint_rows, [74, 232, 209]),
    40, 437, 515)

text(overview, "Authentication", 40, bottom + 26, 515, 17, DARK, True)
text(overview, spec["authentication"], 40, bottom + 56, 515, 12)
block(overview, 40, 680, 515, 72, PALE)
text(overview, "This is a documentation example, not a live service.", 54,
     694, 487, 12, TEAL, True)
text(overview, "The next pages show each endpoint with its example request, "
     "response and expected status codes.", 54, 717, 487, 11)
footer(overview, 1)
