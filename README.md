# OpenCV-Goruntu-Isleme-WorkShopu
Merhaba, 28.10.2026 tarihi itibarıyla değerli hocamız Sayın Ali Çetinkaya'nın eğitmenliğinde bu workshopa başlamış bulunmaktayım.

# 1.DERS
İlk dersimizde; görüntü işlemenin günlük hayatımızın hangi alanlarında kullanıldığını, bu teknolojiyle ne tür projeler geliştirebileceğimizi ve ileride kariyerimize nasıl katkı sağlayacağını ele aldık. Ardından geliştirme ortamımız olan VS Code’un kurulumunu tamamladık ve Python’da hangi kütüphaneleri neden kullanacağımızı detaylıca inceledik.

<img width="785" height="919" alt="image" src="https://github.com/user-attachments/assets/a77b8917-fc90-451b-9cd5-92be64b20ddb" />

# 2.DERS
Bu derste OpenCV ve NumPy kullanarak görüntü işlemenin temellerine geçiş yaptık. İlk olarak bir görseli okumayı, yükseklik, genişlik ve kanal sayısı gibi temel boyut bilgilerine ulaşmayı, görsel bulunamadığında ise NumPy matrisleriyle sıfırdan bir görüntü oluşturup üzerine geometrik şekiller çizmeyi öğrendik. Ardından kodlarımızı fonksiyonlara ayırarak kameradan anlık görüntü almayı, alınan kareleri yeniden boyutlandırmayı ve yatay çevirmeyi uygulamalı olarak gördük.

<img width="642" height="488" alt="image" src="https://github.com/user-attachments/assets/a35cd351-aa9d-485e-a347-9a2b879d1b11" />


# 3.DERS
Bu derste görüntü işlemede bölge bazlı çalışma, döndürme ve yakınlaştırma konularına odaklandık. Görsel okuma ve boyutlandırmanın ardından ROI (ilgi alanı) seçmeyi, yalnızca seçilen bölgeye Gauss bulanıklaştırma uygulamayı, görseli merkez etrafında 30 derece döndürmeyi ve özel bir fonksiyonla 2x dijital zoom yapmayı öğrendik; tüm bu adımları hstack ve vstack ile tek bir karşılaştırma panelinde birleştirdik.

<img width="969" height="754" alt="image" src="https://github.com/user-attachments/assets/042fff24-d60b-4591-a2f1-001e2ae31868" />

# 4.DERS
Bu derste görseller üzerinde toplama ve çıkarma mantığını, canlı görüntüye filigran eklemeyi ve anlık kareleri kaydetmeyi öğrendik. Kamera ya da video üzerinden gelen görüntülerde filigranın saydamlığını ve parlaklığı klavye tuşlarıyla anlık olarak ayarlayıp beğendiğimiz kareleri kolayca bilgisayara kaydedebildik.

<img width="658" height="686" alt="image" src="https://github.com/user-attachments/assets/f07ddd7c-a530-4356-b7c8-955dd0259f42" />

# 5.DERS
Bu derste görüntüye kenar belirginleştirme efekti ekleyip işlenen canlı görüntüyü video dosyasına kaydetmeyi öğrendik. Kamera ya da video kaynağından gelen karelerdeki kenarları ortaya çıkarıp renkli bir vurguyla orijinal görüntüye ekledik, üzerine kayıt göstergesi koyduk ve belirlenen süre boyunca (ya da istediğimiz an durdurarak) ortaya çıkan görüntüyü yeni bir video olarak kaydettik.

<img width="694" height="521" alt="image" src="https://github.com/user-attachments/assets/58f0e85e-6125-4ae0-b04e-9facfe5b40f1" />

# 6.DERS

Bu derste görüntü işlemede histogram analizi ve pozlama teşhisi konusuna giriş yaptık. Bir görüntünün ortalama parlaklık ve standart sapma değerlerini hesaplayarak karanlık, parlak, düşük kontrastlı ve iyi pozlanmış durumları otomatik olarak sınıflandırmayı öğrendik. Farklı ışık koşullarında ürettiğimiz örnek görsellerin histogram grafiklerini çizip üstte görüntü, altta histogram olacak şekilde tek bir karşılaştırma panelinde birleştirdik.

<img width="1031" height="668" alt="image" src="https://github.com/user-attachments/assets/265ab7d0-7314-4ad2-8b2c-cba8e55eb6de" />

# 7.DERS

