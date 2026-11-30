#!/usr/bin/env python3
"""Vision battery for Ampersand (Grand Rapids MI) new-site sign-off (t_1b580f51).
Fork of cafeto-21/rind lineage — OpenRouter gemini-2.5-flash, threaded, forced
VERDICT line. Native-width shots (1280 desktop / 390 mobile) from render_sweep.py.
"""
import base64, json, os, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
SHOTS = os.path.join(HERE, 'shots')

env = {}
for line in open(os.path.expanduser('~/.hermes/.env')):
    line = line.strip()
    if line and '=' in line and not line.startswith('#'):
        k, v = line.split('=', 1); env[k.strip()] = v.strip().strip('"\'')
KEY = env.get('OPENROUTER_API_KEY') or env.get('OPENROUTER_KEY')
if not KEY:
    print('NO OPENROUTER KEY'); sys.exit(2)

Q = ("This is a full-page {kind} screenshot of a business website (letterpress-stationery "
     "design: very dark slate-navy header band, hero band and footer, cream-paper body, a "
     "giant faded italic serif ampersand watermark bleeding off the right edge of the dark "
     "hero (intentional art, not a photo, its low opacity and partial crop are intentional), "
     "serif display headlines in Georgia style (intentional — do not judge the font), deep "
     "green-teal buttons/accents and dark-green quote bands (brand palette: slate-navy + "
     "gold + green-teal + cream — all intentional), small gold all-caps kicker labels with "
     "wide letter-spacing (intentional style), a gold pill-shaped date chip (intentional), "
     "gold double-rule motif with a small dark plate rectangle beside the meta line on the "
     "share-card layout if visible (intentional letterpress plate motif), gold top border "
     "lines on cream cards, rounded corners on cards/panels (intentional), em-dashes and "
     "curly quotes in copy (intentional typography), blockquotes with a left green rule. "
     "List every visual or layout defect: misaligned columns/grids, text overflowing or "
     "clipped, uneven margins/spacing, overlapping elements, stretched/cropped images or "
     "iframes, broken nav/footer, inconsistent widths, garbled characters or stray glyphs, "
     "unreadable contrast. Do NOT flag: map tiles that are blank/grey or loading (sweep "
     "artifact), the faded watermark ampersand anywhere, the gold/green-teal/navy brand "
     "accents wherever they appear, rounded corners, small-caps labels and their letter "
     "spacing, responsive single-column stacking on mobile, textarea resize handles, normal "
     "line-wrapping in header nav or footer, the (c) year, buttons that fit their text "
     "tightly, decorative rules or rectangles, italic serif ampersands in the wordmark. "
     "Answer with ONE line only: 'VERDICT: CLEAN' or 'VERDICT: MAP-BLANK' or "
     "'VERDICT: DEFECTS - <list>'.")

def ask(name, path, kind):
    data = base64.b64encode(open(path, 'rb').read()).decode()
    body = {
        'model': 'google/gemini-2.5-flash',
        'temperature': 0.2,
        'messages': [{'role': 'user', 'content': [
            {'type': 'text', 'text': Q.format(kind=kind)},
            {'type': 'image_url', 'image_url': {'url': 'data:image/png;base64,' + data}},
        ]}],
        'max_tokens': 400,
    }
    req = urllib.request.Request('https://openrouter.ai/api/v1/chat/completions',
                                 data=json.dumps(body).encode(),
                                 headers={'Authorization': 'Bearer ' + KEY,
                                          'Content-Type': 'application/json'})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=90) as r:
                j = json.load(r)
            txt = j['choices'][0]['message']['content'].strip()
            line = next((l for l in txt.splitlines() if 'VERDICT:' in l), txt[:200])
            return name, line
        except Exception as e:
            if attempt == 2:
                return name, 'ERROR ' + str(e)[:120]

tasks = []
for f in sorted(os.listdir(SHOTS)):
    if not f.endswith('.png'):
        continue
    kind = 'mobile' if 'mobile' in f else 'desktop'
    tasks.append((f[:-4], os.path.join(SHOTS, f), kind))
tasks.append(('og', os.path.join(HERE, 'public', 'og.png'), 'desktop'))

with ThreadPoolExecutor(max_workers=6) as ex:
    results = list(ex.map(lambda t: ask(*t), tasks))

fails = 0
for name, verdict in results:
    print(name.ljust(28), verdict)
    if verdict.startswith('DEFECTS') or verdict.startswith('ERROR'):
        fails += 1
print('BATTERY:', 'FAIL' if fails else 'PASS', f'({len(results)} shots, {fails} flagged)')
sys.exit(1 if fails else 0)
