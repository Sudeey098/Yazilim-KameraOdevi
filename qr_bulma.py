import cv2
import numpy as np

#Kalibrasyon verilerini yükle
veri = np.load("kalibrasyon.npz")
mtx = veri["mtx"]
dist = veri["dist"]
print(mtx)

QR_KENAR_CM = 6.5
yarim = QR_KENAR_CM / 2.0

#QR kodun merkezini (0,0,0) kabul eden 3B köşe koordinatları (Sol-Üst, Sağ-Üst, Sağ-Alt, Sol-Alt)
obj_points = np.array([
    [-yarim, -yarim, 0],
    [ yarim, -yarim, 0],
    [ yarim,  yarim, 0],
    [-yarim,  yarim, 0]
], dtype=np.float32)

detector = cv2.QRCodeDetector()
cap = cv2.VideoCapture(0)

print("QR tespit başlatildi. Cikmak için 'q' tuşuna basin.")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # QR kodu tespit et ve oku
    retval, decoded_info, points, _ = detector.detectAndDecodeMulti(frame)

    if points is not None:
        for info, pts in zip(decoded_info, points):
            # QR etrafına yeşil çerçeve çiz
            koseler = pts.astype(int)
            cv2.polylines(frame, [koseler], isClosed=True, color=(0, 255, 0), thickness=3)

            # solvePnP ile 3B konum ve dönme vektörlerini hesapla
            img_points = pts.astype(np.float32)
            basari, rvec, tvec = cv2.solvePnP(obj_points, img_points, mtx, dist)

            if basari:
                # Kameraya olan mesafe
                mesafe_cm = float(np.linalg.norm(tvec))

                # Dönme vektörünü rotasyon matrisine çevirip yatay açıyı (derece) bul
                R, _ = cv2.Rodrigues(rvec)
                aci_derece = float(np.degrees(np.arctan2(R[0, 2], abs(R[2, 2]))))

                icerik = info if info else "QR Algilandi"
                x_sol, y_ust = koseler[0]

                cv2.putText(frame, f"Icerik: {icerik}", (x_sol, max(25, y_ust - 45)),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.65, (255, 255, 0), 2)
                cv2.putText(frame, f"Mesafe: {mesafe_cm:.1f} cm | Aci: {aci_derece:.1f} deg",
                            (x_sol, max(50, y_ust - 15)),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.65, (0, 255, 0), 2)

    cv2.imshow("3 - QR Kod Mesafe ve Aci", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()