Bu derste kontrast iyileştirme yöntemleri olan histogram germe, histogram eşitleme ve CLAHE algoritmalarını deneylerle karşılaştırdık. Düzgün ışık ve dengesiz ışık altındaki sahnelerde yalnızca global standart sapmaya değil yerel kontrast ölçümüne de bakarak CLAHE yönteminin her iki bölgedeki detayları nasıl koruduğunu inceledik. Ayrıca renkli görüntülerde BGR kanallarını ayrı ayrı eşitlemenin renkleri bozduğunu, doğru yaklaşımın görüntüyü LAB renk uzayına çevirip yalnızca parlaklık (L) kanalına CLAHE uygulamak olduğunu uygulamalı olarak gördük.

<img width="1028" height="692" alt="image" src="https://github.com/user-attachments/assets/7ecc5538-de41-4693-914e-4299896162d4" />
<img width="1034" height="631" alt="image" src="https://github.com/user-attachments/assets/df55e650-cb5f-4bd6-aab2-fa59a8a806b4" />
<img width="969" height="657" alt="image" src="https://github.com/user-attachments/assets/2af310de-47d6-438b-b680-24ab413265f8" />

# 8.DERS

Bu derste bir önceki derslerde öğrendiğimiz histogram analizi ve kontrast iyileştirme yöntemlerini canlı kamera ve video akışı üzerine taşıdık. Klavye tuşlarıyla anlık olarak orijinal, germe, eşitleme ve CLAHE kipleri arasında geçiş yaparak görüntüdeki değişimi gerçek zamanlı gözlemledik. Her karede ortalama parlaklık, kontrast değeri ve pozlama teşhisini ekrana yazdırıp canlı histogram grafiğini görüntünün yanında eşzamanlı olarak gösterdik.

<img width="843" height="655" alt="image" src="https://github.com/user-attachments/assets/aa4266f4-8392-4fc0-875c-41bf99eadec2" />

# 9.DERS

Bu derste görüntülerdeki gürültü türlerini ve bu gürültüleri temizlemek için kullanılan temel yumuşatma filtrelerini inceledik. Yapay olarak Gaussian (sensör kumlanması) ve tuz-biber (bozuk piksel) gürültüsü eklediğimiz görseller üzerinde ortalama, Gauss ve medyan filtrelerini yarıştırıp sonuçları PSNR kalite ölçütüyle karşılaştırdık. Gaussian gürültüde Gauss filtresinin daha doğal sonuçlar verdiğini, tuz-biber gürültüsünde ise medyan filtresinin siyah-beyaz noktaları komşulara yaymadan temizleyerek açık ara öne çıktığını gördük.

<img width="1410" height="912" alt="image" src="https://github.com/user-attachments/assets/a99afb08-5e08-4382-b4ae-dc9cf3902ff5" />
<img width="1413" height="892" alt="image" src="https://github.com/user-attachments/assets/1932adc6-8e63-4a35-b0f9-678340f003b2" />

# 10.DERS

Bu derste gürültü temizleme filtrelerini canlı görüntü akışında test ederek hız, keskinlik ve detay kaybı dengesini inceledik. Klavyeden ortalama, Gauss, medyan ve kenar koruyan bilateral filtreler arasında geçiş yapıp çekirdek boyutunu anlık olarak değiştirebildik. Laplacian varyansı ile keskinlik değerini ve FPS performansını takip ederken, orijinal görüntüyle filtrelenmiş görüntü arasındaki farkı üçüncü bir panelde göstererek hangi filtrenin kenar detaylarını koruduğunu net biçimde gözlemledik.

<img width="1362" height="850" alt="image" src="https://github.com/user-attachments/assets/594468a2-fcdd-4d96-85f7-9c0a89eeb766" />

# 11.DERS

Bu derste görüntü işlemede kenar tespiti konusuna odaklanarak Sobel ve Canny yöntemlerini ayrıntılı biçimde inceledik. Canny algoritmasından önce Gauss bulanıklaştırma uygulamanın gürültü kaynaklı sahte kenarları nasıl azalttığını piksel sayılarıyla karşılaştırdık; ardından Sobel X ve Sobel Y yönlü türevleriyle yatay-dikey kenarları ve gradyan büyüklüğünü hesapladık. Son olarak farklı alt ve üst eşik değerlerinin Canny çıktısına etkisini tek panelde kıyaslayarak zayıf ve güçlü kenarların nasıl ayrıştığını gözlemledik.

<img width="1622" height="874" alt="image" src="https://github.com/user-attachments/assets/44154576-a511-4002-be7b-3e1c85ca89b7" />
<img width="1625" height="824" alt="image" src="https://github.com/user-attachments/assets/f5f53576-f807-43a0-9cfd-5a0b086d298a" />
<img width="1614" height="828" alt="image" src="https://github.com/user-attachments/assets/e95d5758-c229-40b2-977a-d14e6c9a82e8" />

# 12.DERS

