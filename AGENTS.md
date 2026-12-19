# Paralel Hatlar: Proje Kuralları

Bu dosya, bu repoda çalışan her yapay zekâ ajanı (Antigravity, Claude vb.) için bağlayıcıdır. Her revizeden önce baştan sona oku ve uygula.

Paralel Hatlar, İstanbul Medeniyet Üniversitesi Görsel İletişim Tasarımı bölümü **Yazı ve Tipografi** dersinin sergi sitesidir (sergi: 23 Aralık 2026, İMÜ Galeri). Her öğrencinin projesi bir **hat**tır. Sergideki QR kodlar ziyaretçinin dijital pasaportuna damga basar ve o hattın sayfasını açar. Canlı adres: **paralelhatlar.live**

---

## 1. Yapı: bozma

- Site tek bir `index.html` dosyasından oluşur. **Derleme adımı yok.** Framework, paket yöneticisi, bundler veya build script ekleme.
- Hat verileri `index.html` içindeki `PROJECTS` dizisindedir. Her hat `Object.assign(placeholder(...), { ... })` kalıbıyla tanımlanır. Yeni hat eklerken mevcut bir hattı şablon al, yapıyı değiştirme.
- Hat görselleri `hatlar/<hat-adi>/` klasöründe durur: görseller `.webp`, müzik `muzik.mp3`.
- Türkçe karakter desteği eklenmiş fontlar `fontlar/` klasöründedir (`*-tr.woff2`), yanlarında OFL lisans dosyaları bulunur.
- `vercel.json` içindeki rewrite ve redirect kurallarını değiştirme. QR kodlar `/ph-347-<kod>` adreslerine yönlenir, bu yol çalışmaya devam etmeli. `paralel-hatlar.vercel.app` adresi `paralelhatlar.live`'a yönlenir.
- Pasaport ve damgalar yalnızca ziyaretçinin tarayıcısında (localStorage) saklanır. **Analitik, takip, çerez veya veri toplama ekleme.**

## 2. Formdan gelen yeni yanıtı siteye eklemek

- **Yalnızca öğrencinin formda verdiği bilgiyi kullan.** Kendinden bilgi ekleme. Örneğin formda olmayan bir esin kaynağının yönetmenini veya yılını yazma, hikâyeyi uzatma, nesneye yeni bir özellik uydurma. Eksik bilgi varsa alanı boş bırak ve kullanıcıya sor.
- **Hat kodu** `PH-347-XXX` biçimindedir. `XXX` her zaman **hattın veya evrenin adından** alınan üç harftir, tasarımcının adından alınmaz. Örnekler: Homeostaz → `HMZ`, Numara 103 → `NMR`. Kod diğer hatlarla çakışmamalı.
- Her hattın **İngilizce karşılığı** (`en: { ... }` bloğu) da eklenmeli ve Türkçe ile aynı yapıda olmalı: aynı sayıda hikâye paragrafı, aynı nesne listesi, aynı etiketler. Türkçede yapılan her değişiklik İngilizceye de yansıtılmalı.
- Sayfadaki görünen "evren" ifadesinin yerini **"hat"** almıştır. Yeni metinlerde "evren" yerine "hat" kullan.
- Görselleri `.webp` formatına çevir ve mobil için makul boyuta getir (uzun kenar ~1600 px yeterli). Dosya adlarını mevcut düzene uydur: `01-nesne-adi.webp`, `amblem.webp`, `baslik.svg`, `font-xxx.svg`.

## 3. Layout: her zaman simetrik

- Tüm yerleşimler **simetrik ve dengeli** olmalı: hizalar, boşluklar, kenar payları sağda ve solda eşit kalmalı.
- Izgaralarda (nesneler, font listesi vb.) satırı yarım kalan, tek başına sarkan öğe bırakma. Öğe sayısı tek ise son öğeyi tam genişlikte (`wide`) veya ortalı yerleştir.
- Site mobil öncelikli tasarlanmıştır (`.app` en fazla 480 px). Her değişikliği **375 px** genişlikte kontrol et. Taşma, yatay kaydırma veya üst üste binme olmamalı.
- Mevcut hatların bileşen yapısını ve aralık ölçülerini koru. Bir hattı düzeltirken diğerlerinin düzenini bozma.

## 4. Fontlar: doğru kullan

