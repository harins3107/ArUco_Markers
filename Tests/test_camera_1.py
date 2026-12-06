import cv2

cam = cv2.VideoCapture(1)

if not cam.isOpened():
    print("Could not open Camera 1")
    exit()

print("Camera opened successfully!")

for i in range(10):
    ret, frame = cam.read()

    print("Frame", i, "| ret =", ret)

    if ret:
        print("Frame size:", frame.shape)
        cv2.imshow("Phone Camera", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

cam.release()
cv2.destroyAllWindows()