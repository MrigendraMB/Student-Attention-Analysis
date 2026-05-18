import os 
from flask import Flask, request, jsonify, send_file
import csv

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/")
def home():
    return "Backend is running!"

@app.route("/upload", methods=["POST"])
def upload_video():
    if "video" not in request.files:
        return jsonify({"error": "No video file sent"}), 400

    file = request.files["video"]

    if file.filename == "":
        return jsonify({"error": "No file selected"}), 400

    video_path = os.path.join(UPLOAD_FOLDER, "input.mp4")
    file.save(video_path)

    return jsonify({"message": "Video uploaded successfully!"}), 200

@app.route("/status", methods=["GET"])
def get_status():
    return jsonify({"status": processing_status}), 200
