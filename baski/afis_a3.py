# A3 ziyaretçi kullanım afişi üretir: python3 baski/afis_a3.py <fontsource klasörü>
import base64, os, sys, qrcode
ROOT = os.path.dirname(os.path.abspath(__file__))
FS = sys.argv[1]
BASE = 'https://paralel-hatlar.vercel.app'

def font(fam, pkg, w):
    css = ''
    for sub, rng in [('latin', 'U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+2074,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD'),
                     ('latin-ext', 'U+0100-02AF,U+0304,U+0308,U+0329,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF')]:
        p = f'{FS}/@fontsource/{pkg}/files/{pkg}-{sub}-{w}-normal.woff2'
        b = base64.b64encode(open(p, 'rb').read()).decode()
        css += f"@font-face{{font-family:'{fam}';font-weight:{w};src:url(data:font/woff2;base64,{b}) format('woff2');unicode-range:{rng}}}\n"
    return css
FONTS = ''.join(font('Cinzel', 'cinzel', w) for w in (600, 700)) + \
        ''.join(font('Inter', 'inter', w) for w in (400, 600, 800)) + font('JetBrains Mono', 'jetbrains-mono', 500)

def qr(data, color='#2B1B1E'):
    q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, border=0); q.add_data(data); q.make(fit=True)
    m = q.get_matrix(); n = len(m)
    d = ''.join(f'M{x},{y}h1v1h-1z' for y, r in enumerate(m) for x, v in enumerate(r) if v)
    return f'<svg viewBox="0 0 {n} {n}" shape-rendering="crispEdges"><path fill="{color}" d="{d}"/></svg>'

B = '#4E1521'
ICON = {
 'qr': f'<svg viewBox="0 0 64 64" fill="none" stroke="{B}" stroke-width="2.6" stroke-linejoin="round"><rect x="17" y="4" width="30" height="56" rx="5"/><path d="M28 9h8"/><rect x="23" y="20" width="8" height="8"/><rect x="33" y="20" width="8" height="8"/><rect x="23" y="30" width="8" height="8"/><path d="M34 31h3v3h4M35 38h6"/><path d="M23 47h18" stroke-dasharray="2 3"/></svg>',
 'ticket': f'<svg viewBox="0 0 64 64" fill="none" stroke="{B}" stroke-width="2.6" stroke-linejoin="round"><path d="M14 6h36v34H14z"/><path d="M14 40h36" stroke-dasharray="3 3"/><path d="M15 45l4 13h26l4-13" /><path d="M21 16h22M21 24h14"/><path d="M32 49v7M28 53l4 4 4-4"/></svg>',
 'visa': f'<svg viewBox="0 0 64 64" fill="none" stroke="{B}" stroke-width="2.6" stroke-linejoin="round"><rect x="4" y="16" width="56" height="32" rx="2"/><path d="M4 23h56"/><path d="M40 23v25" stroke-dasharray="3 3"/><path d="M10 32h20M10 39h14"/><rect x="45" y="28" width="10" height="10"/><path d="M47 30h2v2h-2zM51 34h2v2h-2z" fill="{B}" stroke="none"/></svg>',
 'stamp': f'<svg viewBox="0 0 64 64" fill="none" stroke="{B}" stroke-width="2.6"><circle cx="32" cy="32" r="25" stroke-dasharray="4 2.5"/><circle cx="32" cy="32" r="18"/><path d="M23 33l6 6 12-13" stroke-linecap="round" stroke-linejoin="round"/></svg>',
}

