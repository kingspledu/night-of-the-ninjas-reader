import json
import os
import numpy as np
from PIL import Image, ImageDraw
from auto_crop_3x2 import find_art_bbox_3x2, find_split_band, to_exact_1x1

PROJ = r'C:\Users\고보민\.gemini\antigravity\scratch\night-of-the-ninjas-reader'
DATA_DIR = os.path.join(PROJ, 'data')
SHEETS_DIR = r'C:\Users\고보민\.aside\u\0\sessions\2026-12-29_6jEHgJwbUgUyuFiP\nn_v2_beat_out'
OUT_SCENES = os.path.join(PROJ, 'assets', 'scenes')
QA_OUT = r'C:\Users\고보민\.gemini\antigravity\brain\1c89d56b-fde0-43a4-933c-78a628c3bcd7\scratch\nn_v2_ch3_ch4_qa.jpg'

sheets = json.load(open(os.path.join(DATA_DIR, 'v2_beat_sheets.json'), encoding='utf-8'))['sheets']
done_sheets, done_scenes = 0, 0
for sh in sheets:
    raw_path = None
    for ext in ('.webp', '.png', '.jpg'):
        cand = os.path.join(SHEETS_DIR, f"{sh['sheet_id']}{ext}")
        if os.path.exists(cand) and os.path.getsize(cand) >= 102400:
            raw_path = cand
            break
    if not raw_path:
        continue
    im = Image.open(raw_path).convert('RGB')
    arr = np.array(im)
    l, t, r, b = find_art_bbox_3x2(arr)
    art = im.crop((l, t, r, b))
    aw, ah = art.size
    gray = np.array(art).mean(axis=2)
    v1_l, v1_r = find_split_band(gray.mean(axis=0), 1 / 3)
    v2_l, v2_r = find_split_band(gray.mean(axis=0), 2 / 3)
    h_t, h_b = find_split_band(gray.mean(axis=1), 1 / 2)
    x_ranges = [(0, v1_l), (v1_r, v2_l), (v2_r, aw)]
    y_ranges = [(0, h_t), (h_b, ah)]
    panels = [art.crop((xr[0], yr[0], xr[1], yr[1])) for yr in y_ranges for xr in x_ranges]

    for pi, sid in enumerate(sh['scene_ids']):
        sq = to_exact_1x1(panels[pi], 640)
        g = np.array(sq).mean(axis=2)
        if max((g[:4, :] > 248).mean(), (g[-4:, :] > 248).mean(), (g[:, :4] > 248).mean(), (g[:, -4:] > 248).mean()) > 0.96:
            sq = sq.crop((14, 14, 626, 626)).resize((640, 640), Image.Resampling.LANCZOS)
        sq.save(os.path.join(OUT_SCENES, f"{sid}.jpg"), 'JPEG', quality=88, optimize=True)
        done_scenes += 1
    done_sheets += 1

# Cache-bust ?v=5 on all scenes & ?v=934 in index.html
scenes = json.load(open(os.path.join(DATA_DIR, 'scenes.json'), encoding='utf-8'))['scenes']
man = {sc['scene_id']: f"assets/scenes/{sc['scene_id']}.jpg?v=5" for sc in scenes}
with open(os.path.join(DATA_DIR, 'illustrations_manifest.js'), 'w', encoding='utf-8') as f:
    f.write('window.ILLUSTRATIONS_MANIFEST = ' + json.dumps(man, ensure_ascii=False) + ';\n')
idx_p = os.path.join(PROJ, 'index.html')
idx = open(idx_p, encoding='utf-8').read()
idx = idx.replace('data/illustrations_manifest.js?v=933', 'data/illustrations_manifest.js?v=934')
open(idx_p, 'w', encoding='utf-8').write(idx)

# Build 16-scene chronological visual QA sheet covering ALL 8 beats of Ch.3 + 4 beats of Ch.4 + 4 beats of Ch.9!
sample_ids = [
    's172','s176','s179','s196',
    's215','s231','s234','s238',
    's256','s268','s280','s296',
    's803','s818','s845','s854'
]
tile, cols, rows = 320, 4, 4
grid = Image.new('RGB', (cols * tile, rows * (tile + 24)), (22, 24, 28))
draw = ImageDraw.Draw(grid)
sc_map = {sc['scene_id']: sc for sc in scenes}
for k, sid in enumerate(sample_ids):
    im = Image.open(os.path.join(OUT_SCENES, f'{sid}.jpg')).convert('RGB').resize((tile, tile), Image.Resampling.LANCZOS)
    r, c = divmod(k, cols)
    x, y = c * tile, r * (tile + 24)
    grid.paste(im, (x, y))
    draw.text((x + 6, y + tile + 4), f"{sid} | {sc_map[sid].get('beat_id','')[:32]}", fill=(235, 225, 200))
grid.save(QA_OUT, 'JPEG', quality=88, optimize=True)

print(f"Cropped {done_sheets}/{len(sheets)} v2 Beat-Pure sheets ({done_scenes} scenes) + ?v=5 cache-bust! QA: {QA_OUT}")
