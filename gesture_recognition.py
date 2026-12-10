class GestureRecognizer:

    def count_fingers(self, hand, handedness):

        fingers = []

        # Thumb
        if handedness == "Right":

            if hand[4].x < hand[3].x:
                fingers.append(1)
            else:
                fingers.append(0)

        else:

            if hand[4].x > hand[3].x:
                fingers.append(1)
            else:
                fingers.append(0)

        # Four fingers
        tips = [8, 12, 16, 20]
        joints = [6, 10, 14, 18]

        for tip, joint in zip(tips, joints):

            if hand[tip].y < hand[joint].y:
                fingers.append(1)
            else:
                fingers.append(0)

        return fingers

    def recognize_gesture(self, fingers):

        gestures = {

            (0, 0, 0, 0, 0): "FIST",

            (1, 1, 1, 1, 1): "OPEN PALM",

            (0, 1, 1, 0, 0): "PEACE",

            (0, 1, 0, 0, 0): "POINTING",

            (0, 1, 1, 1, 0): "THREE FINGERS"

        }

        return gestures.get(tuple(fingers), "UNKNOWN")