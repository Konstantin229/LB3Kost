from flask import Blueprint, request, jsonify
from .models import register_user, verify_user, change_password

auth_bp = Blueprint("auth", __name__, url_prefix="/auth")

@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.json or {}
    username = data.get("username")
    password = data.get("password")

    if not username or not password:
        return jsonify({"error": "username and password are required"}), 400

    if not register_user(username, password):
        return jsonify({"error": "user already exists"}), 409

    return jsonify({"message": "user registered"}), 201


@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.json or {}
    username = data.get("username")
    password = data.get("password")

    if not username or not password:
        return jsonify({"error": "username and password are required"}), 400

    if not verify_user(username, password):
        return jsonify({"error": "invalid credentials"}), 401

    return jsonify({"message": "login successful"}), 200


@auth_bp.route("/change-password", methods=["POST"])
def change_password_route():
    data = request.json or {}
    username = data.get("username")
    old_password = data.get("old_password")
    new_password = data.get("new_password")

    if not username or not old_password or not new_password:
        return jsonify({"error": "username, old_password and new_password are required"}), 400

    if not change_password(username, old_password, new_password):
        return jsonify({"error": "invalid credentials"}), 401

    return jsonify({"message": "password changed"}), 200
