import cv2
import numpy as np

# ****************************************************************************************************
# Preprocess frame before passing to MediaPipe which helps to improves face detection for low resolution videos
# ****************************************************************************************************
def preprocess_frame(frame):

    # Here we make small faces bigger and easier to detect
    frame = cv2.resize(frame, (1920, 1080), interpolation=cv2.INTER_CUBIC)

    # Removes blur and noise from low quality video
    frame = cv2.fastNlMeansDenoisingColored(frame, None, 10, 10, 7, 21)

    # Makes faces clearer and more defined
    sharpen_kernel = np.array([
        [0, -1,  0],
        [-1, 5, -1],
        [0, -1,  0]
    ])
    frame = cv2.filter2D(frame, -1, sharpen_kernel)

    # Helps detect faces in uneven lighting
    lab = cv2.cvtColor(frame, cv2.COLOR_BGR2LAB)
    l, a, b = cv2.split(lab)
    clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8, 8))
    l = clahe.apply(l)
    lab = cv2.merge((l, a, b))
    frame = cv2.cvtColor(lab, cv2.COLOR_LAB2BGR)

    return frame