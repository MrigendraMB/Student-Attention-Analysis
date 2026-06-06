import os
import csv
from flask import Blueprint, jsonify, send_file
from flask_jwt_extended import jwt_required
from models import Result, FrameData, Session


results_bp = Blueprint("results", __name__)


# ********************************************************************
# Get all sessions for teacher (protected)
# ********************************************************************
@results_bp.route("/sessions", methods=["GET"])
@jwt_required()
def get_sessions():
    from flask_jwt_extended import get_jwt_identity
    teacher_id = get_jwt_identity()

    sessions = Session.query.filter_by(teacher_id=teacher_id).all()

    return jsonify({
        "sessions": [
            {
                "session_id": s.id,
                "video_name": s.video_name,
                "uploaded_at": s.uploaded_at.strftime("%Y-%m-%d %H:%M:%S"),
                "status": s.status
            }
            for s in sessions
        ]
    }), 200


# ********************************************************************
# Get results for a session (protected)
# ********************************************************************
@results_bp.route("/results/<int:session_id>", methods=["GET"])
@jwt_required()
def get_results(session_id):
    session = Session.query.get(session_id)

    if not session:
        return jsonify({"error": "Session not found"}), 404

    if session.status != "done":
        return jsonify({"error": "Processing not done yet"}), 400

    # Get results from database
    results = Result.query.filter_by(session_id=session_id).all()

    return jsonify({
        "session_id": session_id,
        "results": [
            {
                "student": r.student,
                "attentive_percent": r.attentive_percent,
                "partial_percent": r.partial_percent,
                "inattentive_percent": r.inattentive_percent
            }
            for r in results
        ]
    }), 200


# ********************************************************************
# Download summary CSV (protected)
# ********************************************************************
@results_bp.route("/download/summary/<int:session_id>", methods=["GET"])
@jwt_required()
def download_summary(session_id):
    results = Result.query.filter_by(session_id=session_id).all()

    if not results:
        return jsonify({"error": "No results found"}), 404

    # Generate CSV from database
    csv_path = f"summary_{session_id}.csv"
    with open(csv_path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Student", "Attentive %", "Partial %", "Inattentive %"])
        for r in results:
            writer.writerow([
                r.student,
                r.attentive_percent,
                r.partial_percent,
                r.inattentive_percent
            ])

    return send_file(csv_path, as_attachment=True)


# ********************************************************************
# Download frame data CSV (protected)
# ********************************************************************
@results_bp.route("/download/framedata/<int:session_id>", methods=["GET"])
@jwt_required()
def download_framedata(session_id):
    frames = FrameData.query.filter_by(session_id=session_id).all()

    if not frames:
        return jsonify({"error": "No frame data found"}), 404

    # Generate CSV from database
    csv_path = f"framedata_{session_id}.csv"
    with open(csv_path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Frame", "Student", "Yaw", "Pitch", "Attention"])
        for row in frames:
            writer.writerow([
                row.frame,
                row.student,
                row.yaw,
                row.pitch,
                row.attention
            ])

    return send_file(csv_path, as_attachment=True)


# ********************************************************************
# Get processed video (protected)
# ********************************************************************
@results_bp.route("/video/<int:session_id>", methods=["GET"])
@jwt_required()
def get_video(session_id):
    if not os.path.exists("output.mp4"):
        return jsonify({"error": "Video not ready yet"}), 404

    return send_file("output.mp4", mimetype="video/mp4")


# ********************************************************************
# Get timeline data for graph
# ********************************************************************
@results_bp.route("/timeline/<int:session_id>", methods=["GET"])
@jwt_required()
def get_timeline(session_id):
    session = Session.query.get(session_id)

    if not session:
        return jsonify({"error": "Session not found"}), 404

    if session.status != "done":
        return jsonify({"error": "Processing not done yet"}), 400

    # Get frame data from database
    frames = FrameData.query.filter_by(session_id=session_id).all()

    if not frames:
        return jsonify({"error": "No frame data found"}), 404

    # Format data for timeline graph
    timeline = {}

    for row in frames:
        if row.student not in timeline:
            timeline[row.student] = []

        timeline[row.student].append({
            "frame": row.frame,
            "attention": row.attention,
            "yaw": row.yaw,
            "pitch": row.pitch
        })

    return jsonify({
        "session_id": session_id,
        "timeline": timeline
    }), 200