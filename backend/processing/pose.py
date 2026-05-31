import cv2
import numpy as np

# ********************************************************************
# Head Pose Estimation
# Estimates head pose using 6 facial landmarks + solvePnP
# """"""""" RETURN YAW, PITCH AND ROLL FORM THIS FUNCTION """""""""
# ********************************************************************

def get_head_pose(face_landmarks, image_w, image_h):

    # Here we get 2D 6 points from the face landmarks on screen (landmarks comes from the video processing function in the video.py)
    image_points = np.array([
        (face_landmarks.landmark[1].x * image_w, face_landmarks.landmark[1].y * image_h),    # Nose tip
        (face_landmarks.landmark[152].x * image_w, face_landmarks.landmark[152].y * image_h), # Chin
        (face_landmarks.landmark[33].x * image_w, face_landmarks.landmark[33].y * image_h),   # Left eye
        (face_landmarks.landmark[263].x * image_w, face_landmarks.landmark[263].y * image_h), # Right eye
        (face_landmarks.landmark[61].x * image_w, face_landmarks.landmark[61].y * image_h),   # Left mouth
        (face_landmarks.landmark[291].x * image_w, face_landmarks.landmark[291].y * image_h)  # Right mouth
    ], dtype="double")

    # Here is the 3D real world positions of the same points this is the default points of human face (RESEARCH BASED)
    model_points = np.array([
        (0.0, 0.0, 0.0),        # Nose tip
        (0.0, -63.6, -12.5),    # Chin
        (-43.3, 32.7, -26.0),   # Left eye
        (43.3, 32.7, -26.0),    # Right eye
        (-28.9, -28.9, -24.1),  # Left mouth
        (28.9, -28.9, -24.1)    # Right mouth
    ])

    # Camera settings (approximate) (Here we define the camera settings)
    focal_length = image_w
    center = (image_w / 2, image_h / 2)
    camera_matrix = np.array([
        [focal_length, 0, center[0]],
        [0, focal_length, center[1]],
        [0, 0, 1]
    ], dtype="double")

    # No lens distortion assumed
    dist_coeffs = np.zeros((4, 1))

    # Solve for rotation and translation (Here we use solvePnP with above video datas which do how 2D point which gets from video in the 3D env)
    success, rotation_vector, translation_vector = cv2.solvePnP(
        model_points, image_points, camera_matrix, dist_coeffs
    )

    # Convert rotation vector to matrix (because of complex to read)
    rmat, _ = cv2.Rodrigues(rotation_vector)

    # Extract euler angles
    angles, _, _, _, _, _ = cv2.RQDecomp3x3(rmat)
    pitch, yaw, roll = angles

    # Here we fix pitch range to stay between -90 and 90
    if pitch > 90:
        pitch = pitch - 180
    elif pitch < -90:
        pitch = pitch + 180

    return yaw, pitch, roll