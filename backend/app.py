import os
from datetime import timedelta
from flask import Flask
from flask_jwt_extended import JWTManager
from models import db
from routes.auth import auth_bp
from routes.upload import upload_bp
from routes.results import results_bp
from visualization import visualization_bp
from summarize import summarize_bp


app = Flask(__name__)


app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///attention.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# Secret key for JWT tokens
app.config["JWT_SECRET_KEY"] = "sahel-capstone-2025-secret"
app.config["JWT_ACCESS_TOKEN_EXPIRES"] = timedelta(days=7)



db.init_app(app)
jwt = JWTManager(app)


app.register_blueprint(auth_bp)
app.register_blueprint(upload_bp)
app.register_blueprint(results_bp)
app.register_blueprint(visualization_bp)
app.register_blueprint(summarize_bp)


with app.app_context():
    db.create_all()
    print("Database tables created!")


@app.route("/")
def home():
    return "Backend is running!"


if __name__ == "__main__":
    app.run(debug=True)
