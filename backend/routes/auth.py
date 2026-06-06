from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token
from werkzeug.security import generate_password_hash, check_password_hash
from models import db, User

auth_bp = Blueprint("auth", __name__)

# ********************************************************************
# Register a new teacher account
# POST /register
# ********************************************************************
@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.get_json()

    # Check all fields are provided
    if not data.get("username") or not data.get("email") or not data.get("password"):
        return jsonify({"error": "Username, email and password are required"}), 400

    # Check if username already exists
    if User.query.filter_by(username=data["username"]).first():
        return jsonify({"error": "Username already exists"}), 400

    # Check if email already exists
    if User.query.filter_by(email=data["email"]).first():
        return jsonify({"error": "Email already exists"}), 400

    # Hash the password before saving
    hashed_password = generate_password_hash(data["password"])

    # Create new user
    new_user = User(
        username=data["username"],
        email=data["email"],
        password=hashed_password
    )

    db.session.add(new_user)
    db.session.commit()

    return jsonify({"message": "Account created successfully!"}), 201


# ********************************************************************
# Login (POST /login)
# Returns: access token
# ********************************************************************
@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json()

    # Check all fields are provided
    if not data.get("username") or not data.get("password"):
        return jsonify({"error": "Username and password are required"}), 400

    # Find user in database
    user = User.query.filter_by(username=data["username"]).first()

    # Check if user exists and password is correct
    if not user or not check_password_hash(user.password, data["password"]):
        return jsonify({"error": "Invalid username or password"}), 401

    # Create access token
    access_token = create_access_token(identity=str(user.id))

    return jsonify({
        "message": "Login successful!",
        "access_token": access_token,
        "username": user.username,
        "email": user.email
    }), 200