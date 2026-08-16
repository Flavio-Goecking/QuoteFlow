from datetime import date, datetime, timezone
from decimal import Decimal

from extensions import db


class Quote(db.Model):
    __tablename__ = "quotes"

    id = db.Column(db.Integer, primary_key=True)

    number = db.Column(
        db.String(30),
        nullable=False,
        unique=True
    )

    client_id = db.Column(
        db.Integer,
        db.ForeignKey("clients.id"),
        nullable=False
    )

    issue_date = db.Column(
        db.Date,
        nullable=False,
        default=date.today
    )

    valid_until = db.Column(db.Date)

    status = db.Column(
        db.String(20),
        nullable=False,
        default="draft"
    )

    notes = db.Column(db.Text)

    created_at = db.Column(
        db.DateTime,
        nullable=False,
        default=lambda: datetime.now(timezone.utc)
    )

    client = db.relationship(
        "Client",
        back_populates="quotes"
    )

    items = db.relationship(
        "QuoteItem",
        back_populates="quote",
        cascade="all, delete-orphan",
        order_by="QuoteItem.id"
    )

    @property
    def total(self):
        return sum(
            (item.subtotal for item in self.items),
            Decimal("0.00")
        )

    def __repr__(self):
        return f"<Quote {self.number}>"