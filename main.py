from ui import create_paint_window, draw_buttons
from hand_tracking import get_hand_landmarks
from drawing import add_new_points, reset_canvas, draw_lines, add_point
import cv2

def main():
    paintWindow = create_paint_window()
    colorIndex = 0
    cap = cv2.VideoCapture(0)

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame = cv2.flip(frame, 1)
        draw_buttons(frame, colorIndex)

        landmarks = get_hand_landmarks(frame, draw=True)
        if landmarks:
            fore_finger, thumb = landmarks[8], landmarks[4]
            cv2.circle(frame, fore_finger, 3, (0, 255, 0), -1)

            if (thumb[1] - fore_finger[1]) < 30:
                add_new_points()
            elif fore_finger[1] <= 65:
                if 40 <= fore_finger[0] <= 140:  # Clear
                    reset_canvas(paintWindow)
                elif 160 <= fore_finger[0] <= 255:
                    colorIndex = 0
                elif 275 <= fore_finger[0] <= 370:
                    colorIndex = 1
                elif 390 <= fore_finger[0] <= 485:
                    colorIndex = 2
                elif 505 <= fore_finger[0] <= 600:
                    colorIndex = 3
            else:
                add_point(colorIndex, fore_finger)
        else:
            add_new_points()

        draw_lines(frame, paintWindow)
        cv2.imshow("Output", frame)
        cv2.imshow("Paint", paintWindow)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
