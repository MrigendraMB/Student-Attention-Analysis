import re
from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token
from werkzeug.security import generate_password_hash, check_password_hash
from sqlalchemy.exc import IntegrityError
from models import db, User

auth_bp = Blueprint("auth", __name__)

# Basic sanity check for email format
EMAIL_REGEX = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
MIN_PASSWORD_LENGTH = 8

# ********************************************************************
# Register a new teacher account
# POST /register
# ********************************************************************
@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.get_json(silent=True)
    if not data:
        return jsonify({"error": "Request body must be valid JSON"}), 400

    username = (data.get("username") or "").strip()
    email = (data.get("email") or "").strip().lower()
    password = data.get("password") or ""

    # # Check all fields are provided
    # if not username or not email or not password:
    #     return jsonify({"error": "Username, email and password are required"}), 400

    # Check each field individually so the user knows exactly what's missing
    if not username:
        return jsonify({"error": "Username is required"}), 400
    if not email:
        return jsonify({"error": "Email is required"}), 400
    if not password:
        return jsonify({"error": "Password is required"}), 400

    # Check email looks valid
    if not EMAIL_REGEX.match(email):
        return jsonify({"error": "Invalid email format"}), 400

    # Check password meets minimum length
    if len(password) < MIN_PASSWORD_LENGTH:
        return jsonify({"error": f"Password must be at least {MIN_PASSWORD_LENGTH} characters"}), 400

    # Check if username already exists
    if User.query.filter_by(username=username).first():
        return jsonify({"error": "Username already exists"}), 400

    # Check if email already exists
    if User.query.filter_by(email=email).first():
        return jsonify({"error": "Email already exists"}), 400

    # Hash the password before saving
    hashed_password = generate_password_hash(password)

    # Create new user
    new_user = User(
        username=username,
        email=email,
        password=hashed_password
    )

    db.session.add(new_user)
    try:
        db.session.commit()
    except IntegrityError:
        # Covers the rare race where two requests pass the checks above at the same time
        db.session.rollback()
        return jsonify({"error": "Username or email already exists"}), 400

    return jsonify({"message": "Account created successfully!"}), 201


# ********************************************************************
# Login (POST /login)
# Returns: access token
# ********************************************************************
@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json(silent=True)
    if not data:
        return jsonify({"error": "Request body must be valid JSON"}), 400
    
    # print("Sending request to Flask...")

    # Check all fields are provided
    # if not data.get("username") or not data.get("password"):
    #     return jsonify({"error": "Username and password are required"}), 400

    # # Find user in database
    # user = User.query.filter_by(username=data["username"]).first()

    username = (data.get("username") or "").strip()
    password = data.get("password") or ""

    # Field-level checks are fine to be specific about — this is just
    # form validation, it doesn't reveal anything about any account
    if not username and not password:
        return jsonify({"error": "Username and password are required"}), 400
    if not username:
        return jsonify({"error": "Username is required"}), 400
    if not password:
        return jsonify({"error": "Password is required"}), 400

    # Find user in database
    user = User.query.filter_by(username=username).first()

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