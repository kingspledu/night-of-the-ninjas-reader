import json
import os
from PIL import Image, ImageDraw

PROJ = r'C:\Users\고보민\.gemini\antigravity\scratch\night-of-the-ninjas-reader'
DATA_DIR = os.path.join(PROJ, 'data')
ASIDE_OUT = r'C:\Users\고보민\.aside\u\0\sessions\2026-12-28_M3WDq34jEanMtEOk\ninjas_novel_cons_out'
QA_DIR = r'C:\Users\고보민\.gemini\antigravity\brain\1c89d56b-fde0-43a4-933c-78a628c3bcd7\scratch'

for sub in ('characters', 'lineups', 'backgrounds'):
    os.makedirs(os.path.join(PROJ, 'assets', sub), exist_ok=True)

def main():
    cons = json.load(open(os.path.join(DATA_DIR, 'consistency_prompts.json'), encoding='utf-8'))['sheets']
    ready, missing = {}, []
    for sh in cons:
        sid = sh['id']
        sub = 'characters' if sh['type'] == 'character' else ('lineups' if sh['type'] == 'lineup' else 'backgrounds')
        src = None
        for ext in ('.webp', '.png', '.jpg'):
            cand = os.path.join(ASIDE_OUT, f'{sid}{ext}')
            if os.path.exists(cand) and os.path.getsize(cand) > 80000:
                src = cand
                break
        if not src:
            missing.append(sid)
            continue
        dst = os.path.join(PROJ, 'assets', sub, f'{sid}.jpg')
        im = Image.open(src).convert('RGB')
        if im.size != (1600, 900):
            im = im.resize((1600, 900), Image.Resampling.LANCZOS)
        im.save(dst, 'JPEG', quality=88, optimize=True)
        ready[sid] = f'assets/{sub}/{sid}.jpg'

    chars = json.load(open(os.path.join(DATA_DIR, 'characters.json'), encoding='utf-8'))['characters']
    bgs = json.load(open(os.path.join(DATA_DIR, 'backgrounds.json'), encoding='utf-8'))['backgrounds']
    for c in chars:
        c['image'] = f"assets/characters/{c['id']}.jpg"
    for b in bgs:
        b['image'] = f"assets/backgrounds/{b['id']}.jpg"

    lineups = [
        {'id': 'nn_lineup_novel_cast', 'title': 'Night of the Ninjas Cast 키 비교 라인업 (182cm → 122cm + Peanut)', 'image': 'assets/lineups/nn_lineup_novel_cast.jpg'}
    ]
    with open(os.path.join(DATA_DIR, 'consistency_bundle.js'), 'w', encoding='utf-8') as f:
        f.write('window.CONSISTENCY_DATA = ' + json.dumps({'characters': chars, 'lineups': lineups, 'backgrounds': bgs}, ensure_ascii=False) + ';\n')

    # Build single clean 14-sheet visual QA grid (4 cols x 4 rows)
    items = [(sh['id'] + ' ' + sh['name'], ready.get(sh['id'], '')) for sh in cons]
    tw, th, cols = 384, 216, 4
    rows = (len(items) + cols - 1) // cols
    canvas = Image.new('RGB', (cols * tw, rows * (th + 22)), (22, 24, 28))
    draw = ImageDraw.Draw(canvas)
    for i, (lbl, rel_p) in enumerate(items):
        full_p = os.path.join(PROJ, rel_p)
        if rel_p and os.path.exists(full_p):
            im = Image.open(full_p).convert('RGB').resize((tw, th), Image.Resampling.LANCZOS)
            r, c = divmod(i, cols)
            x, y = c * tw, r * (th + 22)
            canvas.paste(im, (x, y))
            draw.text((x + 6, y + th + 4), lbl[:44], fill=(235, 225, 200))
    qa_path = os.path.join(QA_DIR, 'nn_qa_consistency_14.jpg')
    canvas.save(qa_path, 'JPEG', quality=88, optimize=True)
    print(f'Converted {len(ready)}/14 new consistency sheets (Missing: {missing}). Total chars: {len(chars)}, bgs: {len(bgs)}. QA: {qa_path}')

if __name__ == '__main__':
    main()
