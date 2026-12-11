import qrcode, qrcode.image.svg, sys, os, re
OUT = sys.argv[1]
BASE = 'https://paralel-hatlar.vercel.app'
FONTS = ('https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700&family=Archivo:wght@400;600;700;800'
         '&family=JetBrains+Mono:wght@400;600&family=Playfair+Display:ital,wght@0,700;0,900;1,700'
         '&family=Tektur:wdth,wght@75,900&display=swap')

def qr_svg(data, ec, color='#2B1B1E'):
    q = qrcode.QRCode(error_correction=ec, border=0, box_size=10)
    q.add_data(data); q.make(fit=True)
    m = q.get_matrix(); n = len(m)
    d = ''.join(f'M{x},{y}h1v1h-1z' for y, row in enumerate(m) for x, v in enumerate(row) if v)
    return f'<svg viewBox="0 0 {n} {n}" shape-rendering="crispEdges" xmlns="http://www.w3.org/2000/svg"><path fill="{color}" d="{d}"/></svg>'

C = dict(cream='#F3ECDD', paper='#FBF6EB', bur='#4E1521', dark='#2A0C12', gold='#C9A45C', ink='#2B1B1E', mu='#8C7B6E', line='#D8CBB4', red='#8C2A3A')

# ---------------- A3 AFİŞ ----------------
steps = [
  ('01', 'Pasaportunu aç', 'Bu QR’ı telefonunun kamerasıyla okut. Pasaportun tarayıcıda açılır; uygulama indirmen, giriş yapman gerekmez.', 'Scan this code with your phone camera to open your passport. No app, no sign-in.'),
  ('02', 'Vizeyi bul', 'Her çalışmanın altında bir vize etiketi var: evrenin adı, sınır kapısı ve bir QR kodu.', 'Every work has a visa label beneath it, with the universe’s name and a QR code.'),
  ('03', 'Okut, damganı al', 'Vizeyi okuttuğunda o evrenin damgası pasaportuna basılır ve evrenin içine girersin.', 'Scan the visa: the stamp is printed in your passport and the universe opens.'),
  ('04', 'Bütün evrenleri gez', 'Sayaç kaç evreni gezdiğini gösterir. Hepsini toplayınca pasaportunun son sayfası açılır.', 'The counter shows your progress. Collect them all to unlock the last page.'),
]
tips = [
  ('Kamerayla okut.', 'QR’ları hep telefonunun kendi kamerasıyla okut. Instagram gibi bir uygulamanın içinden açarsan damgalar başka bir yerde birikir.'),
  ('Gizli sekme kullanma.', 'Gizli sekme kapanınca damgaların da silinir.'),
  ('Veri toplanmaz.', 'Adın sorulmaz. Damgaların yalnızca senin telefonunda saklanır.'),
]
step_html = ''.join(f'''<div class="st"><div class="n">{n}</div><div><h3>{t}</h3><p>{d}</p><p class="en">{e}</p></div></div>''' for n, t, d, e in steps)
tip_html = ''.join(f'<li><b>{a}</b> {b}</li>' for a, b in tips)
home_qr = qr_svg(BASE + '/', qrcode.constants.ERROR_CORRECT_M)
demo_qr = qr_svg(BASE + '/ph-347-hmz', qrcode.constants.ERROR_CORRECT_H)

