import cv2
import mediapipe as mp
import numpy as np
import csv


# -------------------------------
# Initialize MediaPipe Face Mesh
# -------------------------------
mp_face_mesh = mp.solutions.face_mesh

mp_drawing = mp.solutions.drawing_utils
mp_drawing_styles = mp.solutions.drawing_styles

face_mesh = mp_face_mesh.FaceMesh(
    static_image_mode=False,
    max_num_faces=3,
    refine_landmarks=True
)

csv_file = open("frame_data.csv", "w", newline="")
csv_writer = csv.writer(csv_file)
csv_writer.writerow(["Frame", "Student", "Yaw", "Pitch", "Attention"])

summary = {
    1: {"Attentive": 0, "Partial": 0, "Inattentive": 0, "Total": 0},
    2: {"Attentive": 0, "Partial": 0, "Inattentive": 0, "Total": 0},
    3: {"Attentive": 0, "Partial": 0, "Inattentive": 0, "Total": 0}
}

# -------------------------------
# Load Video
# -------------------------------
video_path = "input.mp4"  # change this
cap = cv2.VideoCapture(video_path)

fps = cap.get(cv2.CAP_PROP_FPS)
frame_interval = int(fps / 4)  # ~4 frames per second

# -------------------------------
# Video Writer (for saving output)
# -------------------------------
frame_width = int(cap.get(3))
frame_height = int(cap.get(4))

output_fps = 4

out = cv2 .VideoWriter(
  "output.mp4",
  cv2.VideoWriter_fourcc(*'mp4v'),
  output_fps,
  (frame_width, frame_height)
)

frame_count = 0

#  -------------------------------
# Smoothing storage
# -------------------------------
yaw_history = {1: [], 2: [], 3: []}
pitch_history = {1: [], 2: [], 3: []}

# -------------------------------
# Classification rule
# -------------------------------

def classify_attention(yaw, pitch):
    # Absolute values
    yaw_abs = abs(yaw)
    pitch_abs = abs(pitch)

    # Attentive
    if yaw_abs <= 20 and pitch_abs <= 15:
        return "Attentive"

    # Partially Attentive
    elif (20 < yaw_abs <= 35) or (15 < pitch_abs <= 25):
        return "Partial"

    # Inattentive
    else:
        return "Inattentive"


# Head Pose Estimation
def get_head_pose(face_landmarks, image_w, image_h):
    # 2D image points
    image_points = np.array([
        (face_landmarks.landmark[1].x * image_w, face_landmarks.landmark[1].y * image_h),   # Nose
        (face_landmarks.landmark[152].x * image_w, face_landmarks.landmark[152].y * image_h), # Chin
        (face_landmarks.landmark[33].x * image_w, face_landmarks.landmark[33].y * image_h),  # Left eye
        (face_landmarks.landmark[263].x * image_w, face_landmarks.landmark[263].y * image_h), # Right eye
        (face_landmarks.landmark[61].x * image_w, face_landmarks.landmark[61].y * image_h),  # Left mouth
        (face_landmarks.landmark[291].x * image_w, face_landmarks.landmark[291].y * image_h) # Right mouth
    ], dtype="double")

     # 3D model points
    model_points = np.array([
        (0.0, 0.0, 0.0),       
        (0.0, -63.6, -12.5),   
        (-43.3, 32.7, -26.0),  
        (43.3, 32.7, -26.0),   
        (-28.9, -28.9, -24.1), 
        (28.9, -28.9, -24.1)
    ])

    # Camera matrix
    focal_length = image_w
    center = (image_w / 2, image_h / 2)

    camera_matrix = np.array([
        [focal_length, 0, center[0]],
        [0, focal_length, center[1]],
        [0, 0, 1]
    ], dtype="double")

    dist_coeffs = np.zeros((4,1))  # no distortion

    # Solve PnP
    success, rotation_vector, translation_vector = cv2.solvePnP(
        model_points,
        image_points,
        camera_matrix,
        dist_coeffs
    )

    # Convert rotation vector to matrix
    rmat, _ = cv2.Rodrigues(rotation_vector)

    # Get angles
    angles, _, _, _, _, _ = cv2.RQDecomp3x3(rmat)

    pitch, yaw, roll = angles

    # Fix pitch range
    if pitch > 90:
        pitch = pitch - 180
    elif pitch < -90:
        pitch = pitch + 180

    return yaw, pitch, roll

