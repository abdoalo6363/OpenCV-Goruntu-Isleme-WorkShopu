# OpenCV-Goruntu-Isleme-WorkShopu
Merhaba, 28.10.2026 tarihi itibarıyla değerli hocamız Sayın Ali Çetinkaya'nın eğitmenliğinde bu workshopa başlamış bulunmaktayım.

# 1.DERS
İlk dersimizde; görüntü işlemenin günlük hayatımızın hangi alanlarında kullanıldığını, bu teknolojiyle ne tür projeler geliştirebileceğimizi ve ileride kariyerimize nasıl katkı sağlayacağını ele aldık. Ardından geliştirme ortamımız olan VS Code’un kurulumunu tamamladık ve Python’da hangi kütüphaneleri neden kullanacağımızı detaylıca inceledik.

# 2.DERS
Bu derste OpenCV ve NumPy kullanarak görüntü işlemenin temellerine geçiş yaptık. İlk olarak bir görseli okumayı, yükseklik, genişlik ve kanal sayısı gibi temel boyut bilgilerine ulaşmayı, görsel bulunamadığında ise NumPy matrisleriyle sıfırdan bir görüntü oluşturup üzerine geometrik şekiller çizmeyi öğrendik. Ardından kodlarımızı fonksiyonlara ayırarak kameradan anlık görüntü almayı, alınan kareleri yeniden boyutlandırmayı ve yatay çevirmeyi uygulamalı olarak gördük.

# 3.DERS
Bu derste görüntü işlemede bölge bazlı çalışma, döndürme ve yakınlaştırma konularına odaklandık. Görsel okuma ve boyutlandırmanın ardından ROI (ilgi alanı) seçmeyi, yalnızca seçilen bölgeye Gauss bulanıklaştırma uygulamayı, görseli merkez etrafında 30 derece döndürmeyi ve özel bir fonksiyonla 2x dijital zoom yapmayı öğrendik; tüm bu adımları hstack ve vstack ile tek bir karşılaştırma panelinde birleştirdik.

# 4.DERS
Bu derste görseller üzerinde toplama ve çıkarma mantığını, canlı görüntüye filigran eklemeyi ve anlık kareleri kaydetmeyi öğrendik. Kamera ya da video üzerinden gelen görüntülerde filigranın saydamlığını ve parlaklığı klavye tuşlarıyla anlık olarak ayarlayıp beğendiğimiz kareleri kolayca bilgisayara kaydedebildik.

# 5.DERS
Bu derste görüntüye kenar belirginleştirme efekti ekleyip işlenen canlı görüntüyü video dosyasına kaydetmeyi öğrendik. Kamera ya da video kaynağından gelen karelerdeki kenarları ortaya çıkarıp renkli bir vurguyla orijinal görüntüye ekledik, üzerine kayıt göstergesi koyduk ve belirlenen süre boyunca (ya da istediğimiz an durdurarak) ortaya çıkan görüntüyü yeni bir video olarak kaydettik.
# 6.DERS

Bu derste görüntü işlemede histogram analizi ve pozlama teşhisi konusuna giriş yaptık. Bir görüntünün ortalama parlaklık ve standart sapma değerlerini hesaplayarak karanlık, parlak, düşük kontrastlı ve iyi pozlanmış durumları otomatik olarak sınıflandırmayı öğrendik. Farklı ışık koşullarında ürettiğimiz örnek görsellerin histogram grafiklerini çizip üstte görüntü, altta histogram olacak şekilde tek bir karşılaştırma panelinde birleştirdik.

# 7.DERS

Bu derste kontrast iyileştirme yöntemleri olan histogram germe, histogram eşitleme ve CLAHE algoritmalarını deneylerle karşılaştırdık. Düzgün ışık ve dengesiz ışık altındaki sahnelerde yalnızca global standart sapmaya değil yerel kontrast ölçümüne de bakarak CLAHE yönteminin her iki bölgedeki detayları nasıl koruduğunu inceledik. Ayrıca renkli görüntülerde BGR kanallarını ayrı ayrı eşitlemenin renkleri bozduğunu, doğru yaklaşımın görüntüyü LAB renk uzayına çevirip yalnızca parlaklık (L) kanalına CLAHE uygulamak olduğunu uygulamalı olarak gördük.

