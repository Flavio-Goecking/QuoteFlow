from extensions import db


class Client(db.Model):
    __tablename__ = "clients"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    surname = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(120), nullable=False, unique=True)
    phone = db.Column(db.String(20))
    country_code = db.Column(db.String(2))
    postal_code = db.Column(db.String(20))
    city = db.Column(db.String(120))
    state = db.Column(db.String(120))
    db.PrimaryKeyConstraint("id"),
    db.UniqueConstraint("email")
    
    quotes = db.relationship(
    "Quote",
    back_populates="client",
    cascade="all, delete-orphan"
    )

    def __repr__(self):
        return f"<Client {self.name}>"