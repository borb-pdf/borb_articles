chapter(access, "Get connected", "A simple route from a request to usable access", 4)
paragraph(access, "Start with your buddy. Request only the accounts needed for your role. Confirm that your access works before beginning a task.",
          40, 142, 515, 67, 13)

diagram = """flowchart TD
    A[Agree tools and request access] --> B{Approved?}
    B -->|Yes| C[Activate and verify]
    B -->|No| D[Ask buddy]
    D --> A
"""
rect(access, 40, 215, 515, 330, LIGHT)
Mermaid(diagram, size=(235, 300)).paint(box(230, 180, 235, 300), access)

for i, (title, detail) in enumerate([
    ("Request", "Ask your buddy which tools your role actually needs."),
    ("Activate", "Use the invitation from the approved account owner."),
    ("Verify", "Check that you can open the shared project and report any issue."),
]):
    y = 564 + i * 66
    text(access, title, 40, y, 110, 13, TEAL, True)
    paragraph(access, detail, 155, y, 400, 52, 11)
