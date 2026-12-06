import cv2
import pupil_apriltags as apriltag
import numpy as np

cam = cv2.VideoCapture(1)

if not cam.isOpened():
    print("Camera not opened at index 1, trying index 0...")
    cam = cv2.VideoCapture(0)

if not cam.isOpened():
    print("No camera available")
    exit()

print("Camera opened successfully")

finder = apriltag.Detector(families="tag36h11")

while True:
    got, frame = cam.read()
    if not got:
        print("Frame not read")
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    h, w = gray.shape
    fx = fy = w
    cx = w / 2
    cy = h / 2
    tag_size = 0.05

    tags = finder.detect(
        gray,
        estimate_tag_pose=True,
        camera_params=(fx, fy, cx, cy),
        tag_size=tag_size
    )

    for tag in tags:
        for i in range(4):
            p1 = tuple(int(x) for x in tag.corners[i])
            p2 = tuple(int(x) for x in tag.corners[(i+1) % 4])
            cv2.line(frame, p1, p2, (0, 255, 0), 2)

        cx_, cy_ = (int(x) for x in tag.center)
        cv2.circle(frame, (cx_, cy_), 5, (0, 0, 255), -1)

        t = tag.pose_t.flatten()
        R = tag.pose_R

        yaw = np.degrees(np.arctan2(R[1,0], R[0,0]))
        pitch = np.degrees(np.arctan2(-R[2,0], np.sqrt(R[2,1]**2 + R[2,2]**2)))
        roll = np.degrees(np.arctan2(R[2,1], R[2,2]))
        dist = float(np.linalg.norm(t))

        cv2.putText(frame, f"ID {tag.tag_id}", (cx_+10, cy_-20),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 50, 0), 2)
        cv2.putText(frame, f"x:{t[0]:.2f} y:{t[1]:.2f} z:{t[2]:.2f}", (cx_+10, cy_),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 0), 2)
        cv2.putText(frame, f"yaw:{yaw:.1f} pitch:{pitch:.1f} roll:{roll:.1f}", (cx_+10, cy_+20),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
        cv2.putText(frame, f"dist:{dist:.2f} m", (cx_+10, cy_+40),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (200, 0, 200), 2)

    cv2.imshow("tag view", frame)

    if cv2.waitKey(1) == 27 or cv2.getWindowProperty("tag view", cv2.WND_PROP_VISIBLE) < 1:
        break

cam.release()
cv2.destroyAllWindows()