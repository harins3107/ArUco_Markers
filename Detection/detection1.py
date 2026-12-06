import cv2
import pupil_apriltags as apriltag
import numpy as np

# --------------------------------------------------
# 1. Open phone camera
# --------------------------------------------------

cam = cv2.VideoCapture(1)

if not cam.isOpened():
    print("Could not open phone camera at index 1.")
    exit()

print("Phone camera opened successfully!")

# --------------------------------------------------
# 2. Create AprilTag detector
# --------------------------------------------------

finder = apriltag.Detector(families="tag36h11")

# --------------------------------------------------
# 3. Camera loop
# --------------------------------------------------

while True:

    got, frame = cam.read()

    if not got:
        print("Could not read frame from camera.")
        break

    # Convert camera image to grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Image dimensions
    h, w = gray.shape

    # Temporary camera parameters
    # These are approximate and will later be replaced
    # with proper camera calibration values.
    fx = w
    fy = w
    cx = w / 2
    cy = h / 2

    # Physical size of the AprilTag
    # 0.05 m = 5 cm
    tag_size = 0.05

    # --------------------------------------------------
    # 4. Detect AprilTags
    # --------------------------------------------------

    tags = finder.detect(
        gray,
        estimate_tag_pose=True,
        camera_params=(fx, fy, cx, cy),
        tag_size=tag_size
    )

    # --------------------------------------------------
    # 5. Process every detected tag
    # --------------------------------------------------

    for tag in tags:

        # Draw the four corners
        for i in range(4):

            p1 = tuple(int(x) for x in tag.corners[i])
            p2 = tuple(int(x) for x in tag.corners[(i + 1) % 4])

            cv2.line(
                frame,
                p1,
                p2,
                (0, 255, 0),
                2
            )

        # Tag center
        tag_cx, tag_cy = (
            int(x) for x in tag.center
        )

        cv2.circle(
            frame,
            (tag_cx, tag_cy),
            5,
            (0, 0, 255),
            -1
        )

        # --------------------------------------------------
        # 6. Get position of tag relative to camera
        # --------------------------------------------------

        t = tag.pose_t.flatten()

        x = t[0]
        y = t[1]
        z = t[2]

        # --------------------------------------------------
        # 7. Get orientation of tag
        # --------------------------------------------------

        R = tag.pose_R

        yaw = np.degrees(
            np.arctan2(
                R[1, 0],
                R[0, 0]
            )
        )

        pitch = np.degrees(
            np.arctan2(
                -R[2, 0],
                np.sqrt(
                    R[2, 1] ** 2 +
                    R[2, 2] ** 2
                )
            )
        )

        roll = np.degrees(
            np.arctan2(
                R[2, 1],
                R[2, 2]
            )
        )

        # --------------------------------------------------
        # 8. Display ID
        # --------------------------------------------------

        cv2.putText(
            frame,
            f"ID: {tag.tag_id}",
            (tag_cx + 10, tag_cy - 30),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (255, 0, 0),
            2
        )

        # --------------------------------------------------
        # 9. Display position
        # --------------------------------------------------

        cv2.putText(
            frame,
            f"x: {x:.2f}  y: {y:.2f}  z: {z:.2f}",
            (tag_cx + 10, tag_cy),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (255, 255, 0),
            2
        )

        # --------------------------------------------------
        # 10. Display orientation
        # --------------------------------------------------

        cv2.putText(
            frame,
            f"yaw: {yaw:.1f}  pitch: {pitch:.1f}  roll: {roll:.1f}",
            (tag_cx + 10, tag_cy + 30),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (0, 255, 255),
            2
        )

    # --------------------------------------------------
    # 11. Show camera view
    # --------------------------------------------------

    cv2.imshow("AprilTag Detection", frame)

    # Press ESC to exit
    key = cv2.waitKey(1) & 0xFF

    if key == 27:
        break

# --------------------------------------------------
# 12. Clean up
# --------------------------------------------------

cam.release()
cv2.destroyAllWindows()