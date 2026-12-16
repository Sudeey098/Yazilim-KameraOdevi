# Teknofest Kamera ve Görüntü İşleme Ödevi

Bu projede kamera kalibrasyonu, QR kod algılama, mesafe/açı ölçümü ve renk tabanlı şerit takibi adımlarını Python ve OpenCV kullanarak tamamladım.

## Proje Yapısı ve Dosyalar

* **`kamera_kalibrasyon/`**: Kalibrasyon için çekilen 8x8 satranç tahtası fotoğraflarının bulunduğu klasör.

* **`goruntu.py`**: Kalibrasyon fotoğraflarını çeken ve kamera kalibrasyon matrislerini (`mtx`, `dist`) hesaplayıp `kalibrasyon.npz` dosyasına kaydeden betik.

* **`kalibrasyon.npz`**: Hesaplanan kamera matrisi ve mercek bozulma katsayılarını tutan veri dosyası.

* **`qr_bulma.py`**: Kameradan canlı görüntü alarak QR kodu tespit eden ve içeriğini okuyan betik.

* **`uzaklık.py`**: `kalibrasyon.npz` verilerini ve `solvePnP` yöntemini kullanarak kameraya gösterilen QR kodun uzaklığını (cm) ve açısını hesaplar.

* **`serittakip.py`**: Görüntünün alt kısmındaki kırmızı şeridi HSV renk uzayında filtreler, ağırlık merkezini bularak `SOLA DON`, `SAGA DON` veya `DUZ GIT` komutu üretir.

## Kurulum ve Çalıştırma

Gerekli kütüphaneler:

```bash
pip install opencv-python numpy
```

Kodları çalıştırmak için:

```bash
python goruntu.py
python qr_bulma.py
python uzaklık.py
python serittakip.py
```

## QR Kod Mesafe Ölçüm Sonuçları

Kalibrasyon sonrasında `uzaklık.py` ile yaptığım 3 farklı mesafe testinin sonuçları:

| Ölçüm | Kamera Ölçümü (cm) | Gerçek Mesafe (cm) | Fark (cm) |
| :--- | :--- | :--- | :--- |
| **Ölçüm 1** | 16.4 | 15.5 | 0.9 |
| **Ölçüm 2** | 12.8 | 10.2 | 2.6 |
| **Ölçüm 3** | 11.3 | 10.8 | 0.5 |

### Kısa Notlar

* 1. ve 3. ölçümlerde gerçek mesafeye oldukça yakın (1 cm altında farkla) sonuçlar aldım. 2. ölçümdeki 2.6 cm'lik farkın QR kodun kameraya hafif eğik tutulmasından kaynaklandığını gözlemledim.

* Laptop kamerası görüntüyü ayna gibi ters çevirdiği için `serittakip.py` dosyasında yönlerin doğru çıkması adına `cv2.flip(frame, 1)` kullandım.