# 8.DERS

Bu derste bir önceki derslerde öğrendiğimiz histogram analizi ve kontrast iyileştirme yöntemlerini canlı kamera ve video akışı üzerine taşıdık. Klavye tuşlarıyla anlık olarak orijinal, germe, eşitleme ve CLAHE kipleri arasında geçiş yaparak görüntüdeki değişimi gerçek zamanlı gözlemledik. Her karede ortalama parlaklık, kontrast değeri ve pozlama teşhisini ekrana yazdırıp canlı histogram grafiğini görüntünün yanında eşzamanlı olarak gösterdik.

# 9.DERS

Bu derste görüntülerdeki gürültü türlerini ve bu gürültüleri temizlemek için kullanılan temel yumuşatma filtrelerini inceledik. Yapay olarak Gaussian (sensör kumlanması) ve tuz-biber (bozuk piksel) gürültüsü eklediğimiz görseller üzerinde ortalama, Gauss ve medyan filtrelerini yarıştırıp sonuçları PSNR kalite ölçütüyle karşılaştırdık. Gaussian gürültüde Gauss filtresinin daha doğal sonuçlar verdiğini, tuz-biber gürültüsünde ise medyan filtresinin siyah-beyaz noktaları komşulara yaymadan temizleyerek açık ara öne çıktığını gördük.

# 10.DERS

Bu derste gürültü temizleme filtrelerini canlı görüntü akışında test ederek hız, keskinlik ve detay kaybı dengesini inceledik. Klavyeden ortalama, Gauss, medyan ve kenar koruyan bilateral filtreler arasında geçiş yapıp çekirdek boyutunu anlık olarak değiştirebildik. Laplacian varyansı ile keskinlik değerini ve FPS performansını takip ederken, orijinal görüntüyle filtrelenmiş görüntü arasındaki farkı üçüncü bir panelde göstererek hangi filtrenin kenar detaylarını koruduğunu net biçimde gözlemledik.

# 11.DERS

Bu derste görüntü işlemede kenar tespiti konusuna odaklanarak Sobel ve Canny yöntemlerini ayrıntılı biçimde inceledik. Canny algoritmasından önce Gauss bulanıklaştırma uygulamanın gürültü kaynaklı sahte kenarları nasıl azalttığını piksel sayılarıyla karşılaştırdık; ardından Sobel X ve Sobel Y yönlü türevleriyle yatay-dikey kenarları ve gradyan büyüklüğünü hesapladık. Son olarak farklı alt ve üst eşik değerlerinin Canny çıktısına etkisini tek panelde kıyaslayarak zayıf ve güçlü kenarların nasıl ayrıştığını gözlemledik.

# 12.DERS

Bu derste gri tonlamalı görüntüleri ikili (siyah-beyaz) maskeye dönüştüren eşikleme yöntemlerini canlı kamera görüntüsü üzerinde karşılaştırdık. Aynı sahnede sabit eşikleme, otomatik eşik seçen Otsu yöntemi ve bölgesel ışık değişimlerine uyum sağlayan adaptif eşikleme (Gaussian ve Mean) çıktılarını dörtlü panelde eşzamanlı olarak inceledik. Klavye tuşlarıyla sabit eşik, blok boyutu ve C sabiti parametrelerini anlık değiştirerek özellikle gölgeli veya yandan ışık alan yüzeylerde adaptif eşiklemenin üstünlüğünü gözlemledik.

# 13.DERS