afis = f'''<!doctype html><html lang="tr"><head><meta charset="utf-8">
<title>Paralel Hatlar · Ziyaretçi bilgilendirme afişi (A3)</title>
<link href="{FONTS}" rel="stylesheet">
<style>
@page {{ size: 297mm 420mm; margin: 0 }}
* {{ box-sizing: border-box; margin: 0; padding: 0 }}
html, body {{ background: {C['cream']} }}
body {{ width: 297mm; height: 420mm; font-family: 'Archivo', sans-serif; color: {C['ink']}; position: relative; overflow: hidden }}
.mono {{ font-family: 'JetBrains Mono', monospace; letter-spacing: .14em; text-transform: uppercase }}
.top {{ background: {C['bur']}; color: {C['cream']}; height: 200mm; padding: 20mm 20mm 0; position: relative }}
.kick {{ font-size: 9.5pt; color: {C['gold']} }}
.brand {{ font-family: 'Cinzel', serif; font-weight: 700; color: {C['gold']}; font-size: 22pt; letter-spacing: .12em; margin-top: 9mm }}
.brand small {{ display: block; font-family: 'JetBrains Mono', monospace; font-weight: 400; font-size: 8.5pt; letter-spacing: .3em; margin-top: 1.5mm; color: {C['gold']} }}
h1 {{ font-family: 'Playfair Display', serif; font-weight: 900; font-size: 66pt; line-height: 1; margin-top: 11mm; letter-spacing: -.01em }}
h1 i {{ font-style: italic; font-weight: 700; color: {C['gold']} }}
.sub {{ position: absolute; left: 20mm; bottom: 16mm; font-size: 14pt; color: {C['line']}; width: 135mm; line-height: 1.38 }}
.qrcard {{ position: absolute; right: 20mm; bottom: 14mm; width: 84mm; background: {C['paper']}; color: {C['ink']}; padding: 8mm; border: .6mm solid {C['gold']} }}
.qrcard .qr {{ width: 68mm; height: 68mm }}
.qrcard .qr svg {{ width: 100%; height: 100% }}
.qrcard .lab {{ font-size: 10pt; font-weight: 600; margin-top: 5mm; color: {C['bur']} }}
.qrcard .url {{ font-size: 7.5pt; color: {C['mu']}; margin-top: 1.5mm; letter-spacing: .06em; text-transform: none }}
.stamp {{ position: absolute; border: .7mm solid #D8342C; color: #D8342C; padding: 2.2mm 4mm; text-align: center; transform: rotate(-9deg); right: 112mm; bottom: 66mm; text-transform: none }}
.stamp .s1 {{ font-size: 6pt; letter-spacing: .3em }}
.stamp .s2 {{ font-family: 'Playfair Display', serif; font-style: italic; font-weight: 700; font-size: 17pt; line-height: 1.1 }}
.stamp .s3 {{ font-size: 5.5pt; letter-spacing: .2em }}
.body {{ padding: 14mm 20mm 0 }}
.sec {{ display: flex; justify-content: space-between; align-items: baseline; border-bottom: .35mm solid {C['ink']}; padding-bottom: 3mm }}
.sec h2 {{ font-family: 'Playfair Display', serif; font-weight: 900; font-size: 26pt }}
.sec span {{ font-size: 8.5pt; color: {C['mu']} }}
.steps {{ display: flex; flex-wrap: wrap; margin-top: 2mm }}
.st {{ width: 50%; display: flex; gap: 6mm; padding: 6mm 6mm 6mm 0; border-bottom: .25mm solid {C['line']} }}
.st:nth-child(even) {{ padding-left: 6mm; padding-right: 0; border-left: .25mm solid {C['line']} }}
.st .n {{ font-family: 'JetBrains Mono', monospace; font-weight: 600; font-size: 22pt; color: {C['bur']}; line-height: 1 }}
.st h3 {{ font-size: 15pt; font-weight: 800; margin-bottom: 2mm }}
.st p {{ font-size: 10.5pt; line-height: 1.42 }}
.st p.en {{ font-size: 8.5pt; color: {C['mu']}; margin-top: 2mm; line-height: 1.4 }}
.low {{ display: flex; gap: 10mm; margin-top: 8mm; align-items: flex-start }}
.visa {{ width: 128mm; flex: none }}
.visa .cap {{ font-size: 7.5pt; color: {C['mu']}; margin-bottom: 2.5mm }}
.lbl {{ border: .4mm solid {C['bur']}; background: {C['paper']}; height: 64mm; display: flex; flex-direction: column }}
.lbl .hd {{ text-transform: none; background: {C['bur']}; color: {C['gold']}; font-size: 7pt; display: flex; justify-content: space-between; padding: 2.2mm 4mm }}
.lbl .bd {{ display: flex; flex: 1 }}
.lbl .l {{ flex: 1; padding: 4mm; position: relative }}
.lbl .nm {{ font-family: 'Tektur', sans-serif; font-weight: 900; font-stretch: 75%; font-size: 27pt; line-height: 1 }}
.lbl .who {{ font-size: 9pt; margin-top: 2mm }}
.lbl .meta {{ font-size: 6pt; color: {C['mu']}; margin-top: 1.5mm; letter-spacing: .08em }}
.lbl .go {{ position: absolute; left: 4mm; bottom: 4mm; font-size: 7pt; letter-spacing: .06em; text-transform: none }}
.lbl .r {{ width: 44mm; border-left: .3mm dashed {C['mu']}; display: flex; align-items: center; justify-content: center }}
.lbl .r svg {{ width: 32mm; height: 32mm }}
.tips {{ flex: 1 }}
.tips h4 {{ font-size: 8.5pt; color: {C['bur']}; margin-bottom: 3mm }}
.tips ul {{ list-style: none }}
.tips li {{ font-size: 10pt; line-height: 1.42; padding: 2.4mm 0; border-top: .25mm solid {C['line']} }}
.tips li b {{ font-weight: 800 }}
.foot {{ position: absolute; left: 0; right: 0; bottom: 0; background: {C['dark']}; color: {C['gold']}; font-size: 7.5pt; padding: 6mm 20mm; display: flex; justify-content: space-between }}
</style></head><body>
<section class="top">
  <div class="kick mono">GİT 347 · Yazı ve Tipografi Sergisi · 2026–2027</div>
  <div class="brand">PARALEL HATLAR<small>PASAPORT · PASSPORT</small></div>
  <h1>Pasaportunu al,<br><i>evrenleri gez.</i></h1>
  <p class="sub">Her öğrencinin evreni, kendi sınırları olan bir dünya. Okuttuğun her vize pasaportuna bir damga basar.</p>
  <div class="stamp mono"><div class="s1">GİRİŞ · ENTRY</div><div class="s2">Paralel Hatlar</div><div class="s3">PH–347 · 2026</div></div>
  <div class="qrcard"><div class="qr">{home_qr}</div><div class="lab mono">Okut → pasaportunu aç</div><div class="url mono">paralel-hatlar.vercel.app</div></div>
</section>
<section class="body">
  <div class="sec"><h2>Nasıl çalışır?</h2><span class="mono">How it works</span></div>
  <div class="steps">{step_html}</div>
  <div class="low">
    <div class="visa"><div class="cap mono">Çalışmaların altındaki vize etiketi</div>
      <div class="lbl"><div class="hd mono"><span>VİZE · VISA 02</span><span>PARALEL HATLAR</span></div>
        <div class="bd"><div class="l"><div class="nm">Homeostaz</div><div class="who">Said Numan Yücel · 2099</div>
          <div class="meta mono">Sınır kapısı: DZC-81 · Kod: PH–347–HMZ</div><div class="go mono">Okut → damganı al, evrene gir</div></div>
          <div class="r">{demo_qr}</div></div></div></div>
    <div class="tips"><h4 class="mono">Bilmen gerekenler</h4><ul>{tip_html}</ul></div>
  </div>
</section>
<div class="foot mono"><span>İstanbul Medeniyet Üniversitesi · Görsel İletişim Tasarımı · Yazı ve Tipografi Dersi Öğrencileri</span><span>TR / EN</span></div>
</body></html>'''
# A3 afiş artık baski/afis_a3.py ile üretiliyor (eski sürüm git geçmişinde)

