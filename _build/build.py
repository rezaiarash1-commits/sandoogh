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
from PIL import Image, ImageDraw

S = 1024
img = Image.new('RGB', (S, S), (20, 184, 166))
d = ImageDraw.Draw(img)

# diagonal gradient teal -> deep emerald
c1 = (52, 211, 191)   # top-left  (teal-400ish)
c2 = (13, 116, 110)   # bottom-right (teal-700)
px = img.load()
for y in range(S):
    for step in (0,):
        pass
    t = y / S
    # horizontal variation subtle
    row = tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(3))
    for x in range(0, S, 1):
        px[x, y] = row

def rr(box, rad, fill):
    d.rounded_rectangle(box, radius=rad, fill=fill)

WHITE = (255, 255, 255)
GOLD = (251, 191, 36)
GOLD_D = (217, 119, 6)
ACCENT = (15, 118, 110)

# ground shadow bar
rr((250, 776, 774, 806), 14, (255, 255, 255, 60)) if False else d.rounded_rectangle((250, 778, 774, 804), radius=12, fill=(11, 94, 88))

# main tower
rr((300, 250, 566, 790), 30, WHITE)
# side tower
rr((586, 420, 730, 790), 26, (224, 242, 254))

# windows main tower (4 cols x 6 rows)
for r in range(6):
    for c in range(4):
        x0 = 330 + c * 58
        y0 = 285 + r * 62
        rr((x0, y0, x0 + 34, y0 + 40), 8, ACCENT)
# door
rr((398, 690, 466, 790), 14, GOLD_D)

# windows side tower (2 cols x 4 rows)
for r in range(4):
    for c in range(2):
        x0 = 612 + c * 58
        y0 = 452 + r * 66
        rr((x0, y0, x0 + 34, y0 + 42), 8, (125, 211, 202))

# coin
cx, cy, R = 700, 720, 108
d.ellipse((cx - R - 10, cy - R - 10, cx + R + 10, cy + R + 10), fill=(11, 94, 88))
d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=GOLD)
d.ellipse((cx - R + 22, cy - R + 22, cx + R - 22, cy + R - 22), outline=GOLD_D, width=10)
# coin shine
d.ellipse((cx - 52, cy - 66, cx - 18, cy - 40), fill=(253, 230, 138))

# rounded-square mask (squircle-ish for maskable look)
mask = Image.new('L', (S, S), 0)
md = ImageDraw.Draw(mask)
md.rounded_rectangle((0, 0, S, S), radius=232, fill=255)
out = Image.new('RGBA', (S, S), (0, 0, 0, 0))
out.paste(img, (0, 0), mask)

icons = os.path.join(ROOT, 'icons')
os.makedirs(icons, exist_ok=True)
out.save(os.path.join(icons, 'icon-source.png'))
for size in (512, 192):
    out.resize((size, size), Image.LANCZOS).save(os.path.join(icons, f'icon-{size}.png'))
    # maskable: مربع کامل بدون گوشه شفاف (لانچر اندروید خودش ماسک می‌زند)
    img.resize((size, size), Image.LANCZOS).save(os.path.join(icons, f'icon-{size}-maskable.png'))
print('icons written: 512, 192 + maskable')
print('BUILD OK')
