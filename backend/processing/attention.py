# ********************************************************************
# Attention Classification (Only for the head pose estimation not EAR)
# Classifies attention based on yaw (left/right) and pitch (up/down)
# ********************************************************************

def classify_attention(yaw, pitch):
    yaw_abs = abs(yaw)
    pitch_abs = abs(pitch)

    # Looking straight -> Attentive
    if yaw_abs <= 20 and pitch_abs <= 15:
        return "Attentive"

    # Slightly turned -> Partial
    elif (20 < yaw_abs <= 35) or (15 < pitch_abs <= 25):
        return "Partial"

    # Too turned away -> Inattentive
    else:
        return "Inattentive"