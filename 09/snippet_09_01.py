from pathlib import Path

from borb.pdf import (
    ChunkWithURL, Document, Heading, HexColor, Page, Paragraph,
    PDF, FixedColumnWidthTable, SingleColumnLayout, Table, TableOfContents,
    Standard14Fonts,
)

OUTPUT = Path(__file__).resolve().parent
sessions = [
    dict(day="THU / 18 JUNE", time="09:00", title="The art of building simply",
         speaker="Alex Rivera", room="Main hall", track="Keynote",
         details="A practical look at removing complexity before adding new features."),
    dict(day="THU / 18 JUNE", time="10:30", title="A calmer deployment pipeline",
         speaker="Sam Chen", room="Studio A", track="Engineering",
         details="Build a release process that is easy to understand and repeat."),
    dict(day="THU / 18 JUNE", time="13:30", title="Make your data tell a story",
         speaker="Taylor Brooks", room="Studio B", track="Data",
         details="Choose useful charts and turn messy observations into clear decisions."),
    dict(day="FRI / 19 JUNE", time="09:00", title="Designing for real teams",
         speaker="Morgan Lee", room="Main hall", track="Keynote",
         details="Make common tasks easier by learning how people actually work."),
    dict(day="FRI / 19 JUNE", time="11:00", title="Tests that earn their keep",
         speaker="Casey Patel", room="Studio A", track="Engineering",
         details="Start with the problems your users notice and keep tests meaningful."),
    dict(day="FRI / 19 JUNE", time="14:00", title="From prototype to production",
         speaker="Jordan Ellis", room="Studio B", track="Data",
         details="Turn a promising prototype into a small, reliable everyday service."),
]
days = list(dict.fromkeys(session["day"] for session in sessions))
