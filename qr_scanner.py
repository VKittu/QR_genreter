import cv2

def scan_qr():
    cap = cv2.VideoCapture(0)
    detector = cv2.QRCodeDetector()

    print("📷 Scanning for QR Code... Press 'q' to quit.")
    while True:
        _, frame = cap.read()
        data, bbox, _ = detector.detectAndDecode(frame)

        if data:
            print(f"\n✅ QR Code Data: {data}")
            break

        cv2.imshow("QR Scanner", frame)
        if cv2.waitKey(1) == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    scan_qr()