Bu derste gri tonlamalı görüntüleri ikili (siyah-beyaz) maskeye dönüştüren eşikleme yöntemlerini canlı kamera görüntüsü üzerinde karşılaştırdık. Aynı sahnede sabit eşikleme, otomatik eşik seçen Otsu yöntemi ve bölgesel ışık değişimlerine uyum sağlayan adaptif eşikleme (Gaussian ve Mean) çıktılarını dörtlü panelde eşzamanlı olarak inceledik. Klavye tuşlarıyla sabit eşik, blok boyutu ve C sabiti parametrelerini anlık değiştirerek özellikle gölgeli veya yandan ışık alan yüzeylerde adaptif eşiklemenin üstünlüğünü gözlemledik.

<img width="832" height="966" alt="image" src="https://github.com/user-attachments/assets/85579f1b-1e10-466c-8de5-8682547004b4" />

# 13.DERS

Bu derste ikili maskelerdeki gürültü, delik ve kopuklukları temizlemek için kullanılan morfolojik işlemleri uygulamalı olarak öğrendik. Dışında lekeler, içinde delikler ve ortasında çatlak bulunan sorunlu bir maske üzerinde aşınma (erode), genişleme (dilate), açma ve kapama işlemlerinin etkilerini parça ve delik sayımlarıyla analiz ettik. Açma işleminin dış gürültüleri temizlediğini, kapama işleminin ise iç boşlukları doldurduğunu görerek iki adımı art arda uygulayan standart maske temizleme reçetesini oluşturduk.

<img width="1182" height="930" alt="image" src="https://github.com/user-attachments/assets/93c48e94-ed4e-4a81-9b21-05888a00832b" />

# 14.DERS

Bu derste HSV renk uzayında nesne maskeleme işlemini morfolojik temizleme ile birleştirerek canlı bir renk takip uygulaması geliştirdik. Kaydırıcı (trackbar) penceresiyle H, S, V aralıklarını ve çekirdek boyutunu anlık olarak ayarlamayı, kırmızı gibi 0-179 sınırına denk gelen renklerde çift aralık birleştirmeyi ve ekran ortasındaki cismin rengini tek tuşla otomatik öğrenmeyi uyguladık. Ham maske ile morfoloji uygulanmış maskeyi parça ve delik sayılarıyla yan yana gösterip temizlenen maskeyi orijinal görüntüye aktardık.

<img width="1415" height="930" alt="image" src="https://github.com/user-attachments/assets/d160e0c6-2e3b-4f51-a968-b46f7cd003a0" />

# 15.DERS

Bu derste temizlenmiş maskeler üzerinden nesneleri algılama, sınırlayıcı kutu (bounding box) çizme ve ağırlık merkezi (centroid) hesaplama adımlarını öğrendik. Kontur bulma işleminden sonra farklı alan eşiklerini test ederek küçük gürültü lekelerini elemede alan filtresinin ne kadar kritik olduğunu gördük. Kabul edilen her nesneyi alanına göre sıralayıp etrafına sınırlayıcı kutu, en-boy oranı etiketi ve görüntü momentleriyle hesaplanan ağırlık merkezi işaretçisini ekleyerek maskeyle yan yana görselleştirdik.

<img width="1069" height="471" alt="image" src="https://github.com/user-attachments/assets/835d884c-2058-40fb-8f88-9fb596059fd8" />

# 16.DERS

Bu derste tekil karelerdeki nesne tespitini bir adım ileri taşıyarak kareler arası çoklu nesne takibi (tracking) ve çizgi sayacı geliştirdik. Öklid mesafesi tabanlı bir merkez izleyici yazarak hareketli nesnelere sabit kimlik (ID) atamayı, kısa süreli kayıplarda sabır parametresiyle takibi korumayı ve nesnelerin arkasına yörünge izi çizmeyi öğrendik. Ek olarak sanal bir sayım çizgisi tanımlayarak bu çizgiyi aşağı ve yukarı yönde geçen nesneleri yönlerine göre tekil olarak sayan bir sayaç sınıfı oluşturduk.

<img width="687" height="789" alt="image" src="https://github.com/user-attachments/assets/ddf4d549-417c-45b2-a747-15226590b40b" />

# 17.DERS

Bu derste OpenCV görüntü işleme algoritmalarını kullanıcı dostu bir masaüstü uygulamasına dönüştürmek için CustomTkinter ve Pillow kullanarak kapsamlı bir arayüz iskeleti oluşturduk. Video yükleme, canlı kamera başlatma, oynat-duraklat, parlaklık, kontrast, eşik değeri ve kare hızı kontrollerini tek bir kontrol panelinde topladık. Ayrıca fare ile görüntü üzerine yeşil ve kırmızı poligon bölgeleri (ROI) çizip bu bölgelerdeki nesneleri saymayı, canlı analiz raporu tutmayı, ekran görüntüsü almayı ve işlenen akışı video olarak kaydetmeyi entegre ettik.

