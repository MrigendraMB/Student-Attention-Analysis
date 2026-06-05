import os
import threading
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from backend.models import db, Session, Result, FrameData
from backend.processing.video import process_video


upload_bp = Blueprint("upload", __name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# ********************************************************************
# Background processing function
# Runs process_video and saves results to database
# ********************************************************************
def run_processing(app, video_path, session_id):
    with app.app_context():
        try:
            # Run video processing
            results = process_video(
                video_path=video_path,
                output_path="output.mp4"
            )

            # Save frame data to database
            for row in results["frame_data"]:
                frame_entry = FrameData(
                    session_id=session_id,
                    frame=row["frame"],
                    student=row["student"],
                    yaw=row["yaw"],
                    pitch=row["pitch"],
                    attention=row["attention"]
                )
                db.session.add(frame_entry)

            # Save summary results to database
            for student, data in results["summary"].items():
                total = data["Total"]
                if total == 0:
                    continue
                result_entry = Result(
                    session_id=session_id,
                    student=f"Student {student}",
                    attentive_percent=round((data["Attentive"] / total) * 100, 2),
                    partial_percent=round((data["Partial"] / total) * 100, 2),
                    inattentive_percent=round((data["Inattentive"] / total) * 100, 2)
                )
                db.session.add(result_entry)

            # Convert video to H264
            os.system("ffmpeg -i output.mp4 -vcodec libx264 output_fixed.mp4 -y && mv output_fixed.mp4 output.mp4")

            # Update session status to done
            session = Session.query.get(session_id)
            session.status = "done"
            db.session.commit()

        except Exception as e:
            print(f"Processing error: {e}")
            session = Session.query.get(session_id)
            session.status = "error"
            db.session.commit()


# ********************************************************************
# Upload video (protected)
# Requires: Bearer token in header
# ********************************************************************
@upload_bp.route("/upload", methods=["POST"])
@jwt_required()
def upload_video():
    from flask import current_app

    teacher_id = get_jwt_identity()

    if "video" not in request.files:
        return jsonify({"error": "No video file sent"}), 400

    file = request.files["video"]

    if file.filename == "":
        return jsonify({"error": "No file selected"}), 400

    # Save video file
    video_path = os.path.join(UPLOAD_FOLDER, "input.mp4")
    file.save(video_path)

    # Create a new session in database
    new_session = Session(
        teacher_id=teacher_id,
        video_name=file.filename,
        status="processing"
    )
    db.session.add(new_session)
    db.session.commit()

    # Start processing in background thread
    thread = threading.Thread(
        target=run_processing,
        args=(current_app._get_current_object(), video_path, new_session.id)
    )
    thread.start()

    return jsonify({
        "message": "Video uploaded! Processing started.",
        "session_id": new_session.id
    }), 200


# ********************************************************************
# Check processing status (protected)
# ********************************************************************
@upload_bp.route("/status/<int:session_id>", methods=["GET"])
@jwt_required()
def get_status(session_id):
    session = Session.query.get(session_id)

    if not session:
        return jsonify({"error": "Session not found"}), 404

    return jsonify({"status": session.status}), 200