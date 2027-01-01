# -*- coding: utf-8 -*-
"""Build script: assembles index.html, embeds fonts, generates icons, validates JS."""
import base64, io, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # block-fund/
BUILD = os.path.join(ROOT, '_build')
PARTS = [
    'part1_head.html',
    'part2_core.html',
    'part3_store.html',
    'part4_dashboard_month.html',
    'part5_units_payment.html',
    'part6_expenses_reports.html',
    'part6b_accounts.html',
    'part7_more_settings.html',
    'part8_sync_init.html',
]

# ---------- 1) assemble ----------
html = ''
for p in PARTS:
    with open(os.path.join(BUILD, p), encoding='utf-8') as f:
        html += f.read()

# ---------- 2) esc(JSON.stringify(x)) -> qid(x) ----------
html2, n = re.subn(r"esc\(JSON\.stringify\((.*?)\)\)", r"qid(\1)", html)
print(f"JSON.stringify fixes: {n}")
html = html2

assert 'function qid(' in html, 'qid helper missing!'

# ---------- 3) embed fonts ----------
def b64(path):
    with open(path, 'rb') as f:
        return base64.b64encode(f.read()).decode('ascii')

reg = b64(os.path.join(BUILD, 'Vazirmatn-Regular.woff2'))
bold = b64(os.path.join(BUILD, 'Vazirmatn-Bold.woff2'))
html = html.replace('__FONT_REGULAR__', reg).replace('__FONT_BOLD__', bold)

assert '__FONT_REGULAR__' not in html and '__FONT_BOLD__' not in html, 'font placeholder left!'
assert 'esc(JSON.stringify(' not in html, 'JSON.stringify in onclick left!'

# ---------- 4) validate JS ----------
script = html.split('<script>')[1].split('</script>')[0]
try:
    import esprima
    esprima.parseScript(script)
    print('JS syntax: OK')
except ImportError:
    print('esprima not installed - installing...')
    os.system(f'{sys.executable} -m pip install esprima --quiet')
    import esprima
    esprima.parseScript(script)
    print('JS syntax: OK (after install)')

with open(os.path.join(ROOT, 'index.html'), 'w', encoding='utf-8') as f:
    f.write(html)
print(f"index.html written: {len(html)/1024:.0f} KB")

# ---------- 5) icons ----------
# لوگوی «صندوق ساختمان»: ساختمان روی سکه طلایی در زمینه سبز مریم‌گلی
from PIL import Image, ImageDraw
import math

S = 1024
cx, cy = 512, 502

# پس‌زمینه گرادیان سبز مریم‌گلی با نور ملایم بالا-چپ
c1 = (140, 159, 127)
c2 = (79, 98, 68)
hi = (228, 236, 214)
img = Image.new('RGBA', (S, S), (0, 0, 0, 255))
px = img.load()
for y in range(S):
    fy = y / S
    for x in range(S):
        fx = x / S
        t = fx * 0.32 + fy * 0.68
        r = c1[0] + (c2[0] - c1[0]) * t
        g = c1[1] + (c2[1] - c1[1]) * t
        b = c1[2] + (c2[2] - c1[2]) * t
        dx, dy = fx - 0.27, fy - 0.10
        h = max(0.0, 1.0 - (dx * dx + dy * dy) ** 0.5 / 0.78)
        k = h * h * 0.26
        px[x, y] = (int(r + (hi[0] - r) * k), int(g + (hi[1] - g) * k), int(b + (hi[2] - b) * k), 255)

d = ImageDraw.Draw(img, 'RGBA')

def rr(box, rad, fill):
    d.rounded_rectangle(box, radius=rad, fill=fill)

def star(sx, sy, r_out, r_in, fill):
    pts = []
    for k in range(8):
        ang = math.pi / 4 * k - math.pi / 2
        r = r_out if k % 2 == 0 else r_in
        pts.append((sx + r * math.cos(ang), sy + r * math.sin(ang)))
    d.polygon(pts, fill=fill)

# سایه ملایم زیر سکه
d.ellipse((cx - 330, cy - 322, cx + 330, cy + 346), fill=(34, 46, 30, 72))
# لبه طلایی سکه
d.ellipse((cx - 322, cy - 322, cx + 322, cy + 322), fill=(173, 136, 74, 255))
d.ellipse((cx - 314, cy - 314, cx + 314, cy + 314), fill=(217, 186, 123, 255))
d.arc((cx - 305, cy - 305, cx + 305, cy + 305), start=205, end=325, fill=(243, 224, 180, 255), width=16)
d.ellipse((cx - 292, cy - 292, cx + 292, cy + 292), fill=(176, 140, 77, 255))
# صفحه کرم داخل سکه
d.ellipse((cx - 286, cy - 286, cx + 286, cy + 286), fill=(248, 242, 230, 255))

# ساختمان
SAGE = (91, 112, 80, 255)
SAGE_L = (125, 146, 112, 255)
SAGE_D = (76, 97, 67, 255)
CREAM = (248, 242, 230, 255)
GOLD = (201, 168, 106, 255)
SPARK = (214, 178, 112, 255)
rr((408, 322, 556, 700), 24, SAGE)       # برج اصلی
rr((556, 466, 622, 700), 18, SAGE_L)     # برج کنار
for wy in (350, 408, 466, 524):          # پنجره‌های برج اصلی (۲×۴)
    rr((430, wy, 466, wy + 42), 8, CREAM)
    rr((498, wy, 534, wy + 42), 8, CREAM)
for wy in (494, 538, 582):               # پنجره‌های برج کنار (۲×۳)
    rr((566, wy, 584, wy + 26), 5, CREAM)
    rr((594, wy, 612, wy + 26), 5, CREAM)
rr((464, 618, 500, 708), 18, GOLD)       # در ورودی طلایی
rr((390, 694, 634, 724), 14, SAGE_D)     # پی و محوطه
star(680, 336, 34, 11, SPARK)            # درخشش‌ها
star(352, 362, 20, 7, SPARK)

# ماسک گوشه گرد برای آیکون معمولی
mask = Image.new('L', (S, S), 0)
ImageDraw.Draw(mask).rounded_rectangle((0, 0, S, S), radius=232, fill=255)
out = Image.new('RGBA', (S, S), (0, 0, 0, 0))
out.paste(img, (0, 0), mask)

icons = os.path.join(ROOT, 'icons')
os.makedirs(icons, exist_ok=True)
out.save(os.path.join(icons, 'icon-source.png'))
for size in (512, 192):
    out.resize((size, size), Image.LANCZOS).save(os.path.join(icons, f'icon-{size}.png'))
    # maskable: مربع کامل بدون گوشه شفاف (لانچر اندروید خودش ماسک می‌زند)
    img.convert('RGB').resize((size, size), Image.LANCZOS).save(os.path.join(icons, f'icon-{size}-maskable.png'))
print('icons written: 512, 192 + maskable')
print('BUILD OK')
