import cv2

colors = [(0, 0, 255),   # Red
          (0, 255, 0),   # Green
          (255, 0, 0),   # Blue
          (0, 255, 255)] # Yellow

points = [[] for _ in colors]  # Store strokes per color

def add_point(colorIndex, point):
    points[colorIndex].append(point)

def add_new_points():
    for p in points:
        p.append((-1, -1))

def reset_canvas(paintWindow):
    global points
    paintWindow[:] = 255
    points = [[] for _ in colors]

def draw_lines(frame, paintWindow, thickness=2):
    for i, pts in enumerate(points):
        for j in range(1, len(pts)):
            if pts[j - 1] == (-1, -1) or pts[j] == (-1, -1):
                continue
            cv2.line(paintWindow, pts[j - 1], pts[j], colors[i], thickness)
            cv2.line(frame, pts[j - 1], pts[j], colors[i], thickness)
