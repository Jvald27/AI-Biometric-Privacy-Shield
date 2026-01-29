import cv2
import face_recognition
import numpy as np
import time
import warnings

warnings.filterwarnings("ignore", category=UserWarning)

def enroll_user():
    print("Initializing Camera for Biometric Enrollment...")
    cap = cv2.VideoCapture(0)
    user_encoding = None
    start_time = time.time()

    while True:
        ret, frame = cap.read()
        if not ret: break
        remaining = 5 - int(time.time() - start_time)
        display_frame = frame.copy()
        cv2.putText(display_frame, f"LOCKING BIOMETRICS: {remaining}s", (30, 50),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2)
        cv2.imshow('Registration Phase', display_frame)

        if remaining <= 0:
            # OPTIMIZATION: Small frame for enrollment too
            small_frame = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25)
            rgb_small_frame = cv2.cvtColor(small_frame, cv2.COLOR_BGR2RGB)
            encodings = face_recognition.face_encodings(rgb_small_frame, model="hog")
            if encodings:
                user_encoding = encodings[0]
                print("✅ Identity Authenticated.")
                break
            else:
                start_time = time.time()
        if cv2.waitKey(1) & 0xFF == ord('q'): break
    cap.release()
    cv2.destroyAllWindows()
    return user_encoding

# --- START PROTECTED SESSION ---
authorized_user = enroll_user()

if authorized_user is not None:
    cap = cv2.VideoCapture(0)
    print("🛡️ Privacy Shield Active. Monitoring for intruders...")

    # OPTIMIZATION: Toggle for frame skipping
    process_this_frame = True

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret: break

        # OPTIMIZATION 1: Only process every other frame to save CPU
        if process_this_frame:
            # OPTIMIZATION 2: Downscale frame to 1/4 size for much faster math
            small_frame = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25)
            rgb_small_frame = cv2.cvtColor(small_frame, cv2.COLOR_BGR2RGB)

            # Find faces in the tiny frame
            face_locations = face_recognition.face_locations(rgb_small_frame, model="hog")
            face_encodings = face_recognition.face_encodings(rgb_small_frame, face_locations)

            face_names = []
            for face_encoding in face_encodings:
                matches = face_recognition.compare_faces([authorized_user], face_encoding, tolerance=0.5)
                name = "AUTHORIZED" if True in matches else "INTRUDER"
                face_names.append(name)

        process_this_frame = not process_this_frame

        # OPTIMIZATION 3: Scale locations back up to original frame size
        for (top, right, bottom, left), name in zip(face_locations, face_names):
            top *= 4
            right *= 4
            bottom *= 4
            left *= 4

            if name == "INTRUDER":
                face_roi = frame[top:bottom, left:right]
                if face_roi.size > 0:
                    face_roi = cv2.GaussianBlur(face_roi, (99, 99), 30)
                    frame[top:bottom, left:right] = face_roi
                cv2.rectangle(frame, (left, top), (right, bottom), (0, 0, 255), 2)
                cv2.putText(frame, "INTRUDER REDACTED", (left, top - 10), 0, 0.6, (0, 0, 255), 2)
            else:
                cv2.rectangle(frame, (left, top), (right, bottom), (0, 255, 0), 2)
                cv2.putText(frame, "AUTHORIZED", (left, top - 10), 0, 0.6, (0, 255, 0), 2)

        cv2.imshow('Jose AI Privacy Shield', frame)
        if cv2.waitKey(1) & 0xFF == ord('q'): break

    cap.release()
    cv2.destroyAllWindows()