from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

# Initialize SQLAlchemy
# This will be connected to Flask 
db = SQLAlchemy()

# ********************************************************************
# Table 1 — Users (auth data)
# Stores teacher login information
# ********************************************************************
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)  # hashed password
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

# ********************************************************************
# Table 2 — Sessions (each video upload)
# Every time teacher uploads a video and a new session is created
# ********************************************************************
class Session(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    teacher_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    video_name = db.Column(db.String(200), nullable=False)
    uploaded_at = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.String(20), default="processing")  # processing / done

# ********************************************************************
# Table 3 — Results (summary per session)
# One row per student per session
# ********************************************************************
class Result(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    session_id = db.Column(db.Integer, db.ForeignKey("session.id"), nullable=False)
    student = db.Column(db.String(50), nullable=False)
    attentive_percent = db.Column(db.Float, default=0.0)
    partial_percent = db.Column(db.Float, default=0.0)
    inattentive_percent = db.Column(db.Float, default=0.0)

# ********************************************************************
# Table 4 — FrameData (per frame data)
# Every processed frame saved here
# ********************************************************************
class FrameData(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    session_id = db.Column(db.Integer, db.ForeignKey("session.id"), nullable=False)
    frame = db.Column(db.Integer, nullable=False)
    student = db.Column(db.String(50), nullable=False)
    yaw = db.Column(db.Float, nullable=False)
    pitch = db.Column(db.Float, nullable=False)
    attention = db.Column(db.String(20), nullable=False)