import cv2
import numpy as np

cap = cv2.VideoCapture(0)

# KIRMIZI BANT için iki ayrı HSV aralığı (0-10 ve 170-179 uçları)
alt_kirmizi_1 = np.array([0, 120, 80])
ust_kirmizi_1 = np.array([10, 255, 255])

alt_kirmizi_2 = np.array([170, 120, 80])
ust_kirmizi_2 = np.array([179, 255, 255])

# BONUS: Işık değişimlerine karşı parlaklık (V) kanalını dengelemek için CLAHE tanımla
clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
cekirdek = np.ones((5, 5), np.uint8)

print("Kırmızı şerit takibi başlatıldı. Çıkmak için 'q' tuşuna basın.")

while True:
    ret, frame = cap.read()
    if not ret:
        break
    frame = cv2.flip(frame, 1)
    yukseklik, genislik, _ = frame.shape
    ekran_orta_x = genislik // 2

    #BGR'den HSV renk uzayına geç
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    #BONUS: Sadece parlaklık kanalına CLAHE uygula
    h, s, v = cv2.split(hsv)
    v_dengeli = clahe.apply(v)
    hsv_dengeli = cv2.merge([h, s, v_dengeli])

    #Kırmızı rengin iki ucunu ayrı ayrı hesapla
    maske1 = cv2.inRange(hsv_dengeli, alt_kirmizi_1, ust_kirmizi_1)
    maske2 = cv2.inRange(hsv_dengeli, alt_kirmizi_2, ust_kirmizi_2)
    maske = cv2.bitwise_or(maske1, maske2)

    # Küçük gürültüleri temizle
    maske = cv2.morphologyEx(maske, cv2.MORPH_OPEN, cekirdek)
    maske = cv2.morphologyEx(maske, cv2.MORPH_CLOSE, cekirdek)

    # Ekranın tam ortasına dikey referans çizgisi çiz
    cv2.line(frame, (ekran_orta_x, 0), (ekran_orta_x, yukseklik), (255, 255, 255), 1)

    # 4. Maskelenen bandın ağırlık merkezini bul
    M = cv2.moments(maske)
    if M["m00"] > 500:  # Yeterli büyüklükte bant algılandıysa
        merkez_x = int(M["m10"] / M["m00"])
        merkez_y = int(M["m01"] / M["m00"])

        # Ekran merkezine göre piksel sapması
        sapma = merkez_x - ekran_orta_x
        yon = "SAG" if sapma > 0 else ("SOL" if sapma < 0 else "MERKEZ")

        # Kırmızı bant üzerinde net görünmesi için merkezi yeşil, oku mavi çiz
        cv2.circle(frame, (merkez_x, merkez_y), 7, (0, 255, 0), -1)
        cv2.arrowedLine(frame, (ekran_orta_x, merkez_y), (merkez_x, merkez_y),
                        (255, 0, 0), 3, tipLength=0.25)

        cv2.putText(frame, f"Sapma: {sapma:+d} px ({yon})", (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
    else:
        cv2.putText(frame, "Serit bulunamadi!", (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)

    cv2.imshow("4 - Kirmizi Serit Takibi", frame)
    cv2.imshow("Maske (Siyah-Beyaz)", maske)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()