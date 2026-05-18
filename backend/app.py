import os 
from flask import Flask, request, jsonify, send_file
from main import process_video
import csv
import threading


app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

processing_status = "idle"  # idle, processing, done

def run_processing(video_path):
    global processing_status

    processing_status = "processing"
    process_video(
        video_path=video_path,
        output_path="output.mp4",
        csv_path="frame_data.csv",
        summary_path="summary_report.csv"
    )
    processing_status = "done"


@app.route("/")
def home():
    return "Backend is running!"

@app.route("/upload", methods=["POST"])
def upload_video():
    global processing_status

    if "video" not in request.files:
        return jsonify({"error": "No video file sent"}), 400

    file = request.files["video"]

    if file.filename == "":
        return jsonify({"error": "No file selected"}), 400

    video_path = os.path.join(UPLOAD_FOLDER, "input.mp4")
    file.save(video_path)

    processing_status = "idle"
    thread = threading.Thread(target=run_processing, args=(video_path,))
    thread.start()

    return jsonify({"message": "Video uploaded successfully!"}), 200

@app.route("/status", methods=["GET"])
def get_status():
    return jsonify({"status": processing_status}), 200

@app.route("/results", methods=["GET"])
def get_results():
    results_path = "summary_report.csv"

    if not os.path.exists(results_path):
        return jsonify({"error": "Results not ready yet"}), 404

    results = []
    with open(results_path, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            results.append(row)

    return jsonify({"results": results}), 200

@app.route("/video", methods=["GET"])
def get_video():
    video_path = "fixed_output.mp4"

    if not os.path.exists(video_path):
        return jsonify({"error": "Video not ready yet"}), 404

    return send_file(video_path, mimetype="video/mp4")

if __name__ == "__main__":
    app.run(debug=True)