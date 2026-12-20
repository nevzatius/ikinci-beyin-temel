# İkinci Beyin · Temel

**Bir iş seç. Üç satır yaz. Yarın kaldığın yerden devam et.**

Bu paket, yeni bir sohbette yaptığın işi baştan anlatmak zorunda kalmaman için hazırlandı. Asistanın dün ne yaptığını ve bugün nereden başlayacağını kendi bilgisayarındaki metin dosyalarından okur. Aynı klasörü Claude Code, Antigravity ve Codex ile kullanabilirsin.

[ZIP olarak indir](https://github.com/nevzatius/ikinci-beyin-temel/archive/refs/heads/main.zip) · [İlk görüşme](KURULUM.md) · [İlk hafta](ILK-HAFTA.md) · [10 komut](REHBER.md) · [Yedekleme](YEDEKLEME.md) · [Windows araçları](#windows-araçları)

## Tek bağlantıyla başla

Bilgisayarında boş bir klasör aç. Dosyalara erişebilen bir asistana aşağıdaki mesajı gönder.

> https://github.com/nevzatius/ikinci-beyin-temel adresindeki README ve kurulum dosyalarını incele. İçeriği ve izin ihtiyacını kısaca özetle. Bu boş klasöre şablonu rehberleriyle birlikte indir. Git bağlantısı kurma, yedekleme betiğini kurulumda çalıştırma. Dosya varsa üzerine yazma. AGENTS.md ve KURULUM.md dosyalarını oku. İlk görüşmeyi tek tek sorularla başlat. İlk işimi seçince üç satır not yazmama yardım et.

Asistan internet veya dosya izni isterse hedef klasörü kontrol et. Bağlantıyı açamıyorsa yukarıdaki ZIP’i indir, arşivden çıkar ve README.md ile hafiza klasörünün yan yana durduğu klasörü aç. ZIP’in içinden çalışmaya başlama.

## Hangi aracı kullanıyorsun?

Seçtiğin uygulamanın kurulu ve oturumunun açık olması yeterli. İlk kurulum için Python, eklenti, MCP ya da yönetici izni gerekmez. Model erişimi ve ücretlendirme kullandığın uygulamaya bağlıdır.

| Araç | Çıkardığın klasörü bağla | İlk mesaj |
| --- | --- | --- |
| Claude Code | Terminali klasörün içinde aç ve `claude` çalıştır. Masaüstünde çalışıyorsan yerel proje olarak aynı klasörü seç. | “CLAUDE.md ve AGENTS.md dosyalarını oku. KURULUM.md ile başla.” |
| Antigravity | Klasörü çalışma alanı olarak aç. O çalışma alanında yeni bir sohbet başlat. | “GEMINI.md ve AGENTS.md dosyalarını oku. KURULUM.md ile başla.” |
| Codex | Yerel proje olarak klasörü seç. Terminal sürümünde aynı klasörde `codex` çalıştır. | “AGENTS.md dosyasını oku. KURULUM.md ile başla.” |

**Model önerisi** · Claude Code için Sonnet, orta çaba. Antigravity için Gemini Flash, düşük çaba. Codex için hesabında sunulan varsayılan model, düşük çaba. Bu seçenekler yoksa varsayılan ayarları kullan.

## İlk 5 dakika

1. Asistan sana hitap biçimini, hedefini, ayırabildiğin süreyi, çalışma tarzını ve ilk işini soracak. İstemediğin soruyu geç.
2. Özeti kontrol et ve kayda izin ver. İşini, bugün yaptığını ve yarın yapacağın tek adımı üç satırda yaz.
3. [Son oturumu](hafiza/Last-Session.md) aç. Yarınki adımın dosyaya yazıldığını kontrol et.
4. Yeni bir sohbet aç. İstersen başka bir araca geç. **Aynı klasörü seç** ve “AGENTS.md dosyasını oku. Kaldığımız yerden devam edelim.” yaz.

Örneğin dün “İki giriş cümlesi yazacağım” dediysen bugün asistan o işi hatırlatmalı. İleride her gün “Bugün neye odaklanayım?” diyebilirsin.

## İlk haftanda neler yapabilirsin?

[İlk hafta rehberinde](ILK-HAFTA.md) bir hedefi yedi küçük adımla ilerlet. Aşağıdaki mesajları sohbet kutusuna yaz. Uygulaman eğik çizgiyi kendi menüsüne ayırıyorsa “REHBER.md dosyasını kullan, haftamı değerlendir” gibi normal bir cümle yeterli.

| İhtiyacın | Deneyebileceğin mesaj |
| --- | --- |
| Öğrenmek | `/ogren Fotoğrafta ışığı bir örnekle anlat.` |
| Öncelik seçmek | `/bugun Yarım saatim var.` |
| Dağınık fikirleri toplamak | `/inbox Yürüyüşe çık, belki bir fotoğraf albümü yaparım.` |
| Hatırladıklarını ölçmek | `/sinav Son notumdan üç soru sor.` |
| Bir kaynağı saklamak | `/kaynak-ekle Bu metinden bir öneri çıkar.` |
| Kurulum öncesi incelemek | `/guvenlik Bu GitHub deposunu çalıştırmadan incele.` |
| Disk alanı açmak | `/temizlik Nelerin yer kapladığını bulalım.` |
| Bağlantıyı iyileştirmek | `/wifi Yan odada bağlantım yavaşlıyor.` |
| Haftayı değerlendirmek | `/haftalik Neyi tamamladım, nerede takıldım?` |
| Kayıtları korumak | `/yedekle Yerel yedek oluştur ve kontrol et.` |

[Komutların çalışma biçimi](REHBER.md) · [Diğer sohbet örnekleri](KOMUTLAR.md) · [Güvenlik kontrol listesi](GUVENLIK.md)

**Daha önce kurduysan** [verilerini koruyarak güncelle](YEDEKLEME.md#yeni-sürüme-geçiş). Günlük kullanımda Python gerekmez. İsteğe bağlı ZIP aracı için Python 3.9+ gerekir. [Elle yedekleme](YEDEKLEME.md#python-yoksa) da mümkün.

## Nerede ne var?

[INDEX.md](INDEX.md) içerik haritasıdır. Projeler `projeler/`, kaynak özetleri `notlar/` altında durur. Tercihler, görevler, kararlar ve devir kaydı `hafiza/` içindedir. Bunları herhangi bir metin düzenleyiciyle açabilirsin.

## Windows araçları

- [Bilgisayarda yer açma](windows/temizlik.md) · Önce neyin yer kapladığını öğren, ardından seçtiğin kategorileri temizle.
- [Wi-Fi hızını iyileştirme](windows/wifi.md) · Aynı koşullarda ölç, bir şeyi değiştir, tekrar ölç.

İkisi de isteğe bağlı, asistanla adım adım kullanabileceğin rehberlerdir. Kurulum sırasında çalışmazlar.

## Sorun giderme

| Belirti | Kontrol |
| --- | --- |
| Her seferinde yeniden tanışıyor | Aynı klasörü açtığını ve hafiza/Core.md içine kaydedildiğini doğrula. |
| Dün yaptıklarını bulamıyor | Son oturum dosyasını aç. Boşsa önceki sohbete dönüp “Burada bırakalım, yarınki adımı kaydet” de. |
| Dosyaya yazamıyor | Yerel çalışma alanını ve klasör yazma iznini kontrol et. Salt okunur sohbette önerilen metni elle kaydet. |
| İki araç farklı şeyler söylüyor | Kullandıkları tam klasör yolunu karşılaştır. Bir araç yazarken diğerinde aynı dosyayı düzenleme. |
| Yeni sürüm çıktı | Önce kendi klasörünü yedekle. Yeni sürümü ayrı yere çıkar, yalnızca ihtiyacın olan kural ve rehberleri karşılaştırarak al. |

## Gizlilik ve güvenlik

Şablonda Markdown rehberleri ve yalnızca istendiğinde çalıştırılan yerel bir [yedekleme betiği](araclar/yedekle.py) var. Paket kendiliğinden çalışmaz ve kullanım verisi toplamaz. Bir yapay zekâ uygulaması okuduğu içeriği kendi hizmetine iletebilir. Hassas bilgileri ekleme. İzinleri ve dosya değişikliklerini kontrol et. Kendi dolu klasörünü herkese açık bir depoya gönderme. Özellikle Git ile klonladıysan takibe alınmış dosyaları .gitignore korumaz. Yerel kullanım için ZIP önerilir.

[Hazırlayanın GitHub profili](https://github.com/nevzatius)