<img width="1361" height="865" alt="image" src="https://github.com/user-attachments/assets/4278cc87-76ee-4e71-bd5b-f1f281c70a5c" />

# 18.DERS

Bu derste KVKK kapsamında görüntülerdeki kişisel verileri korumaya yönelik yüz ve plaka maskeleme (anonimleştirme) uygulaması geliştirdik. Yüz tespiti için Haar Cascade sınıflandırıcısını, plaka adaylarını yakalamak için ise bilateral filtre, Canny kenar tespiti, morfolojik kapama ve en-boy oranı filtrelerini bir arada kullandık. Tespit edilen bölgeleri bulanıklaştırma, pikselleştirme (mozaik) ve düz kapatma yöntemleriyle gizleyerek uygulamayı canlı kamera, bilgisayardan seçilen görseller ve yöntem karşılaştırma modu olmak üzere üç farklı senaryoda çalıştırdık.

# 19.DERS

Bu derste deniz ve su üstü ortamlarında hedef tespiti yapabilen çok katmanlı bir algılama sistemi geliştirdik. LAB renk uzayında CLAHE ile ışık dengeleme, su rengini otomatik öğrenme, güneş parlamalarını baskılama ve ufuk çizgisinin üstünü maskeleme adımlarını uygulayarak renk tabanlı hedef maskesi çıkardık. Ayrıca MOG2 arka plan çıkarıcı ile hareket tabanlı maske üretip iki yöntemin kesişimini aldık; klavyeden renk, hareket ve kesişim kipleri arasında geçiş yaparak, ufuk çizgisini ayarlayarak ve birincil hedefi maskelerle yan yana inceleyerek en sağlam tespiti gözlemledik.

<img width="964" height="960" alt="image" src="https://github.com/user-attachments/assets/336322e4-b24d-48b9-9216-1a0c575e6609" />


# 20.DERS

Bu derste su üstü hedef tespitini çoklu nesne takibiyle birleştirip gerçek zamanlı bir otonom karar destek sistemine dönüştürdük. Tespit edilen birincil hedefin ekran merkezine göre sapmasından sola dön, sağa dön ve ileri git gibi yönlendirme komutları ürettik; kamera görüş açısı ve bilinen hedef boyu üzerinden yaklaşık mesafe ile hız (km/h) hesaplamalarını ekledik. Son olarak poligon tabanlı yasak bölge tanımlayıp ihlal anında görsel alarm üreten bir HUD arayüzü oluşturduk ve sistemin tüm komut, hız, mesafe ve ihlal verilerini telemetri kaydı olarak JSON dosyasına aktardık.

<img width="960" height="962" alt="image" src="https://github.com/user-attachments/assets/03362cae-529f-41af-b86d-ab61f8f7e940" />

# 21.DERS

Bu derste klasik görüntü işleme yöntemlerinden derin öğrenme tabanlı nesne tespitine geçerek YOLOv8 modelini uygulamalı olarak inceledik. Seçilen görseller üzerinde farklı güven eşiği (conf) değerlerinin yanlış alarm ve kaçırılan tespit dengesine etkisini dörtlü karşılaştırma panelinde analiz ettik; ayrıca yolov8n ve yolov8s modellerini çıkarım süresi ve FPS bakımından kıyasladık. Canlı kamera ve video akışında ise anlık güven eşiği ayarı yapıp yalnızca trafik sınıflarını ya da tüm sınıfları göstererek gerçek zamanlı tespit ve sınıf bazlı sayım gerçekleştirdik.

<img width="955" height="952" alt="image" src="https://github.com/user-attachments/assets/dd53dce5-ff29-4812-9674-25dd15ddd79a" />

# 22.DERS

Bu derste YOLOv8 ve ByteTrack takip algoritmasını bir araya getirerek gerçek zamanlı bir yol güvenliği ve trafik yoğunluğu analiz sistemi kurduk. Görüntü üzerine sol ve sağ şerit poligonları tanımlayıp her araç için kalıcı kimlik (ID), yörünge izi, anlık ve toplam benzersiz araç sayısı ile akıcı, orta ve yoğun şeklinde trafik durumu çıkardık. Çözünürlük ölçekleme ve klavyeden anlık değiştirilebilen kare atlama parametresiyle FPS performansını optimize ederken, analiz verilerini periyodik olarak JSON rapor dosyasına kaydettik.

<img width="961" height="1022" alt="image" src="https://github.com/user-attachments/assets/d8afeb24-538e-4d4b-93a1-de701e3721b9" />