- Her hatta **öğrencinin formda belirttiği fontlar**, belirttiği rollerde kullanılmalı (`fontList` içindeki `name` ve `role`). Font adını doğru yaz.
- Font web'de lisanslı olarak sunulamıyorsa iki yol var: örnek metni öğrencinin fontuyla hazırlanmış **SVG veya görsel** olarak göster (`img: ...`), ya da `F_()` fallback zincirinde en yakın açık lisanslı alternatifi kullan. Alternatif fontu asıl fontun adıyla etiketleme.
- **Türkçe karakter kontrolü zorunludur:** Ç Ğ İ Ö Ş Ü ç ğ ı ö ş ü. Yüklenen bir fontta bu karakterlerden biri eksikse eksik glifleri oluştur, fontu `fontlar/<ad>-tr.woff2` olarak kaydet ve `@font-face` ile `… TR` adıyla tanımla (örnek: `Arvo TR`, `Rye TR`). Sitenin **hiçbir yerinde** Türkçe karakter fallback fontla, yani farklı görünümle çıkmamalı.
- Yeni bir açık lisanslı font eklersen OFL lisans dosyasını `fontlar/` klasörüne koy.

## 5. Renkler: öğrencinin kodlarına sadık kal

- Her hattın tema renkleri (`theme.vars`: `bg`, `fg`, `mu`, `line`, `panel`, `acc` …) ve damga rengi (`stamp.color`) **öğrencinin formda verdiği HEX kodlarıyla birebir** olmalı. Rengi "iyileştirme", yuvarlama veya tahmin yapma.
- Gerekli ara tonlar (`line`, `panel`, `mu` gibi) formda yoksa öğrencinin ana renklerinden türet ve kullanıcıya bildir.
- Metin ile arka plan arasında okunabilir kontrast olmalı (gövde metni için en az WCAG AA ≈ 4.5:1). Öğrencinin renkleri bunu sağlamıyorsa rengi değiştirme, durumu kullanıcıya bildir.

## 6. Damgalar: okunabilirlik önce gelir

- Damga tanımı: `stamp: { shape, color, face }`. Kullanılan şekiller: `daire`, `oval`, `dikdortgen`, `sekizgen`, `altigen`.
- Damga metni, **pasaporttaki gerçek boyutunda telefonda okunabilir** olmalı. Süslü veya el yazısı fontlarda harfler birbirine giriyorsa genişliği ayarla (`wk`), metni kısalt ya da daha okunaklı bir yüz seç.
- Damga rengi pasaport sayfası üzerinde yeterince koyu ve net görünmeli. Mürekkep ve doku efektleri metni okunmaz hâle getirmemeli.
- Damga fontunda da Türkçe karakterler eksiksiz olmalı (bkz. 4).
- Yeni damga eklediğinde pasaportta diğer damgalarla birlikte görüntüleyip kontrol et.

## 7. Tipografik ayrıntılar

- **Orta nokta (·) ayırıcıyı abartma.** Hat sayfalarında her yerde `·` ile ayrılmış zincirler istenmiyor. Yeni metinlerde başka çözümler kullan: satır kırma, etiket ve değer düzeni, ince çizgi, boşluk, virgül, tire. Mevcut metinlere de dokunurken bunu azaltma yönünde ilerle.
- Türkçe tipografi kurallarına uy: doğru tırnaklar (“ ” ‘ ’), kesme işareti (’), aralık için en dash (–) kullan. `uppercase` dönüşümlerinde "i" harfinin "İ" olarak çıkması için ilgili öğede `lang="tr"` bulunmalı.

## 8. Künye

- Tasarımcı künyesi ("Tasarım ve kod" + voidbysaid logosu, voidbysaid.studio bağlantısı) **yalnızca ana sayfanın alt barında** yer alır (`CREDIT`). Başka sayfalara ekleme, büyütme veya öne çıkarma.

## 9. Yayınlamadan önce kontrol listesi

1. 375 px genişlikte ana sayfa, pasaport ve değişen hat sayfaları düzgün mü?
2. Türkçe ve İngilizce dil seçeneklerinin ikisi de eksiksiz mi?
3. `/ph-347-<kod>` adresi doğru hattı açıp damga basıyor mu?
4. Tarayıcı konsolunda hata var mı?
5. Türkçe karakterler her yerde doğru fontla mı görünüyor?
6. Formda olmayan bir bilgi eklenmiş mi?

## 10. Git ve yayın akışı

- Çalışmaya başlamadan önce **her seferinde `git pull`** çalıştır. Bu repo farklı araçlardan (Claude, Antigravity) düzenleniyor, son hal üzerinde çalışılmalı.
- Commit mesajlarını kısa ve Türkçe yaz, ne değiştiğini söylesin. Örnek: `Mortis: damga okunurluğu artırıldı`.
- `main` branch'ine push edilen her değişiklik Vercel'de otomatik olarak yayına alınır. Kontrol listesini geçmeyen değişikliği push etme.
