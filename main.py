import cv2
import mediapipe as mp
import numpy as np
import csv
import os

# -------------------------------
# Initialize MediaPipe
# -------------------------------
mp_face_mesh = mp.solutions.face_mesh
mp_drawing = mp.solutions.drawing_utils
mp_drawing_styles = mp.solutions.drawing_styles

# -------------------------------
# Classify attention based on
# yaw (left/right) and pitch (up/down)
# -------------------------------
def classify_attention(yaw, pitch):
    yaw_abs = abs(yaw)
    pitch_abs = abs(pitch)

    # Looking straight → Attentive
    if yaw_abs <= 20 and pitch_abs <= 15:
        return "Attentive"

    # Slightly turned → Partial
    elif (20 < yaw_abs <= 35) or (15 < pitch_abs <= 25):
        return "Partial"

    # Too turned away → Inattentive
    else:
        return "Inattentive"


# -------------------------------
# Estimate head pose using
# 6 facial landmarks + solvePnP
# Returns yaw, pitch, roll angles
# -------------------------------
def get_head_pose(face_landmarks, image_w, image_h):

    # 2D points from the face landmarks on screen
    image_points = np.array([
        (face_landmarks.landmark[1].x * image_w, face_landmarks.landmark[1].y * image_h),    # Nose tip
        (face_landmarks.landmark[152].x * image_w, face_landmarks.landmark[152].y * image_h), # Chin
        (face_landmarks.landmark[33].x * image_w, face_landmarks.landmark[33].y * image_h),   # Left eye
        (face_landmarks.landmark[263].x * image_w, face_landmarks.landmark[263].y * image_h), # Right eye
        (face_landmarks.landmark[61].x * image_w, face_landmarks.landmark[61].y * image_h),   # Left mouth
        (face_landmarks.landmark[291].x * image_w, face_landmarks.landmark[291].y * image_h)  # Right mouth
    ], dtype="double")

    # 3D real world positions of the same points
    model_points = np.array([
        (0.0, 0.0, 0.0),        # Nose tip
        (0.0, -63.6, -12.5),    # Chin
        (-43.3, 32.7, -26.0),   # Left eye
        (43.3, 32.7, -26.0),    # Right eye
        (-28.9, -28.9, -24.1),  # Left mouth
        (28.9, -28.9, -24.1)    # Right mouth
    ])

    # Camera settings (approximate)
    focal_length = image_w
    center = (image_w / 2, image_h / 2)
    camera_matrix = np.array([
        [focal_length, 0, center[0]],
        [0, focal_length, center[1]],
        [0, 0, 1]
    ], dtype="double")

    # No lens distortion assumed
    dist_coeffs = np.zeros((4, 1))

    # Solve for rotation and translation
    success, rotation_vector, translation_vector = cv2.solvePnP(
        model_points, image_points, camera_matrix, dist_coeffs
    )

    # Convert rotation vector to matrix
    rmat, _ = cv2.Rodrigues(rotation_vector)

    # Extract euler angles
    angles, _, _, _, _, _ = cv2.RQDecomp3x3(rmat)
    pitch, yaw, roll = angles

    # Fix pitch range to stay between -90 and 90
    if pitch > 90:
        pitch = pitch - 180
    elif pitch < -90:
        pitch = pitch + 180

    return yaw, pitch, roll


