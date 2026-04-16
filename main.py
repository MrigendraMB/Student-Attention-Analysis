import cv2
import mediapipe as mp
import numpy as np

# -------------------------------
# Initialize MediaPipe Face Mesh
# -------------------------------
mp_face_mesh = mp.solutions.face_mesh
face_mesh = mp_face_mesh.FaceMesh(
    static_image_mode=False,
    max_num_faces=3,
    refine_landmarks=True
)

# -------------------------------
# Load Video
# -------------------------------
video_path = "input.mp4"  # change this
cap = cv2.VideoCapture(video_path)

fps = cap.get(cv2.CAP_PROP_FPS)
frame_interval = int(fps / 4)  # ~4 frames per second
