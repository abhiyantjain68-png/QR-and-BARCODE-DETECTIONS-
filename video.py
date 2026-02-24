import cv2

cap = cv2.VideoCapture(0)
detector = cv2.QRCodeDetector()

while True:
    success, img = cap.read()
    if not success:
        break

    data, bbox, _ = detector.detectAndDecode(img)

    if bbox is not None:
        bbox = bbox.astype(int)
        for i in range(len(bbox[0])):
            cv2.line(img, tuple(bbox[0][i]),
                     tuple(bbox[0][(i+1) % len(bbox[0])]),
                     (0, 255, 0), 3)

        if data:
            cv2.putText(img, data, (50, 50),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        1, (0, 255, 0), 2)
            print("QR:", data)

    cv2.imshow("QR Scanner", img)

    if cv2.waitKey(1) == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()