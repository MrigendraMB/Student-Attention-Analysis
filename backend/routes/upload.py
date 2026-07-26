import os
import threading
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import db, Session, Result, FrameData
from processing.video import process_video
from flask import current_app

upload_bp = Blueprint("upload", __name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# ********************************************************************
# Allowed file types for upload
# Only .mp4 files should be accepted
# ********************************************************************
ALLOWED_EXTENSIONS = {"mp4"}

def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


# ********************************************************************
# Validate actual file content (not just the extension)
# MP4 files store format info in an 'ftyp' box near the start of the
# file, this catches renamed/spoofed files like evil.docx -> evil.mp4
# ********************************************************************
def is_valid_mp4(filepath):
    try:
        with open(filepath, "rb") as f:
            header = f.read(12)
        return len(header) >= 8 and header[4:8] == b"ftyp"
    except Exception:
        return False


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
 

    teacher_id = get_jwt_identity()

    if "video" not in request.files:
        return jsonify({"error": "No video file sent"}), 400

    file = request.files["video"]

    if file.filename == "":
        return jsonify({"error": "No file selected"}), 400

    # Reject anything that isn't a .mp4 by extension
    if not allowed_file(file.filename):
        return jsonify({"error": "Only .mp4 files are allowed"}), 400

    # Save video file
    video_path = os.path.join(UPLOAD_FOLDER, "input.mp4")
    file.save(video_path)

    # Reject files that pass the extension check but aren't actually MP4 content
    if not is_valid_mp4(video_path):
        os.remove(video_path)
        return jsonify({"error": "Uploaded file is not a valid MP4 video"}), 400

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