Bu derste ikili maskelerdeki gürültü, delik ve kopuklukları temizlemek için kullanılan morfolojik işlemleri uygulamalı olarak öğrendik. Dışında lekeler, içinde delikler ve ortasında çatlak bulunan sorunlu bir maske üzerinde aşınma (erode), genişleme (dilate), açma ve kapama işlemlerinin etkilerini parça ve delik sayımlarıyla analiz ettik. Açma işleminin dış gürültüleri temizlediğini, kapama işleminin ise iç boşlukları doldurduğunu görerek iki adımı art arda uygulayan standart maske temizleme reçetesini oluşturduk.

# 14.DERS

Bu derste HSV renk uzayında nesne maskeleme işlemini morfolojik temizleme ile birleştirerek canlı bir renk takip uygulaması geliştirdik. Kaydırıcı (trackbar) penceresiyle H, S, V aralıklarını ve çekirdek boyutunu anlık olarak ayarlamayı, kırmızı gibi 0-179 sınırına denk gelen renklerde çift aralık birleştirmeyi ve ekran ortasındaki cismin rengini tek tuşla otomatik öğrenmeyi uyguladık. Ham maske ile morfoloji uygulanmış maskeyi parça ve delik sayılarıyla yan yana gösterip temizlenen maskeyi orijinal görüntüye aktardık.

# 15.DERS

Bu derste temizlenmiş maskeler üzerinden nesneleri algılama, sınırlayıcı kutu (bounding box) çizme ve ağırlık merkezi (centroid) hesaplama adımlarını öğrendik. Kontur bulma işleminden sonra farklı alan eşiklerini test ederek küçük gürültü lekelerini elemede alan filtresinin ne kadar kritik olduğunu gördük. Kabul edilen her nesneyi alanına göre sıralayıp etrafına sınırlayıcı kutu, en-boy oranı etiketi ve görüntü momentleriyle hesaplanan ağırlık merkezi işaretçisini ekleyerek maskeyle yan yana görselleştirdik.

# 16.DERS

Bu derste tekil karelerdeki nesne tespitini bir adım ileri taşıyarak kareler arası çoklu nesne takibi (tracking) ve çizgi sayacı geliştirdik. Öklid mesafesi tabanlı bir merkez izleyici yazarak hareketli nesnelere sabit kimlik (ID) atamayı, kısa süreli kayıplarda sabır parametresiyle takibi korumayı ve nesnelerin arkasına yörünge izi çizmeyi öğrendik. Ek olarak sanal bir sayım çizgisi tanımlayarak bu çizgiyi aşağı ve yukarı yönde geçen nesneleri yönlerine göre tekil olarak sayan bir sayaç sınıfı oluşturduk.

# 17.DERS

Bu derste OpenCV görüntü işleme algoritmalarını kullanıcı dostu bir masaüstü uygulamasına dönüştürmek için CustomTkinter ve Pillow kullanarak kapsamlı bir arayüz iskeleti oluşturduk. Video yükleme, canlı kamera başlatma, oynat-duraklat, parlaklık, kontrast, eşik değeri ve kare hızı kontrollerini tek bir kontrol panelinde topladık. Ayrıca fare ile görüntü üzerine yeşil ve kırmızı poligon bölgeleri (ROI) çizip bu bölgelerdeki nesneleri saymayı, canlı analiz raporu tutmayı, ekran görüntüsü almayı ve işlenen akışı video olarak kaydetmeyi entegre ettik.

# 18.DERS

Bu derste KVKK kapsamında görüntülerdeki kişisel verileri korumaya yönelik yüz ve plaka maskeleme (anonimleştirme) uygulaması geliştirdik. Yüz tespiti için Haar Cascade sınıflandırıcısını, plaka adaylarını yakalamak için ise bilateral filtre, Canny kenar tespiti, morfolojik kapama ve en-boy oranı filtrelerini bir arada kullandık. Tespit edilen bölgeleri bulanıklaştırma, pikselleştirme (mozaik) ve düz kapatma yöntemleriyle gizleyerek uygulamayı canlı kamera, bilgisayardan seçilen görseller ve yöntem karşılaştırma modu olmak üzere üç farklı senaryoda çalıştırdık.
