from flask import Blueprint, render_template, request, redirect, url_for, jsonify
from .models import db, UserSession
from .unifi_client import authorize_guest

routes = Blueprint("routes", __name__)

@routes.route("/")
def login_page():
    return render_template("login.html")

@routes.route("/authenticate", methods=["POST"])
def authenticate():
    mac = request.form.get('mac')  # Retrieve 'mac' from the hidden field in the form
    email = request.form.get('email')  # Retrieve email from the form

    # Log the received mac and email for debugging
    print(f"Received mac: {mac}, email: {email}")

    if not mac or not email:
        return jsonify({'error': 'MAC and email are required'}), 400

    # Save user in DB
    user = UserSession(email=email, mac=mac)
    db.session.add(user)
    db.session.commit()

    # Authorize via UniFi
    success = authorize_guest(mac)
    if not success:
        return jsonify({'error': 'Error authorizing guest'}), 500

    return redirect(url_for("routes.success_page"))

@routes.route("/success")
def success_page():
    return render_template("success.html")

@routes.route("/admin")
def admin():
    users = UserSession.query.all()
    return render_template("admin.html", users=users)
