from flask import Blueprint, flash, redirect, render_template, request, url_for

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
        phone=phone or None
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