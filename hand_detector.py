import cv2
import mediapipe as mp


class HandDetector:

    def __init__(self, model_path, max_hands=2):

        # MediaPipe Tasks API
        base_options = mp.tasks.BaseOptions(
            model_asset_path=model_path
        )

        options = mp.tasks.vision.HandLandmarkerOptions(
            base_options=base_options,
            running_mode=mp.tasks.vision.RunningMode.VIDEO,
            num_hands=max_hands,
            min_hand_detection_confidence=0.6,
            min_hand_presence_confidence=0.6,
            min_tracking_confidence=0.6
        )

        self.detector = (
            mp.tasks.vision.HandLandmarker.create_from_options(options)
        )

        self.timestamp = 0

        # Hand connections
        self.connections = (
            mp.tasks.vision.HandLandmarksConnections.HAND_CONNECTIONS
        )

    def find_hands(self, frame):

        # BGR to RGB
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        # Convert frame into MediaPipe image
        image = mp.Image(
            image_format=mp.ImageFormat.SRGB,
            data=rgb
        )

        # Timestamp must increase
        self.timestamp += 33

        # Detect hands
        results = self.detector.detect_for_video(
            image,
            self.timestamp
        )

        return results

    def draw_landmarks(self, frame, results):

        height, width, _ = frame.shape

        if results.hand_landmarks:

            for hand in results.hand_landmarks:

                # Draw points
                for point in hand:

                    x = int(point.x * width)
                    y = int(point.y * height)

                    cv2.circle(
                        frame,
                        (x, y),
                        5,
                        (0, 255, 0),
                        cv2.FILLED
                    )

                # Draw connections
                for connection in self.connections:

                    start = hand[connection.start]
                    end = hand[connection.end]

                    x1 = int(start.x * width)
                    y1 = int(start.y * height)

                    x2 = int(end.x * width)
                    y2 = int(end.y * height)

                    cv2.line(
                        frame,
                        (x1, y1),
                        (x2, y2),
                        (255, 0, 0),
                        2
                    )

        return frame

    def close(self):

        self.detector.close()