import cv2
import os

klasor = "kamera_kalibrasyon"
os.makedirs(klasor, exist_ok=True)

cap = cv2.VideoCapture(0)
sayac = 0

print("Fotoğraf çekmek için 's', cikmak için 'q' tuşuna basin.")

while True:
    ret, frame = cap.read()
    if not ret:
        print("Kameradan görüntü alinamadi!")
        break

    ekran = frame.copy()
    cv2.putText(ekran, f"Cekilen Foto: {sayac} | Kaydet: 's' | Cikis: 'q'",
                (15, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

    cv2.imshow("1 - Kalibrasyon Foto Cekimi", ekran)
    tus = cv2.waitKey(1) & 0xFF

    if tus == ord('s'):
        dosya_adi = os.path.join(klasor, f"foto_{sayac+1}.jpg")
        cv2.imwrite(dosya_adi, frame)
        sayac += 1
        print(f"Kaydedildi: {dosya_adi}")

    elif tus == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()