import cv2
import numpy as np
import glob

# Satranç tahtasındaki iç köşe sayısı(boyutları 8x8)
SATRANC_BOYUTU = (7, 7)

# Gerçek dünyadaki 3B köşe koordinatlarını hazırlar
objp = np.zeros((SATRANC_BOYUTU[0] * SATRANC_BOYUTU[1], 3), np.float32)
objp[:, :2] = np.mgrid[0:SATRANC_BOYUTU[0], 0:SATRANC_BOYUTU[1]].T.reshape(-1, 2)

objpoints = []  # 3B gerçek dünya noktaları
imgpoints = []  # 2B görüntü piksel noktaları

fotograflar = glob.glob("kamera_kalibrasyon/*.jpg")#dosyaları bulup listeye koyar
print(f"Toplam {len(fotograflar)} fotoğraf bulundu. İşleniyor...")

basarili_foto = 0
gri_boyut = None

for dosya in fotograflar:
    img = cv2.imread(dosya)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    gri_boyut = gray.shape[::-1]

    
    ret, corners = cv2.findChessboardCorners(gray, SATRANC_BOYUTU, None)

    if ret:
        basarili_foto += 1
        objpoints.append(objp)

        # Köşe konumlarını alt-piksel hassasiyetinde iyileştir
        kriter = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 0.001)
        corners2 = cv2.cornerSubPix(gray, corners, (11, 11), (-1, -1), kriter)
        imgpoints.append(corners2)
    else:
        print(f"Köşeler bulunamadı (atlanıyor): {dosya}")

if basarili_foto < 5:
    print("Yeterli geçerli fotoğraf bulunamadı! SATRANC_BOYUTU değerini kontrol edip tekrar çekim yapın.")
else:
    # Kamera kalibrasyonunu hesapla
    ret, mtx, dist, rvecs, tvecs = cv2.calibrateCamera(
        objpoints, imgpoints, gri_boyut, None, None
    )

    # Sonuçları dosyaya kaydet
    np.savez("kalibrasyon.npz", mtx=mtx, dist=dist)
    print(f"\nBaşarılı! {basarili_foto} fotoğraf ile kalibrasyon tamamlandı.")
    print("Veriler 'kalibrasyon.npz' dosyasına kaydedildi.")