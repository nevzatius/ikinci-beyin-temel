# Kayıtlarını yedekle ve geri al

Yazmayı bitir ve aynı klasördeki diğer asistanları duraklat. Sohbete **/yedekle** yaz. Araç verileri internete göndermez. Klasörün bir eşitleme hizmetine bağlıysa yedek de eşitlenebilir. ZIP şifreli değildir.

## Neler dahil?

- `INDEX.md` ile `hafiza/`, `inbox/`, `notlar/` ve `projeler/` altındaki Markdown dosyaları.
- Alt klasörler korunur. Noktayla başlayan dosyalar ve klasörler, görseller, videolar, başka uzantılı ekler, kurallar ve önceki ZIP dosyaları dahil edilmez. Eklerini ayrıca kopyala.
- Bir bağlantı veya yönlendirilmiş klasör algılanırsa araç durur. Uyarı alan bir arşive güvenme.

## Otomatik seçenek

Yalnızca bu seçenek için Python 3.9 veya üzeri gerekir. [Kısa betiği](araclar/yedekle.py) incele. Paket klasöründe Windows’ta `python -I araclar/yedekle.py`, macOS veya Linux’ta `python3 -I araclar/yedekle.py` çalıştırabilirsin. Ek paket gerekmez.

Yeni ZIP `yedekler/` içine tarih ve saatle yazılır. Araç arşivi yeniden açıp dosyaları kaynaklarıyla karşılaştırır. “Doğrulandı” mesajında dosya sayısını ve yolu görmelisin. Eski yedekler silinmez. Disk arızasına karşı doğrulanmış kopyanı güvenli bir ikinci diskte sakla.

## Python yoksa

Dosya yöneticisinde yukarıdaki dört klasörle `INDEX.md` dosyasını seç. Sağ tıklayıp ZIP olarak sıkıştır. Tarihli yeni bir ad ver. Bu yöntemde klasörlerdeki ekler de arşive girebilir. İçeriği kontrol et.

## Geri yükleme provası

1. Yedeği boş bir klasöre çıkar. Mevcut çalışma klasörünün üzerine açma.
2. `INDEX.md`, son oturum ve yakın zamanda düzenlediğin bir notu açıp kontrol et.
3. Gerekirse temiz şablonu ayrı bir klasöre indir. Yalnızca bu yeni kopyadaki boş örnek kayıtların yerine doğruladığın kayıtları koy. Eksik ekleri ayrıca taşı.
4. Yeni klasörde “Kaldığımız yerden devam edelim” de. Beklediğin işi görene kadar orijinali koru.

## Yeni sürüme geçiş

Önce yedek al. Yeni ZIP’i ayrı bir klasöre çıkar. Yeni rehberleri, `windows/` ve `araclar/` klasörlerini incele. Kendi değiştirdiğin kuralları karşılaştırarak birleştir. `INDEX.md` ve kişisel kayıt klasörlerini şablondaki boş dosyalarla değiştirme. İlk sürümdeysen yalnızca eksik olan `inbox/gelen.md` dosyasını ekle.