steps = [
 ('qr', 'Pasaportunu aç', 'Sağ üstteki QR’ı telefonunun kamerasıyla okut. Pasaportun tarayıcıda açılır; uygulama indirmen ya da giriş yapman gerekmez.',
  'Scan the QR code at the top with your phone camera. Your passport opens in the browser. No app, no sign-in.'),
 ('ticket', 'Biniş kartını yırt', 'Kapağa dokun. Pasaportun içinden biniş kartın çıkar; kuponu aşağı çekip yırt, sergiye geçişin onaylansın.',
  'Tap the cover. Your boarding pass slides out; pull the stub down to tear it and board the exhibition.'),
 ('visa', 'Vizeleri okut', 'Her çalışmanın altında bir vize etiketi var. Etiketteki QR’ı okuttuğunda o evrenin damgası pasaportuna basılır ve evrenin sayfası açılır.',
  'Every work has a visa label beneath it. Scan its QR code to stamp your passport and step into that universe.'),
 ('stamp', 'Damgaları topla', 'Üstteki sayaç kaç evreni gezdiğini gösterir. “Tüm evrenler” sekmesinde bütün evrenleri görür, kaçırdıklarını bulursun.',
  'The counter shows how many universes you have visited. The “All universes” tab lists them all, so you can find the ones you missed.'),
 ('wax', 'Hatıra kartını al', 'Bütün damgaları toplayınca pasaportunun son sayfası mühürlenir. Adını yaz; sana özel hatıra kartını hikâye ya da gönderi boyutunda indir, paylaş.',
  'Collect every stamp and the last page is sealed. Write your name and download your personal souvenir card for a story or a post.'),
]
tips = [
 ('Telefonun kamerasıyla okut.', 'Instagram gibi bir uygulamanın içinden açarsan damgaların başka bir yerde birikir.'),
 ('Gizli sekme kullanma.', 'Gizli sekme kapanınca damgaların da silinir.'),
 ('Veri toplanmaz.', 'Damgaların yalnızca senin telefonunda saklanır.'),
 ('Türkçe / English.', 'Dili sağ üstteki TR · EN düğmesiyle değiştirebilirsin.'),
]
def ic(k):
    return '<img src="../doku/mum-muhur.png" alt="">' if k == 'wax' else ICON[k]
step_html = ''.join(f'''<div class="st"><div class="sh"><span class="n">{i+1:02d}</span><span class="ic">{ic(k)}</span></div>
  <h3>{t}</h3><p>{d}</p><p class="en">{e}</p></div>''' for i, (k, t, d, e) in enumerate(steps))
tip_html = ''.join(f'<li><b>{a}</b> {b}</li>' for a, b in tips)

