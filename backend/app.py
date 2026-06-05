import os
from flask import Flask
from flask_jwt_extended import JWTManager
from backend.models import db
from backend.routes.auth import auth_bp
from backend.routes.upload import upload_bp
from backend.routes.results import results_bp

# ********************************************************************
# Initialize Flask app
# ********************************************************************
app = Flask(__name__)

# **********************************************
# Configuration SQLite database file
# **********************************************
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///attention.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# Secret key for JWT tokens
app.config["JWT_SECRET_KEY"] = "sahel-capstone-2025-secret"

# ***********************
# Initialize extensions
# ***********************
db.init_app(app)
jwt = JWTManager(app)

# ***********************
# Register blueprints
# ***********************
app.register_blueprint(auth_bp)
app.register_blueprint(upload_bp)
app.register_blueprint(results_bp)

# -------------------------------
# Create all database tables
# -------------------------------
with app.app_context():
    db.create_all()
    print("Database tables created!")

# ***********************
# Home route
# ***********************
@app.route("/")
def home():
    return "Backend is running!"


if __name__ == "__main__":
    app.run(debug=True)