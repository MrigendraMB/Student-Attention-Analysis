import cv2
import mediapipe as mp
import numpy as np

# **************************************************
# Here we divide the face detection in Two stage 
# Stage 1 - Find face locations (Just to detect faces)
# Stage 2 - Run FaceMesh on each crop (Then apply the mesh to that croped face)
# **************************************************

mp_face_detection = mp.solutions.face_detection
mp_face_mesh = mp.solutions.face_mesh

face_detector = mp_face_detection.FaceDetection(
    model_selection=1, 
    min_detection_confidence=0.3
)

face_mesh = mp_face_mesh.FaceMesh(
    static_image_mode=True,   
    max_num_faces=1,         
    refine_landmarks=True,
    min_detection_confidence=0.3
)


def detect_faces_two_stage(frame):
    h, w = frame.shape[:2]
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # ***********************************
    # Stage 1 - Detect face locations
    # ***********************************
    detection_results = face_detector.process(rgb_frame)

    faces = []

    if not detection_results.detections:
        return faces

    for detection in detection_results.detections:
        # Get bounding box
        bbox = detection.location_data.relative_bounding_box

        # Convert to pixel coordinates
        x1 = max(0, int(bbox.xmin * w) - 20)          # add padding
        y1 = max(0, int(bbox.ymin * h) - 20)          # add padding
        x2 = min(w, int((bbox.xmin + bbox.width) * w) + 20)
        y2 = min(h, int((bbox.ymin + bbox.height) * h) + 20)

        # Crop face region
        face_crop = frame[y1:y2, x1:x2]

        if face_crop.size == 0:
            continue

        # **********************************************************************************
        # Stage 2 - Upscale crop and run FaceMesh on it by 300 * 300 for better detection
        # **********************************************************************************
        face_resized = cv2.resize(face_crop, (300, 300))
        rgb_crop = cv2.cvtColor(face_resized, cv2.COLOR_BGR2RGB)

        mesh_results = face_mesh.process(rgb_crop)

        if not mesh_results.multi_face_landmarks:
            continue

        # Get landmarks and map back to original frame
        face_landmarks = mesh_results.multi_face_landmarks[0]

        # Map nose position back to original frame
        nose = face_landmarks.landmark[1]
        crop_w = x2 - x1
        crop_h = y2 - y1

        nose_x = int(x1 + nose.x * crop_w)
        nose_y = int(y1 + nose.y * crop_h)

        faces.append({
            "landmarks": face_landmarks,
            "x": nose_x,
            "y": nose_y,
            "crop_x": x1,
            "crop_y": y1,
            "crop_w": crop_w,
            "crop_h": crop_h
        })

    return faces