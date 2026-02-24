import cv2
import os

detector = cv2.QRCodeDetector()

for file in os.listdir("."):
    if file.endswith((".jpg", ".png", ".webp")):
        print(f"\nScanning: {file}")

        img = cv2.imread(file)
        data, bbox, _ = detector.detectAndDecode(img)

        if bbox is not None:
            bbox = bbox.astype(int)
            for i in range(len(bbox[0])):
                cv2.line(img, tuple(bbox[0][i]),
                         tuple(bbox[0][(i+1) % len(bbox[0])]),
                         (0, 255, 0), 2)

        if data:
            print("Detected:", data)

        cv2.imshow("Result", img)
        cv2.waitKey(0)

cv2.destroyAllWindows()