# -------------------------------
# Main processing function
# Called by Flask when video is uploaded
# -------------------------------
def process_video(video_path, output_path, csv_path, summary_path):

    # Initialize face mesh
    face_mesh = mp_face_mesh.FaceMesh(
        static_image_mode=False,
        max_num_faces=3,
        refine_landmarks=True
    )

    # Open CSV file for per-frame data
    csv_file = open(csv_path, "w", newline="")
    csv_writer = csv.writer(csv_file)
    csv_writer.writerow(["Frame", "Student", "Yaw", "Pitch", "Attention"])

    # Dynamic summary and smoothing storage
    # These grow automatically as students are detected
    summary = {}
    yaw_history = {}
    pitch_history = {}

    # Load input video
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        raise RuntimeError(f"Failed to open video file: {video_path}")

    fps = cap.get(cv2.CAP_PROP_FPS)

    # Only process 4 frames per second
    frame_interval = max(int(round(fps / 4)), 1)
    frame_width = int(cap.get(3))
    frame_height = int(cap.get(4))

    # Setup output video writer at 4fps
    out = cv2.VideoWriter(
        output_path,
        cv2.VideoWriter_fourcc(*'mp4v'),
        4,
        (frame_width, frame_height)
    )

    frame_count = 0

    # -------------------------------
    # Main frame loop
    # -------------------------------
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        frame_count += 1

        # Skip frames we don't need to process
        if frame_count % frame_interval != 0:
            continue

        # Convert BGR to RGB for MediaPipe
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = face_mesh.process(rgb_frame)

        faces_data = []

        if results.multi_face_landmarks:

            # Collect all detected faces
            for face_landmarks in results.multi_face_landmarks:
                h, w, _ = frame.shape
                nose = face_landmarks.landmark[1]
                x = int(nose.x * w)
                y = int(nose.y * h)
                faces_data.append({"landmarks": face_landmarks, "x": x, "y": y})

            # Sort faces left to right so Student 1 is always leftmost
            faces_data = sorted(faces_data, key=lambda f: f["x"])

            # Reset frame counts for overview panel
            attentive_count = 0
            partial_count = 0
            inattentive_count = 0
            total_count = len(faces_data)

            # Process each face
            for i, face in enumerate(faces_data):
                student_id = f"Student {i+1}"
                student_index = i + 1

                x = face["x"]
                y = face["y"]
                h, w, _ = frame.shape

                # Get head angles
                yaw, pitch, roll = get_head_pose(face["landmarks"], w, h)

                # Auto create storage for new students
                if student_index not in summary:
                    summary[student_index] = {"Attentive": 0, "Partial": 0, "Inattentive": 0, "Total": 0}
                    yaw_history[student_index] = []
                    pitch_history[student_index] = []

                # Add to smoothing history
                yaw_history[student_index].append(yaw)
                pitch_history[student_index].append(pitch)

                # Keep only last 3 values for smoothing
                if len(yaw_history[student_index]) > 3:
                    yaw_history[student_index].pop(0)
                    pitch_history[student_index].pop(0)

                # Compute smoothed averages
                yaw_avg = sum(yaw_history[student_index]) / len(yaw_history[student_index])
                pitch_avg = sum(pitch_history[student_index]) / len(pitch_history[student_index])

                # Classify attention
                attention = classify_attention(yaw_avg, pitch_avg)

                # Set color based on attention
                if attention == "Attentive":
                    attentive_count += 1
                    color = (0, 255, 0)    # Green
                elif attention == "Partial":
                    partial_count += 1
                    color = (0, 255, 255)  # Yellow
                else:
                    inattentive_count += 1
                    color = (0, 0, 255)    # Red

                # Update summary counts
                summary[student_index]["Total"] += 1
                summary[student_index][attention] += 1

                # Save to per-frame CSV
                csv_writer.writerow([
                    frame_count, student_id,
                    round(yaw_avg, 2), round(pitch_avg, 2), attention
                ])

                # Draw nose dot with attention color
                cv2.circle(frame, (x, y), 5, color, -1)

                # Draw full face mesh
                mp_drawing.draw_landmarks(
                    frame, face["landmarks"],
                    mp_face_mesh.FACEMESH_TESSELATION,
                    landmark_drawing_spec=None,
                    connection_drawing_spec=mp_drawing_styles.get_default_face_mesh_tesselation_style()
                )

                # Draw attention label
                cv2.putText(frame, attention, (x - 50, y - 20),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)

                # Draw yaw and pitch angles
                cv2.putText(frame, f"Yaw: {int(yaw_avg)} Pitch: {int(pitch_avg)}",
                    (x - 80, y + 30), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 2)

            # -------------------------------
            # Draw class overview panel
            # in top left corner
            # -------------------------------
            cv2.rectangle(frame, (10, 10), (250, 100), (0, 0, 0), -1)
            cv2.putText(frame, f"Attentive:   {attentive_count}/{total_count}", (20, 35), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
            cv2.putText(frame, f"Partial:     {partial_count}/{total_count}", (20, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
            cv2.putText(frame, f"Inattentive: {inattentive_count}/{total_count}", (20, 85), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)

        # Save processed frame to output video
        out.write(frame)

    # -------------------------------
    # Cleanup video resources
    # -------------------------------
    cap.release()
    out.release()
    csv_file.close()

    # -------------------------------
    # Write final summary report CSV
    # -------------------------------
    with open(summary_path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Student", "Attentive %", "Partial %", "Inattentive %"])

        for student, data in summary.items():
            total = data["Total"]
            if total == 0:
                continue
            writer.writerow([
                f"Student {student}",
                round((data["Attentive"] / total) * 100, 2),
                round((data["Partial"] / total) * 100, 2),
                round((data["Inattentive"] / total) * 100, 2)
            ])