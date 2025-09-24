import numpy as np
import cv2

colors = [(0, 0, 255), (0, 255, 0), (255, 0, 0), (0, 255, 255)]

def create_paint_window():
    return 255 * np.ones((471, 636, 3), dtype=np.uint8)

def draw_buttons(frame, selected_color_index=None):
    # Clear button
    cv2.rectangle(frame, (40, 1), (140, 65), (0, 0, 0), -1)
    cv2.putText(frame, "CLEAR", (50, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)

    # Color buttons
    positions = [(160, 1, 255, 65),
                 (275, 1, 370, 65),
                 (390, 1, 485, 65),
                 (505, 1, 600, 65)]

    for i, (x1, y1, x2, y2) in enumerate(positions):
        cv2.rectangle(frame, (x1, y1), (x2, y2), colors[i], -1)

        # Highlight selected color
        if selected_color_index == i:
            cv2.rectangle(frame, (x1, y1), (x2, y2), (255, 255, 255), 3)
