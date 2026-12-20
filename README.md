# İkinci Beyin · Temel

**Bir iş seç. Üç satır yaz. Yarın kaldığın yerden devam et.**

Bu paket, yeni bir sohbette yaptığın işi baştan anlatmak zorunda kalmaman için hazırlandı. Asistanın dün ne yaptığını ve bugün nereden başlayacağını kendi bilgisayarındaki metin dosyalarından okur. Aynı klasörü Claude Code, Antigravity ve Codex ile kullanabilirsin.

[ZIP olarak indir](https://github.com/nevzatius/ikinci-beyin-temel/archive/refs/heads/main.zip) · [İlk görüşme](KURULUM.md) · [Komutlar](KOMUTLAR.md) · [Windows araçları](#windows-araçları)

## Tek bağlantıyla başla

Bilgisayarında boş bir klasör aç. Dosyalara erişebilen bir asistana aşağıdaki mesajı gönder.

> https://github.com/nevzatius/ikinci-beyin-temel adresindeki README ve kurulum dosyalarını incele. İçeriği ve izin ihtiyacını kısaca özetle. Bu boş klasöre yalnızca şablon dosyalarını indir, Git bağlantısı kurma. Dosya varsa üzerine yazma. AGENTS.md ve KURULUM.md dosyalarını oku. İlk görüşmeyi tek tek sorularla başlat. İlk işimi seçince üç satır not yazmama yardım et.

Asistan internet veya dosya izni isterse hedef klasörü kontrol et. Bağlantıyı açamıyorsa yukarıdaki ZIP’i indir, arşivden çıkar ve README.md ile hafiza klasörünün yan yana durduğu klasörü aç. ZIP’in içinden çalışmaya başlama.

## Hangi aracı kullanıyorsun?

Seçtiğin uygulamanın kurulu ve oturumunun açık olması yeterli. Şablon için Python, eklenti, MCP ya da yönetici izni gerekmez. Model erişimi ve ücretlendirme kullandığın uygulamaya bağlıdır.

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

Bu şablon düz metinden oluşur. Otomatik çalışan betik, kurulum kancası ve telemetri içermez. Bir yapay zekâ uygulaması okuduğu içeriği kendi hizmetine iletebilir. Hassas bilgileri ekleme. İzinleri ve dosya değişikliklerini kontrol et. Kendi dolu klasörünü herkese açık bir depoya gönderme. Özellikle Git ile klonladıysan takibe alınmış dosyaları .gitignore korumaz. Yerel kullanım için ZIP önerilir.

[Hazırlayanın GitHub profili](https://github.com/nevzatius)
