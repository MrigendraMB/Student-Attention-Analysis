import cv2
import mediapipe as mp
from backend.processing.pose import get_head_pose
from backend.processing.attention import classify_attention
from backend.processing.detector import detect_faces_two_stage


# *************************
# Initialize MediaPipe
# *************************
mp_face_mesh = mp.solutions.face_mesh
mp_drawing = mp.solutions.drawing_utils
mp_drawing_styles = mp.solutions.drawing_styles

# **************************************************************************
# """"""""""" MAIN PROCESSING FUNCTION """""""""""
# Called by Flask when video is uploaded and Returns summary and frame_data
# **************************************************************************
def process_video(video_path, output_path):

    # These will be returned to Flask (i.e. summary and frame data which will append soon)
    summary = {}
    frame_data = []

    # Smoothing storage (To smoothing the video for better result we do smoothing by calculating the avg of 3 data)
    yaw_history = {}
    pitch_history = {}

    # Load input video
    cap = cv2.VideoCapture(video_path)
    fps = cap.get(cv2.CAP_PROP_FPS)

    # Only process 4 frames per second (i.e. 4fps)
    frame_interval = int(fps / 4)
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

    # *************************
    # MAIN FRAME LOOP
    # *************************

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        frame_count += 1

        # Skip frames we don't need to process
        if frame_count % frame_interval != 0:
            continue

        # *************************
        # Two stage face detection
        # Detects far and close faces
        # *************************
        faces_data = detect_faces_two_stage(frame)

        if len(faces_data) > 0:

            # Sort faces left to right (For now only """"CHANGE NEEDED LATTER WHEN DONE TRACKING SYS"""")
            faces_data = sorted(faces_data, key=lambda f: f["x"])

            # Remove duplicate faces that are too close
            filtered_faces = []
            for face in faces_data:
                too_close = False
                for existing in filtered_faces:
                    distance = abs(face["x"] - existing["x"])
                    if distance < 50:
                        too_close = True
                        break
                if not too_close:
                    filtered_faces.append(face)

            faces_data = filtered_faces

            # Reset counts for overview panel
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

                # Get head angles using crop dimensions
                yaw, pitch, roll = get_head_pose(
                    face["landmarks"],
                    face["crop_w"],
                    face["crop_h"]
                )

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

                attention = classify_attention(yaw_avg, pitch_avg)

                # Set color based on attention
                if attention == "Attentive":
                    attentive_count += 1
                    color = (0, 255, 0)    
                elif attention == "Partial":
                    partial_count += 1
                    color = (0, 255, 255)  
                else:
                    inattentive_count += 1
                    color = (0, 0, 255)    

                # Update summary counts
                summary[student_index]["Total"] += 1
                summary[student_index][attention] += 1

                # Save frame data to list
                frame_data.append({
                    "frame": frame_count,
                    "student": student_id,
                    "yaw": round(yaw_avg, 2),
                    "pitch": round(pitch_avg, 2),
                    "attention": attention
                })

                # Draw nose dot with attention color
                cv2.circle(frame, (x, y), 5, color, -1)

                # Draw full face mesh
                # mp_drawing.draw_landmarks(
                #     frame, face["landmarks"],
                #     mp_face_mesh.FACEMESH_TESSELATION,
                #     landmark_drawing_spec=None,
                #     connection_drawing_spec=mp_drawing_styles.get_default_face_mesh_tesselation_style()
                # )

                # Draw attention label
                cv2.putText(frame, attention, (x - 50, y - 20),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)

                # Draw student id
                cv2.putText(frame, student_id, (x - 50, y - 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)

                # Draw yaw and pitch angles
                cv2.putText(frame, f"Yaw: {int(yaw_avg)} Pitch: {int(pitch_avg)}",
                    (x - 80, y + 30), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 2)

            # *************************
            # Draw class overview panel
            # *************************
            cv2.rectangle(frame, (10, 10), (250, 100), (0, 0, 0), -1)
            cv2.putText(frame, f"Attentive:   {attentive_count}/{total_count}", (20, 35), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
            cv2.putText(frame, f"Partial:     {partial_count}/{total_count}", (20, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
            cv2.putText(frame, f"Inattentive: {inattentive_count}/{total_count}", (20, 85), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)

        out.write(frame)

    cap.release()
    out.release()

    return {
        "summary": summary,
        "frame_data": frame_data
    }