# ---------------- VİZE ETİKETLERİ (A4 sayfada 100 × 50 mm) ----------------
labels = [
  dict(no='01', name='Numara 103', who='Ezgi Baytar · 1934', gate=None, code='ph-347-nmr',
       face="font-family:'Playfair Display',serif;font-style:italic;font-weight:700;font-size:21pt"),
  dict(no='02', name='Homeostaz', who='Said Numan Yücel · 2099', gate='DZC-81', code='ph-347-hmz',
       face="font-family:'Tektur',sans-serif;font-weight:900;font-stretch:75%;font-size:23pt"),
]
cells = ''
for L in labels:
    kod = L['code'].upper().replace('-', '–')
    meta = (f'Sınır kapısı: {L["gate"]} · ' if L['gate'] else '') + f'Kod: {kod}'
    cells += f'''<div class="cut"><div class="lbl"><div class="hd mono"><span>VİZE · VISA {L['no']}</span><span>PARALEL HATLAR</span></div>
<div class="bd"><div class="l"><div class="nm" style="{L['face']}">{L['name']}</div><div class="who">{L['who']}</div>
<div class="meta mono">{meta}</div><div class="go mono">Okut → damganı al, evrene gir</div></div>
<div class="r">{qr_svg(BASE + '/' + L['code'], qrcode.constants.ERROR_CORRECT_H)}</div></div></div></div>'''
etiket = f'''<!doctype html><html lang="tr"><head><meta charset="utf-8">
<title>Paralel Hatlar · Vize etiketleri (100 × 50 mm)</title>
<link href="{FONTS}" rel="stylesheet">
<style>
@page {{ size: A4; margin: 0 }}
* {{ box-sizing: border-box; margin: 0; padding: 0 }}
body {{ width: 210mm; font-family: 'Archivo', sans-serif; color: {C['ink']}; background: #fff }}
.mono {{ font-family: 'JetBrains Mono', monospace; letter-spacing: .12em; text-transform: uppercase }}
.sheet {{ padding: 15mm 5mm; display: flex; flex-wrap: wrap; align-content: flex-start }}
.note {{ width: 100%; font-size: 6.5pt; color: {C['mu']}; padding: 0 0 4mm 0; letter-spacing: .05em; text-transform: none }}
.cut {{ width: 100mm; height: 50mm; outline: .1mm dashed #bbb }}
.lbl {{ width: 100mm; height: 50mm; border: .3mm solid {C['bur']}; background: {C['paper']}; display: flex; flex-direction: column }}
.hd {{ text-transform: none; background: {C['bur']}; color: {C['gold']}; font-size: 5.5pt; display: flex; justify-content: space-between; padding: 1.6mm 3mm }}
.bd {{ display: flex; flex: 1 }}
.l {{ flex: 1; padding: 3mm; position: relative; min-width: 0 }}
.nm {{ line-height: 1.02 }}
.who {{ font-size: 7.5pt; margin-top: 1.5mm }}
.meta {{ font-size: 5pt; color: {C['mu']}; margin-top: 1mm; letter-spacing: .06em }}
.go {{ position: absolute; left: 3mm; bottom: 3mm; font-size: 5.5pt; letter-spacing: .05em; text-transform: none }}
.r {{ width: 33mm; border-left: .25mm dashed {C['mu']}; display: flex; align-items: center; justify-content: center }}
.r svg {{ width: 26mm; height: 26mm }}
</style></head><body><div class="sheet">
<p class="note mono">Paralel Hatlar · vize etiketleri · 100 × 50 mm · kesik çizgiden kesin · QR 26 mm, yüksek hata düzeltme (H) · baskıdan önce her QR’ı telefonla deneyin</p>
{cells}</div></body></html>'''
open(os.path.join(OUT, 'vize-etiketleri.html'), 'w', encoding='utf-8').write(etiket)
print('ok')
