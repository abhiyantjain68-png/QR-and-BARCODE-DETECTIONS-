import cv2

cap = cv2.VideoCapture(0)

# QR detector
qr = cv2.QRCodeDetector()

# Barcode detector (OpenCV 4.7+)
barcode_detector = cv2.barcode_BarcodeDetector()

print("Press Q to quit")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # ======================
    # QR DETECTION
    # ======================
    data, bbox, _ = qr.detectAndDecode(frame)
    if bbox is not None:
        bbox = bbox.astype(int)
        for i in range(len(bbox[0])):
            cv2.line(frame,
                     tuple(bbox[0][i]),
                     tuple(bbox[0][(i+1) % len(bbox[0])]),
                     (0, 255, 0), 3)

        if data:
            cv2.putText(frame, f"QR: {data}",
                        (20, 40),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.8, (0, 255, 0), 2)

    # ======================
    # BARCODE DETECTION
    # ======================
    ok, decoded_info, decoded_type, points = barcode_detector.detectAndDecode(frame)

    if ok:
        for i in range(len(decoded_info)):
            pts = points[i].astype(int)

            for j in range(len(pts)):
                cv2.line(frame,
                         tuple(pts[j]),
                         tuple(pts[(j+1) % len(pts)]),
                         (255, 0, 0), 2)

            if decoded_info[i] != "":
                cv2.putText(frame,
                            f"BARCODE: {decoded_info[i]}",
                            (pts[0][0], pts[0][1]-10),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            0.7, (255, 0, 0), 2)

    cv2.imshow("QR + Barcode Scanner", frame)

    if cv2.waitKey(1) == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()