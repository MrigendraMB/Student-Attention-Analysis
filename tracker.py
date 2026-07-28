from deep_sort_realtime.deepsort_tracker import DeepSort

# Initialize DeepSort
tracker = DeepSort(
    max_age=30,          # How many frames to keep a lost track alive
    n_init=2,            # Frames needed to confirm a new track
    nms_max_overlap=1.0,
    max_cosine_distance=0.3,
    nn_budget=None
)


def get_tracked_faces(faces_data, frame):
    """
    Takes raw face detections and returns same faces
    but with persistent DeepSort track IDs attached.
    """
    if not faces_data:
        return []

    # Build detection list for DeepSort
    # Format: ([x, y, w, h], confidence, class)
    detections = []
    for face in faces_data:
        x1 = face["crop_x"]
        y1 = face["crop_y"]
        w  = face["crop_w"]
        h  = face["crop_h"]
        detections.append(([x1, y1, w, h], 0.99, "face"))

    # Run DeepSort
    tracks = tracker.update_tracks(detections, frame=frame)

    # Match tracks back to faces by closest bounding box center
    tracked_faces = []
    for track in tracks:
        if not track.is_confirmed():
            continue

        track_id = track.track_id
        tx1, ty1, tx2, ty2 = track.to_ltrb()
        track_cx = (tx1 + tx2) / 2
        track_cy = (ty1 + ty2) / 2

        # Find closest face detection to this track
        best_face = None
        best_dist = float("inf")
        for face in faces_data:
            face_cx = face["crop_x"] + face["crop_w"] / 2
            face_cy = face["crop_y"] + face["crop_h"] / 2
            dist = abs(face_cx - track_cx) + abs(face_cy - track_cy)
            if dist < best_dist:
                best_dist = dist
                best_face = face

        if best_face and best_dist < 100:
            tracked_faces.append({
                **best_face,
                "track_id": track_id
            })

    return tracked_faces
