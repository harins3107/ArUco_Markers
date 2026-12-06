import cv2

for i in range(6):
    cap = cv2.VideoCapture(i)

    if cap.isOpened():
        success, frame = cap.read()

        if success:
            print(f"Camera {i}: WORKING - {frame.shape}")
        else:
            print(f"Camera {i}: opens, but no frame")

        cap.release()
    else:
        print(f"Camera {i}: not available")