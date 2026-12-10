import cv2
import time

from hand_detector import HandDetector
from gesture_recognition import GestureRecognizer


# Model path
MODEL_PATH = "models/hand_landmarker.task"


# Open webcam
cap = cv2.VideoCapture(0)

if not cap.isOpened():

    print("Camera not detected!")
    exit()


# Initialize classes
detector = HandDetector(MODEL_PATH, max_hands=2)

recognizer = GestureRecognizer()


previous_time = 0


while True:

    # Capture webcam frame
    success, frame = cap.read()

    if not success:

        print("Unable to capture video")
        break

    # Mirror camera
    frame = cv2.flip(frame, 1)

    # Detect hands
    results = detector.find_hands(frame)

    # Draw landmarks
    frame = detector.draw_landmarks(frame, results)

    # Check detected hands
    if results.hand_landmarks:

        for i, hand in enumerate(results.hand_landmarks):

            # Get handedness
            handedness = (
                results.handedness[i][0].category_name
            )

            # Count fingers
            fingers = recognizer.count_fingers(
                hand,
                handedness
            )

            # Recognize gesture
            gesture = recognizer.recognize_gesture(fingers)

            total_fingers = sum(fingers)

            # Display gesture
            cv2.putText(
                frame,
                f"Gesture: {gesture}",
                (20, 50),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2
            )

            # Display fingers
            cv2.putText(
                frame,
                f"Fingers: {total_fingers}",
                (20, 90),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (255, 255, 0),
                2
            )

            # Display hand type
            cv2.putText(
                frame,
                f"Hand: {handedness}",
                (20, 130),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (255, 255, 255),
                2
            )

    else:

        cv2.putText(
            frame,
            "No Hand Detected",
            (20, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 0, 255),
            2
        )

    # Calculate FPS
    current_time = time.time()

    fps = (
        1 / (current_time - previous_time)
        if previous_time != 0
        else 0
    )

    previous_time = current_time

    cv2.putText(
        frame,
        f"FPS: {int(fps)}",
        (20, 170),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255, 255, 255),
        2
    )

    # Show output
    cv2.imshow(
        "Real-Time Hand Gesture Tracking",
        frame
    )

    # Press Q to exit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break


# Release resources
cap.release()

detector.close()

cv2.destroyAllWindows()