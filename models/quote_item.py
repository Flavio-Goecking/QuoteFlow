from decimal import Decimal

from extensions import db


class QuoteItem(db.Model):
    __tablename__ = "quote_items"

    id = db.Column(db.Integer, primary_key=True)

    quote_id = db.Column(
        db.Integer,
        db.ForeignKey("quotes.id"),
        nullable=False
    )

    description = db.Column(
        db.String(255),
        nullable=False
    )

    quantity = db.Column(
        db.Numeric(10, 2),
        nullable=False,
        default=1
    )

    unit_price = db.Column(
        db.Numeric(12, 2),
        nullable=False
    )

    quote = db.relationship(
        "Quote",
        back_populates="items"
    )

    @property
    def subtotal(self):
        quantity = self.quantity or Decimal("0.00")
        unit_price = self.unit_price or Decimal("0.00")

        return quantity * unit_price

    def __repr__(self):
        return f"<QuoteItem {self.description}>"