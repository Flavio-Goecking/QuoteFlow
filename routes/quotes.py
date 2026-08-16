from datetime import date, timedelta
from decimal import Decimal, InvalidOperation
from uuid import uuid4

from flask import (
    Blueprint,
    flash,
    redirect,
    render_template,
    request,
    url_for
)

from extensions import db
from models import Client, Quote, QuoteItem


quotes_bp = Blueprint(
    "quotes",
    __name__
)


@quotes_bp.route("/clients/<int:client_id>/quotes/")
def list_quotes(client_id):
    client = db.get_or_404(Client, client_id)

    quotes = (
        Quote.query
        .filter_by(client_id=client_id)
        .order_by(Quote.created_at.desc())
        .all()
    )

    return render_template(
        "quotes/list.html",
        client=client,
        quotes=quotes
    )


@quotes_bp.route("/clients/<int:client_id>/quotes/new")
def new_quote(client_id):
    client = db.get_or_404(Client, client_id)

    return render_template(
        "quotes/form.html",
        client=client,
        issue_date=date.today().isoformat(),
        valid_until=(
            date.today() + timedelta(days=15)
        ).isoformat()
    )


@quotes_bp.route(
    "/clients/<int:client_id>/quotes/",
    methods=["POST"]
)
def create_quote(client_id):
    client = db.get_or_404(Client, client_id)

    issue_date_value = request.form.get(
        "issue_date",
        ""
    ).strip()

    valid_until_value = request.form.get(
        "valid_until",
        ""
    ).strip()

    notes = request.form.get("notes", "").strip()

    descriptions = request.form.getlist("description")
    quantities = request.form.getlist("quantity")
    unit_prices = request.form.getlist("unit_price")

    try:
        issue_date = date.fromisoformat(issue_date_value)

        valid_until = (
            date.fromisoformat(valid_until_value)
            if valid_until_value
            else None
        )
    except ValueError:
        flash("Invalid quote date.", "error")

        return redirect(url_for(
            "quotes.new_quote",
            client_id=client_id
        ))

    if valid_until and valid_until < issue_date:
        flash(
            "The expiration date cannot be before the issue date.",
            "error"
        )

        return redirect(url_for(
            "quotes.new_quote",
            client_id=client_id
        ))

    items = []

    for description, quantity, unit_price in zip(
        descriptions,
        quantities,
        unit_prices
    ):
        description = description.strip()
        quantity = quantity.strip().replace(",", ".")
        unit_price = unit_price.strip().replace(",", ".")

        if not description and not quantity and not unit_price:
            continue

        if not description or not quantity or not unit_price:
            flash(
                "Complete all fields for each quote item.",
                "error"
            )

            return redirect(url_for(
                "quotes.new_quote",
                client_id=client_id
            ))

        try:
            quantity_decimal = Decimal(quantity)
            unit_price_decimal = Decimal(unit_price)
        except InvalidOperation:
            flash(
                "Quantity and unit price must be valid numbers.",
                "error"
            )

            return redirect(url_for(
                "quotes.new_quote",
                client_id=client_id
            ))

        if quantity_decimal <= 0:
            flash(
                "Item quantity must be greater than zero.",
                "error"
            )

            return redirect(url_for(
                "quotes.new_quote",
                client_id=client_id
            ))

        if unit_price_decimal < 0:
            flash(
                "Unit price cannot be negative.",
                "error"
            )

            return redirect(url_for(
                "quotes.new_quote",
                client_id=client_id
            ))

        item = QuoteItem(
            description=description,
            quantity=quantity_decimal,
            unit_price=unit_price_decimal
        )

        items.append(item)

    if not items:
        flash(
            "Add at least one item to the quote.",
            "error"
        )

        return redirect(url_for(
            "quotes.new_quote",
            client_id=client_id
        ))

    quote = Quote(
        number=(
            f"Q-{date.today().year}-"
            f"{uuid4().hex[:6].upper()}"
        ),
        client=client,
        issue_date=issue_date,
        valid_until=valid_until,
        status="draft",
        notes=notes or None,
        items=items
    )

    try:
        db.session.add(quote)
        db.session.commit()
    except Exception:
        db.session.rollback()

        flash(
            "The quote could not be created.",
            "error"
        )

        return redirect(url_for(
            "quotes.new_quote",
            client_id=client_id
        ))

    flash(
        "Quote created successfully.",
        "success"
    )

    return redirect(url_for(
        "quotes.list_quotes",
        client_id=client_id
    ))