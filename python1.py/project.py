import cv2

cap = cv2.VideoCapture(0)  # 0 = default camera

while True:
    ret, frame = cap.read()

    if not ret:
        print("Camera open nahi hua")
        break

    cv2.imshow("Camera", frame)

    # q dabane par camera band
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