# -------------------------------
# Main Loop
# -------------------------------
while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    frame_count += 1

    # Skip frames
    if frame_count % frame_interval != 0:
        continue

    # Convert to RGB (MediaPipe needs this)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # Process frame
    results = face_mesh.process(rgb_frame)

    faces_data = []

    if results.multi_face_landmarks:
        for face_landmarks in results.multi_face_landmarks:
            h, w, _ = frame.shape

            # Get nose tip (landmark 1) for sorting
            nose = face_landmarks.landmark[1]
            x = int(nose.x * w)
            y = int(nose.y * h)

            faces_data.append({
                "landmarks": face_landmarks,
                "x": x,
                "y": y
            })

        # -------------------------------
        # Sort faces LEFT → RIGHT
        # -------------------------------
        faces_data = sorted(faces_data, key=lambda f: f["x"])

        attentive_count = 0
        partial_count = 0
        inattentive_count = 0
        total_count = len(faces_data)

        # -------------------------------
        # Assign Student IDs
        # -------------------------------
        for i, face in enumerate(faces_data):
            student_id = f"Student {i+1}"
            student_index = i + 1

            x = face["x"]
            y = face["y"]

            # -------------------------------
            # Head Pose Estimation
            # -------------------------------
            h, w, _ = frame.shape
            yaw, pitch, roll = get_head_pose(face["landmarks"], w, h)

            # -------------------------------
            # SMOOTHING
            # -------------------------------
            # Store values
            yaw_history[student_index].append(yaw)
            pitch_history[student_index].append(pitch)

            # Keep only last 5 values
            if len(yaw_history[student_index]) > 3:
                yaw_history[student_index].pop(0)
                pitch_history[student_index].pop(0)

            # Compute average
            yaw_avg = sum(yaw_history[student_index]) / len(yaw_history[student_index])
            pitch_avg = sum(pitch_history[student_index]) / len(pitch_history[student_index])


            # Show angles
            cv2.putText(
                frame,
                # f"Yaw: {int(yaw)} Pitch: {int(pitch)}",
                f"Yaw: {int(yaw_avg)} Pitch: {int(pitch_avg)}",
                (x - 80, y + 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5,
                (0, 255, 255),
                2
            )

            # attention classify
            attention = classify_attention(yaw_avg, pitch_avg)

            if attention == "Attentive":
                attentive_count += 1
            elif attention == "Partial":
                partial_count += 1
            else:
                inattentive_count += 1

            summary[student_index]["Total"] += 1
            summary[student_index][attention] += 1

            csv_writer.writerow([
                frame_count,
                student_id,
                round(yaw_avg, 2),
                round(pitch_avg, 2),
                attention
            ])


            # Draw circle on nose
            # -------------------------------
            # Existing drawing
            # -------------------------------
            cv2.circle(frame, (x, y), 5, (0, 255, 0), -1)

            mp_drawing.draw_landmarks(
                frame,
                face["landmarks"],
                mp_face_mesh.FACEMESH_TESSELATION,
                landmark_drawing_spec=None,
                connection_drawing_spec=mp_drawing_styles.get_default_face_mesh_tesselation_style()
            )

            # Label student
            if attention == "Attentive":
                color = (0, 255, 0)    # Green
            elif attention == "Partial":
                color = (0, 255, 255)  # Yellow
            else:
                color = (0, 0, 255)

            cv2.putText(
                frame,
                # student_id,
                attention,
                (x - 50, y - 20),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 255, 0),
                2
            )

    # -------------------------------
    # Show live
    # -------------------------------
    cv2.rectangle(frame, (10, 10), (250, 100), (0, 0, 0), -1)
    cv2.putText(frame, f"Attentive:   {attentive_count}/{total_count}", (20, 35), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
    cv2.putText(frame, f"Partial:     {partial_count}/{total_count}", (20, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
    cv2.putText(frame, f"Inattentive: {inattentive_count}/{total_count}", (20, 85), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)


    cv2.imshow("Attention Analysis", frame)

    # -------------------------------
    # Save frame
    # -------------------------------
    out.write(frame)

    # Exit on 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# -------------------------------
# Cleanup
# -------------------------------
cap.release()
out.release()
cv2.destroyAllWindows()


with open("summary_report.csv", "w", newline="") as f:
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

    csv_file.close()
