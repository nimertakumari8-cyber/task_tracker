from flask import Blueprint, request, jsonify
from models import User
from extensions import db, bcrypt
from flask_login import login_user, logout_user

auth_bp = Blueprint("auth", __name__)

# REGISTER
@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.get_json()

    if not data:
        return jsonify({"error": "No input data"}), 400

    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return jsonify({"error": "Missing email or password"}), 400

    hashed_password = bcrypt.generate_password_hash(password).decode("utf-8")

    user = User(email=email, password=hashed_password)

    db.session.add(user)
    db.session.commit()

    return jsonify({"message": "User created"}), 201


# LOGIN
@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json()

    if not data:
        return jsonify({"error": "Invalid request"}), 400

    user = User.query.filter_by(email=data.get("email")).first()

    if user and bcrypt.check_password_hash(user.password, data.get("password")):
        return jsonify({
            "message": "Login successful",
            "user_id": user.id
        })

    return jsonify({"error": "Invalid credentials"}), 401


# LOGOUT
@auth_bp.route("/logout")
def logout():
    logout_user()
    return jsonify({"message": "Logged out"})