"""Regenerate the fictional support-note PDFs bundled with article 30."""
from pathlib import Path

from borb.pdf import Document, HexColor, Page, Paragraph, PDF, SingleColumnLayout

folder = Path(__file__).resolve().parent / "support_notes"
folder.mkdir(exist_ok=True)
notes = {
    "account-access.pdf": [("Account access", "Case A-104: A customer cannot sign in. The support team is checking the account email.")],
    "delivery.pdf": [("Delivery update", "Case D-108: A parcel has not arrived. The support team has requested a tracking update.")],
    "orders.pdf": [
        ("Order cancellation", "Case O-112: The customer asked about a refund. The case owner is reviewing the order record."),
        ("Order follow-up", "Case O-115: The customer requested a refund status update. The case owner will reply when more details are available."),
    ],
    "payments.pdf": [
        ("Payment issue", "Case P-117: A card payment failed. The support team is checking the payment reference."),
        ("Payment follow-up", "Case P-119: The customer's REFUND query was assigned to the case owner for a status check."),
    ],
}

for filename, pages in notes.items():
    document = Document()
    for heading, body in pages:
        page = Page()
        document.append_page(page)
        layout = SingleColumnLayout(page, margin_top=48, margin_bottom=48)
        layout.append_layout_element(Paragraph("FIELDNOTE SUPPORT / FICTIONAL NOTES", font_size=10,
                                                font_color=HexColor("18746B")))
        layout.append_layout_element(Paragraph(heading, font="Helvetica-Bold", font_size=24))
        layout.append_layout_element(Paragraph(body, font_size=12))
    PDF.write(what=document, where_to=folder / filename)
