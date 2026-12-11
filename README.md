# Paralel Hatlar · Pasaport

İstanbul Medeniyet Üniversitesi · Sanat, Tasarım ve Mimarlık Fakültesi · Görsel İletişim Tasarımı Bölümü
Yazı ve Tipografi Dersi Öğrencileri · 2026–2027 Eğitim Dönemi

Sergi sitesi. Her öğrencinin kendi hattı var; çalışmaların altındaki QR kodları ziyaretçinin dijital pasaportuna damga basar ve hattın sayfasını açar.

- `index.html` — tek sayfalık site (derleme adımı yok)
- `hatlar/` — hat görselleri
- Hat adresleri: `/ph-347-<kod>` ya da `/#/ph-347-<kod>` (ör. `/ph-347-hmz`) — QR kodlar bu adreslere yönlenir; yol biçimi açılışta `#` adresine çevrilir.

Damgalar ve pasaport yalnızca ziyaretçinin tarayıcısında (localStorage) saklanır; veri toplanmaz.
