import cv2 #opencv kütüphanesi
import numpy as np #numpy kütüphanesi matematisel matris kütüphanesi


YOL = "resim/renk2.jpg" #resim yolu
resim = cv2.imread(YOL) #resmi okuma

if resim is None: #resim okunamadıysa
    print("Resim okunamadı. Lütfen dosya yolunu kontrol edin.")
    resim = np.zeros((300, 400, 3), dtype=np.uint8) #resim okunamadıysa siyah bir resim oluştur
    cv2.rectangle(resim, (50, 50), (350, 250), (0, 165, 255), -1) #siyah resmin üzerine yeşil bir dikdörtgen çiz
    cv2.circle(resim, (200, 150), 60, (0, 0, 255), -1) #siyah resmin üzerine mavi bir daire çiz

#resmin künyes
yukseklik, genislik, kanal = resim.shape #resmin boyutunu al
print("Resim boyutu:", resim.shape) #resmin boyutunu yazdır
print("Resim yüksekliği:", yukseklik)
print("Resim genişliği:", genislik)
print("Resim kanalları:", kanal) 

cv2.imshow("Orijinal Resim", resim) #resmi ekranda göster
cv2.waitKey(0) #tuşa basılmasını bekle
cv2.destroyAllWindows() #pencereleri kapat

