import os, json
import numpy as np
from PIL import Image, ImageDraw

PROJ = r'C:\Users\고보민\.gemini\antigravity\scratch\night-of-the-ninjas-reader'
DATA_DIR = os.path.join(PROJ, 'data')
SCENES_DIR = os.path.join(PROJ, 'assets', 'scenes')
QA_OUT = r'C:\Users\고보민\.gemini\antigravity\brain\1c89d56b-fde0-43a4-933c-78a628c3bcd7\scratch\nn_final_scenes_qa.jpg'

def run_qa():
    scenes = json.load(open(os.path.join(DATA_DIR, 'scenes.json'), encoding='utf-8'))['scenes']
    missing, wrong_size, white_bleed, dup_angles = [], [], [], []
    prev_angle = None
    for sc in scenes:
        sid = sc['scene_id']
        ang = sc.get('camera_angle')
        if prev_angle is not None and ang == prev_angle:
            dup_angles.append((sid, ang))
        prev_angle = ang
        p = os.path.join(SCENES_DIR, f'{sid}.jpg')
        if not os.path.exists(p) or os.path.getsize(p) < 8000:
            missing.append(sid)
            continue
        im = Image.open(p).convert('RGB')
        if im.size != (640, 640):
            wrong_size.append((sid, im.size))
        gray = np.array(im).mean(axis=2)
        if max((gray[:4, :] > 248).mean(), (gray[-4:, :] > 248).mean(), (gray[:, :4] > 248).mean(), (gray[:, -4:] > 248).mean()) > 0.96:
            white_bleed.append(sid)

    # Auto-trim any edge white bleed slivers cleanly
    if white_bleed:
        for sid in white_bleed:
            p = os.path.join(SCENES_DIR, f'{sid}.jpg')
            im = Image.open(p).convert('RGB')
            w, h = im.size
            im.crop((14, 14, w - 14, h - 14)).resize((640, 640), Image.Resampling.LANCZOS).save(p, 'JPEG', quality=88, optimize=True)
        print(f"Auto-trimmed {len(white_bleed)} edge slivers: {white_bleed[:10]}")

    idx_html = open(os.path.join(PROJ, 'index.html'), encoding='utf-8').read()
    has_manifest = 'data/illustrations_manifest.js?v=930' in idx_html

    n = len(scenes)
    sample_indices = [int(i * (n - 1) / 23) for i in range(24)]
    tile, cols, rows = 320, 6, 4
    sheet = Image.new('RGB', (cols * tile, rows * (tile + 24)), (24, 24, 28))
    draw = ImageDraw.Draw(sheet)
    for k, si in enumerate(sample_indices):
        sid = scenes[si]['scene_id']
        p = os.path.join(SCENES_DIR, f'{sid}.jpg')
        if os.path.exists(p):
            im = Image.open(p).convert('RGB').resize((tile, tile), Image.Resampling.LANCZOS)
            r, c = divmod(k, cols)
            x, y = c * tile, r * (tile + 24)
            sheet.paste(im, (x, y))
            draw.text((x + 6, y + tile + 4), f"{sid} | Ch.{scenes[si]['book_page']} | {scenes[si].get('camera_angle','')[:18]}", fill=(235, 225, 200))
    sheet.save(QA_OUT, 'JPEG', quality=88, optimize=True)

    print(f"Total scenes: {len(scenes)}")
    print(f"Missing/tiny: {len(missing)} {missing[:10]}")
    print(f"Wrong size (!=640x640): {len(wrong_size)} {wrong_size[:10]}")
    print(f"Consecutive duplicate camera angles: {len(dup_angles)} {dup_angles[:10]}")
    print(f"index.html manifest ref intact: {has_manifest}")
    print(f"Visual QA sheet saved: {QA_OUT}")

if __name__ == '__main__':
    run_qa()