html = f'''<!doctype html><html lang="tr"><head><meta charset="utf-8">
<title>Paralel Hatlar · Ziyaretçi kullanım afişi (A3)</title>
<style>
{FONTS}
@page {{ size: 297mm 420mm; margin: 0 }}
* {{ box-sizing: border-box; margin: 0; padding: 0 }}
html, body {{ background: #F3ECDD }}
body {{ width: 297mm; height: 420mm; position: relative; overflow: hidden; font-family: 'Inter', sans-serif; color: #2B1B1E; -webkit-print-color-adjust: exact; print-color-adjust: exact }}
.mono {{ font-family: 'JetBrains Mono', monospace; font-weight: 500; letter-spacing: .16em; text-transform: uppercase }}
.foil {{ background: linear-gradient(160deg,#F1DDA4 0%,#C9A35E 38%,#E8CE8A 62%,#A8823F 100%); -webkit-background-clip: text; background-clip: text; color: transparent }}
.top {{ position: relative; height: 162mm; padding: 20mm 20mm 0; color: #F3ECDD;
  background: radial-gradient(ellipse 90% 70% at 30% 25%,rgba(124,44,60,.35),rgba(124,44,60,0) 65%), radial-gradient(ellipse 120% 110% at 50% 45%,rgba(16,3,6,0) 50%,rgba(16,3,6,.6)), url(deri-baski.jpg) center/cover, #4E1521 }}
.kick {{ font-size: 9pt; color: #D2B172 }}
.brand {{ display: flex; align-items: center; gap: 7mm; margin-top: 12mm }}
.brand img {{ width: 30mm; height: 30mm }}
.brand b {{ display: block; font-family: 'Cinzel', serif; font-weight: 700; font-size: 30pt; letter-spacing: .16em; line-height: 1.05 }}
.brand small {{ display: block; font-family: 'Cinzel', serif; font-weight: 600; font-size: 10pt; letter-spacing: .6em; margin-top: 2mm }}
h1 {{ font-weight: 800; font-size: 50pt; line-height: 1.02; letter-spacing: -.02em; margin-top: 16mm; width: 150mm }}
h1 i {{ font-style: normal }}
.sub {{ font-size: 13pt; line-height: 1.45; color: #E6D6C2; width: 138mm; margin-top: 8mm }}
.qrcard {{ position: absolute; right: 20mm; top: 20mm; width: 92mm; background: #FBF6EB; color: #2B1B1E; padding: 8mm; box-shadow: 0 2mm 6mm rgba(10,2,4,.45) }}
.qrcard .qr svg {{ display: block; width: 76mm; height: 76mm }}
.qrcard .lab {{ font-weight: 800; font-size: 13pt; margin-top: 5mm; color: #4E1521 }}
.qrcard .lab span {{ display: block; font-weight: 400; font-size: 9pt; color: #8C7B6E; margin-top: 1mm }}
.qrcard .url {{ font-size: 7pt; color: #8C7B6E; margin-top: 3mm; letter-spacing: .08em; text-transform: none }}
.body {{ padding: 14mm 20mm 0 }}
.sec {{ display: flex; justify-content: space-between; align-items: baseline; border-bottom: .4mm solid #2B1B1E; padding-bottom: 3mm }}
.sec h2 {{ font-family: 'Cinzel', serif; font-weight: 700; font-size: 24pt; letter-spacing: .06em; color: #4E1521 }}
.sec span {{ font-size: 8.5pt; color: #8C7B6E }}
.grid {{ display: grid; grid-template-columns: 1fr 1fr; column-gap: 12mm }}
.st, .tips {{ padding: 7mm 0 6.5mm; border-bottom: .25mm solid #D8CBB4 }}
.sh {{ display: flex; align-items: center; justify-content: space-between; margin-bottom: 3.5mm }}
.n {{ font-family: 'Cinzel', serif; font-weight: 700; font-size: 26pt; color: #4E1521; line-height: 1 }}
.ic {{ width: 15mm; height: 15mm; display: block }}
.ic svg, .ic img {{ width: 100%; height: 100%; display: block }}
.ic img {{ transform: scale(1.25) }}
.st h3 {{ font-weight: 800; font-size: 15pt; margin-bottom: 2mm }}
.st p {{ font-size: 10.5pt; line-height: 1.45 }}
.st p.en {{ font-size: 8.5pt; color: #8C7B6E; margin-top: 2mm; line-height: 1.4 }}
.tips {{ background: #4E1521; color: #F3ECDD; padding: 6.5mm 7mm; margin: 6.5mm 0 0; border: 0 }}
.tips h4 {{ font-size: 8.5pt; color: #D2B172; margin-bottom: 1.5mm }}
.tips ul {{ list-style: none }}
.tips li {{ font-size: 9.5pt; line-height: 1.42; padding: 2.4mm 0; border-top: .25mm solid rgba(210,177,114,.35) }}
.tips li:first-child {{ border-top: 0 }}
.tips li b {{ font-weight: 800; color: #F1DDA4 }}
.foot {{ position: absolute; left: 0; right: 0; bottom: 0; background: #2A0C12; color: #D2B172; font-size: 7pt; padding: 6mm 20mm; display: flex; justify-content: space-between; gap: 10mm }}
</style></head><body>
<section class="top">
  <div class="kick mono">GİT 347 · Yazı ve Tipografi Sergisi · 2026–2027</div>
  <div class="brand"><img src="../doku/imu-muhur.webp" alt=""><div><b class="foil">PARALEL HATLAR</b><small class="foil">SERGİ · PASAPORT</small></div></div>
  <h1>Pasaportunu al,<br><i class="foil">evrenleri gez.</i></h1>
  <p class="sub">Bu sergide her öğrencinin kendi evreni var. Telefonundaki dijital pasaportla evrenlerin sınırlarından geç; okuttuğun her vize pasaportuna bir damga basar.</p>
  <div class="qrcard"><div class="qr">{qr(BASE + '/')}</div><div class="lab">Pasaportunu açmak için okut<span>Scan to open your passport</span></div><div class="url mono">paralel-hatlar.vercel.app</div></div>
</section>
<section class="body">
  <div class="sec"><h2>Nasıl kullanılır?</h2><span class="mono">How to use</span></div>
  <div class="grid">{step_html}
    <div class="tips"><h4 class="mono">Bilmen gerekenler</h4><ul>{tip_html}</ul></div>
  </div>
</section>
<div class="foot mono"><span>İstanbul Medeniyet Üniversitesi · Görsel İletişim Tasarımı · Yazı ve Tipografi Dersi Öğrencileri</span><span>2026–2027</span></div>
</body></html>'''
open(os.path.join(ROOT, 'afis-a3.html'), 'w').write(html)
print('ok', len(html))
