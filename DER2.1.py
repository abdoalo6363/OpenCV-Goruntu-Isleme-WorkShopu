import cv2
import numpy as np


def resim_alma():
    YOL = "resim/renk2.jpg"  # resim yolu
    resim = cv2.imread(YOL)  # resmi okuma

    if resim is None:  # resim okunamadıysa
        print("Resim okunamadı. Lütfen dosya yolunu kontrol edin.")
        resim = np.zeros((300, 400, 3), dtype=np.uint8)
        cv2.rectangle(resim, (50, 50), (350, 250), (0, 165, 255), -1)
        cv2.circle(resim, (200, 150), 60, (0, 0, 255), -1)

    # resmin künyesi
    yukseklik, genislik, kanal = resim.shape #resmin boyutunu al
    print("Resim boyutu:", resim.shape) #resmin boyutunu yazdır
    print("Resim yüksekliği:", yukseklik)
    print("Resim genişliği:", genislik)
    print("Resim kanalları:", kanal) 

    cv2.imshow("Orijinal Resim", resim) #resmi ekranda göster
    cv2.waitKey(0) #tuşa basılmasını bekle
    cv2.destroyAllWindows() #pencereleri kapat  






def kamera_acma():
    print("Kamera açılıyor...")
    kamera = cv2.VideoCapture(0) #kamerayı aç
    if not kamera.isOpened(): #kamera açılmadıysa
        print("Kamera açılamadı. Lütfen kamerayı kontrol edin.")
        return

    while True:
        ok, kare = kamera.read() #kameradan kare oku
        if not ok: #kameradan kare okunamadıysa
            break
        kare = cv2.resize(kare, (640, 480)) #kameradan okunan kareyi yeniden boyutlandır
        kare = cv2.flip(kare, 1) #kameradan okunan kareyi yatay olarak çevir
        cv2.imshow("Kamera çalışıyor", kare) #kameradan okunan kareyi ekranda göster
        if cv2.waitKey(1) & 0xFF == ord('q'): #q tuşuna basılınca döngüden çık
            break
    kamera.release() #kamerayı kapat
    cv2.destroyAllWindows() #pencereleri kapat

        




if __name__ == "__main__":
    print ("görüntü işleme workshop")
    resim_alma()
    kamera_acma()