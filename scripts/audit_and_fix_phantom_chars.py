import json
import os
import re
from collections import Counter

PROJ = r'C:\Users\고보민\.gemini\antigravity\scratch\night-of-the-ninjas-reader'
DATA_DIR = os.path.join(PROJ, 'data')
ASIDE_PWD = r'C:\Users\고보민\.aside\u\0\sessions\2026-12-28_M3WDq34jEanMtEOk'

scenes_data = json.load(open(os.path.join(DATA_DIR, 'scenes.json'), encoding='utf-8'))
scenes = scenes_data['scenes']
chars_map = {c['id']: c for c in json.load(open(os.path.join(DATA_DIR, 'characters.json'), encoding='utf-8'))['characters']}

def ninjas_present(idx):
    return (179 <= idx <= 186) or (215 <= idx <= 221) or (233 <= idx <= 395) or (415 <= idx <= 431)

def master_present(idx):
    return (428 <= idx <= 504) or (806 <= idx <= 845)

def samurai_present(idx):
    return 606 <= idx <= 636

def strict_absent_guard(idx):
    absent = []
    if not ninjas_present(idx):
        absent.append("NO masked ninjas")
    if not master_present(idx):
        absent.append("NO Ninja Master")
    if not samurai_present(idx):
        absent.append("NO samurai warriors")
    absent.append("NO Morgan")
    return "STRICTLY ONLY Jack and Annie (and tiny mouse Peanut if present) — " + ", ".join(absent) + " ANYWHERE in the frame"

def clean_book_mentions(text, idx):
    """Avoid triggering Flow into drawing real ninjas/samurai when characters only read or mention the word 'ninja'/'samurai'."""
    s = text
    if not ninjas_present(idx):
        s = re.sub(r'\bninja\s+book\b', 'old illustrated hardcover book', s, flags=re.I)
        s = re.sub(r'\bninjas?\b', 'shadowy figures from the book', s, flags=re.I)
    if not master_present(idx):
        s = re.sub(r'\bninja\s+master\b', 'mysterious teacher from the book', s, flags=re.I)
        s = re.sub(r'\bmaster\b', 'wise teacher', s, flags=re.I)
    if not samurai_present(idx):
        s = re.sub(r'\bsamurais?\b', 'distant unseen warriors', s, flags=re.I)
    return s

phantom_scenes = []
for sc in scenes:
    idx = sc['index']
    cids = list(sc.get('character_ids', []))
    prompt = sc.get('panel_prompt', '')

    has_bad_ninja = (not ninjas_present(idx)) and (
        'nn_c04_tall_ninja' in cids or 'nn_c05_short_ninja' in cids
        or bool(re.search(r'\bninja\b|\bshinobi\b', prompt, re.I))
    )
    has_bad_master = (not master_present(idx)) and (
        'nn_c06_ninja_master' in cids
        or bool(re.search(r'\bninja master\b', prompt, re.I))
    )
    has_bad_samurai = (not samurai_present(idx)) and (
        'samurai_warrior' in cids
        or bool(re.search(r'\bsamurai\b', prompt, re.I))
    )

    if has_bad_ninja or has_bad_master or has_bad_samurai:
        # Filter character_ids strictly to actually present characters
        new_cids = []
        for c in cids:
            if c in ('nn_c04_tall_ninja', 'nn_c05_short_ninja') and not ninjas_present(idx):
                continue
            if c == 'nn_c06_ninja_master' and not master_present(idx):
                continue
            if c == 'samurai_warrior' and not samurai_present(idx):
                continue
            if c == 'nn_c07_morgan':
                continue
            new_cids.append(c)
        if not new_cids:
            new_cids = ['nn_c01_jack', 'nn_c02_annie']
        if 'nn_c01_jack' not in new_cids and 'nn_c02_annie' not in new_cids:
            new_cids = ['nn_c01_jack', 'nn_c02_annie'] + new_cids

        sc['character_ids'] = new_cids[:3]

        # Rebuild panel_prompt cleanly preserving its verified STRICT LOCATION & camera angle
        # Strip old characters/story-moment ninja words and replace with safe clean version + strict absence guard
        p_clean = clean_book_mentions(prompt, idx)
        # Replace characters: ... tail cleanly
        char_toks = '; '.join(chars_map[c]['prompt_token'] for c in sc['character_ids'] if c in chars_map)
        guard = strict_absent_guard(idx)
        if 'characters:' in p_clean:
            p_clean = p_clean.split('characters:')[0].strip()
        sc['panel_prompt'] = f"{p_clean} {guard}; characters: {char_toks[:240]}."
        phantom_scenes.append(sc)

with open(os.path.join(DATA_DIR, 'scenes.json'), 'w', encoding='utf-8') as f:
    json.dump({'count': len(scenes), 'scenes': scenes}, f, ensure_ascii=False, indent=2)

positions = ['Top-Left', 'Top-Center', 'Top-Right', 'Bottom-Left', 'Bottom-Center', 'Bottom-Right']
sheets = []
for i in range(0, len(phantom_scenes), 6):
    chunk = phantom_scenes[i:i + 6]
    sh_num = i // 6 + 1
    sh_id = f'phantom_fix_{sh_num:03d}'
    lines = []
    for pi in range(6):
        sc = chunk[pi] if pi < len(chunk) else chunk[-1]
        lines.append(f"[{positions[pi]}] {sc['panel_prompt']}")
    prompt = (
        "16:9 horizontal storyboard layout strictly divided into TWO regions: "
        "LEFT 84% contains a 3-column by 2-row grid of 6 equal 1:1 square cinematic live-action film panels separated by thin clean pure-white (#FFFFFF) divider lines; "
        "RIGHT 16% is a completely empty pure-white (#FFFFFF) blank margin with zero artwork, zero text, zero borders. "
        "CRITICAL CHARACTER RULE: DO NOT draw any masked ninjas or samurai warriors in any panel that says NO masked ninjas / NO samurai warriors — show ONLY Jack and Annie (and tiny mouse Peanut) in their exact location. "
        "Ultra-realistic 35mm Kodak live-action cinema still, zero text, zero speech bubbles, zero anime: "
        + " ".join(lines)
    )
    sheets.append({
        'sheet_id': sh_id,
        'sheet_index': sh_num,
        'scene_ids': [sc['scene_id'] for sc in chunk],
        'prompt': prompt,
    })

out = {'count': len(sheets), 'phantom_scenes': len(phantom_scenes), 'sheets': sheets}
with open(os.path.join(DATA_DIR, 'phantom_fix_sheets.json'), 'w', encoding='utf-8') as f:
    json.dump(out, f, ensure_ascii=False, indent=2)
if os.path.exists(ASIDE_PWD):
    with open(os.path.join(ASIDE_PWD, 'nn_phantom_fix_sheets.json'), 'w', encoding='utf-8') as f:
        json.dump(out, f, ensure_ascii=False, indent=2)

by_ch = Counter(sc['book_page'] for sc in phantom_scenes)
print(f"Found {len(phantom_scenes)} phantom-character scenes -> {len(sheets)} 3x2 fix sheets staged!")
for ch in sorted(by_ch):
    print(f"  Ch.{ch:02d}: {by_ch[ch]:3d} scenes")
