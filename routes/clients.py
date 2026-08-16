from flask import Blueprint, flash, jsonify, redirect, render_template, request, url_for

from services.postal_code import (
    PostalCodeNotFound,
    PostalCodeServiceUnavailable,
    find_location
)
from extensions import db
from models import Client


clients_bp = Blueprint(
    "clients",
    __name__,
    url_prefix="/clients"
)


@clients_bp.route("/")
def list_clients():
    clients = Client.query.order_by(Client.name).all()
    return render_template("clients/list.html", clients=clients)


@clients_bp.route("/new")
def new_client():
    return render_template("clients/form.html")


@clients_bp.route("/", methods=["POST"])
def create_client():
    name = request.form.get("name", "").strip()
    surname = request.form.get("surname", "").strip()
    email = request.form.get("email", "").strip().lower()
    phone = request.form.get("phone", "").strip()
    country_code = request.form.get("country_code", "").strip().upper()
    postal_code = request.form.get("postal_code", "").strip()
    city = request.form.get("city", "").strip()
    state = request.form.get("state", "").strip()

    if not name or not email:
        flash("Name and email are required.", "error")
        return render_template(
            "clients/form.html",
            name=name,
            surname=surname,
            email=email,
            phone=phone
        ), 400

    existing_client = Client.query.filter_by(email=email).first()

    if existing_client:
        flash("A client with this email already exists.", "error")
        return render_template(
            "clients/form.html",
            name=name,
            surname=surname,
            email=email,
            phone=phone
        ), 409

    client = Client(
        name=name,
        surname=surname,
        email=email,
        phone=phone or None,
        country_code=country_code or None,
        postal_code=postal_code or None,
        city=city or None,
        state=state or None
    )

    db.session.add(client)
    db.session.commit()

    flash("Client created successfully.", "success")
    return redirect(url_for("clients.list_clients"))

@clients_bp.route("/<int:client_id>/delete", methods=["POST"])
def delete_client(client_id):
    client = db.get_or_404(Client, client_id)

    db.session.delete(client)
    db.session.commit()

    flash("Client deleted successfully.", "success")
    return redirect(url_for("clients.list_clients"))

@clients_bp.route("/<int:client_id>/update", methods=["POST"])
def update_client(client_id):
    client = db.get_or_404(Client, client_id)

    name = request.form.get("name", "").strip()
    surname = request.form.get("surname", "").strip()
    email = request.form.get("email", "").strip().lower()
    phone = request.form.get("phone", "").strip()

    if not name or not email:
        flash("Name and email are required.", "error")
        return render_template(
            "clients/form.html",
            name=name,
            surname=surname,
            email=email,
            phone=phone
        ), 400

    existing_client = Client.query.filter_by(email=email).first()

    if existing_client and existing_client.id != client.id:
        flash("A client with this email already exists.", "error")
        return render_template(
            "clients/form.html",
            name=name,
            surname=surname,
            email=email,
            phone=phone
        ), 409

    client.name = name
    client.surname = surname
    client.email = email
    client.phone = phone or None

    db.session.commit()

    flash("Client updated successfully.", "success")
    return redirect(url_for("clients.list_clients"))

@clients_bp.route("/location")
def get_location():
    country_code = request.args.get("country", "").strip()
    postal_code = request.args.get("postal_code", "").strip()

    if len(country_code) != 2:
        return jsonify({
            "error": "Country code must contain two characters."
        }), 400

    if not postal_code:
        return jsonify({
            "error": "Postal code is required."
        }), 400

    try:
        location = find_location(country_code, postal_code)
        return jsonify(location)

    except PostalCodeNotFound:
        return jsonify({
            "error": "Postal code not found."
        }), 404

    except PostalCodeServiceUnavailable:
        return jsonify({
            "error": "Location service is temporarily unavailable."
        }), 503