import os
import json
import numpy as np
from PIL import Image

PROJ = r'C:\Users\고보민\.gemini\antigravity\scratch\night-of-the-ninjas-reader'
DATA_DIR = os.path.join(PROJ, 'data')
SHEETS_DIR = r'C:\Users\고보민\.aside\u\0\sessions\2026-12-28_M3WDq34jEanMtEOk\nn_fix_bg_3x2_out'
OUT_SCENES = os.path.join(PROJ, 'assets', 'scenes')

from auto_crop_3x2 import find_art_bbox_3x2, find_split_band, to_exact_1x1


def main():
    sheets = json.load(open(os.path.join(DATA_DIR, 'fix_bg_sheets_3x2.json'), encoding='utf-8'))['sheets']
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
            # Check edge white bleed immediately & trim if needed
            g = np.array(sq).mean(axis=2)
            if max((g[:4, :] > 248).mean(), (g[-4:, :] > 248).mean(), (g[:, :4] > 248).mean(), (g[:, -4:] > 248).mean()) > 0.96:
                sq = sq.crop((14, 14, 626, 626)).resize((640, 640), Image.Resampling.LANCZOS)
            sq.save(os.path.join(OUT_SCENES, f"{sid}.jpg"), 'JPEG', quality=88, optimize=True)
            done_scenes += 1
        done_sheets += 1

    print(f"Overwrote {done_sheets}/{len(sheets)} fix sheets ({done_scenes} mismatched scenes replaced cleanly)!")


if __name__ == '__main__':
    main()
