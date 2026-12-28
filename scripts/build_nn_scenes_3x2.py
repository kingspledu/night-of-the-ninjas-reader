import json
import os
import re

PROJ = r'C:\Users\고보민\.gemini\antigravity\scratch\night-of-the-ninjas-reader'
DATA_DIR = os.path.join(PROJ, 'data')
ASIDE_PWD = r'C:\Users\고보민\.aside\u\0\sessions\2026-12-28_M3WDq34jEanMtEOk'

# Ultra-Dynamic Cinematic Camera Angles (8 distinct angles, 0% consecutive duplicates)
ANGLES = [
    ("extreme_low_angle_heroic", "dramatic extreme low-angle 24mm anamorphic film shot looking steeply upward with towering silhouettes and strong depth"),
    ("sweeping_wide_establishing", "sweeping wide cinematic 24mm establishing shot with deep atmospheric perspective, moonlight beams and layered foreground"),
    ("dynamic_over_the_shoulder", "tense cinematic over-the-shoulder 50mm tracking shot framing foreground silhouette and focal action ahead"),
    ("dramatic_high_angle_birds_eye", "vertiginous high-angle overhead 28mm bird's-eye cinematic shot looking steeply down into the scene"),
    ("dynamic_diagonal_action_tilt", "kinetic diagonal action 35mm motion-charged composition with dynamic leading lines and shallow depth"),
    ("intimate_macro_closeup", "razor-sharp intimate 85mm macro close-up shot with creamy bokeh, capturing eyes, hands, or key story object"),
    ("rimlit_backlit_silhouette", "moody silver-moonlight or candle-backlit 50mm silhouette shot with luminous glowing rim light and drifting mist"),
    ("dutch_angle_suspense", "subtle 15-degree Dutch-tilt 35mm suspense cinema shot amplifying nocturnal mystery and urgency"),
]

SANITIZE_RULES = [
    (r'\bkill(?:ed|ing|s)?\b', 'capture'),
    (r'\bdead\b', 'still'),
    (r'\bdie(?:d|s)?\b', 'fall'),
    (r'\bfreezing to death\b', 'shivering intensely in the icy cold'),
    (r'\bblood(?:y)?\b', 'muddy'),
    (r'\bsword(?:s)?\b', 'sheathed katana'),
    (r'\bstab(?:bed|bing)?\b', 'strike'),
    (r'\bfight(?:ing)?\b', 'confronting'),
    (r'\battack(?:ed|ing)?\b', 'approaching swiftly'),
]

def sanitize_text(t):
    s = t
    for pat, repl in SANITIZE_RULES:
        s = re.sub(pat, repl, s, flags=re.I)
    return s

def wardrobe_state_note(ch_num, text):
    """Exact 4-stage Jack & Annie wardrobe & Peanut state continuity across Ch.1-10."""
    tl = text.lower()
    if ch_num <= 3:
        return "Jack & Annie dry, hoodies down; Jack wears navy pullover hoodie, long khaki pants, tan backpack, sneakers; Annie wears sage-green pullover hoodie with front kangaroo pouch, blue jeans, white sneakers"
    if ch_num == 4:
        if any(k in tl for k in ('stream', 'water', 'cross', 'icy', 'wade', 'stepped')):
            return "Jack & Annie crossing icy stream at night, lower pants and sneakers soaked wet, tiny brown mouse Peanut peeking from Annie's sage-green sweatshirt front pouch"
        return "Jack & Annie dry-to-damp at night, hoodies down, tiny brown mouse Peanut tucked safely in Annie's sage-green sweatshirt front pouch"
    if ch_num in (5, 6):
        return "Jack & Annie with damp muddy sneakers and damp cuffs from stream crossing, hoodies down; Peanut peeking from Annie's sage-green sweatshirt front pouch"
    if ch_num == 7:
        return "BOTH Jack (navy hoodie) and Annie (sage-green hoodie) have their sweatshirt hoods pulled tightly up over their heads with drawstrings tied snug like ninjas hiding in the dark; Peanut tucked in Annie's pouch"
    if ch_num == 8:
        if any(k in tl for k in ('pulled off', 'hood', 'peanut climbed', 'bridge', 'follow')):
            return "Jack soaking wet and dripping from falling into the icy stream, glasses damp, BOTH Jack and Annie with their sweatshirt hoods pulled back OFF their heads; tiny mouse Peanut darting ahead on ground"
        return "Jack drenched wet in the rushing icy stream (navy hoodie & khaki pants soaked), Annie anxious on rocky bank in sage-green hoodie"
    if ch_num == 9:
        return "Jack still damp from stream fall, both Jack and Annie with hoods down, carefully balancing along narrow fallen tree branch over rushing stream following tiny brown mouse Peanut"
    # Ch. 10
    if any(k in tl for k in ('sock', 'bed', 'sneaker', 'sleep', 'night-night', 'pouch', 'note')):
        return "Inside warm tree house: Annie holding her white sock tucked around tiny brown mouse Peanut as a cozy bed on the glowing M on wooden floor, Morgan's note beside Peanut; Jack holding glowing clear moonstone"
    return "Back inside Frog Creek Magic Tree House at twilight, Jack putting glowing moonstone into khaki pocket and shoulder-strapping tan backpack, Annie in sage-green hoodie and jeans"

def pick_bg_and_chars(ch_num, text, chars_map, bgs_map):
    tl = text.lower()

    # Background selection
    if ch_num in (1, 10) or any(k in tl for k in ('tree house', 'frog creek', 'rope ladder', 'glowing m', 'oak tree', 'morgan')):
        bg_id = 'nn_bg01_treehouse_woods'
    elif ch_num == 6 or any(k in tl for k in ('cave', 'candle', 'master', 'tatami', 'mat', 'moonstone')):
        bg_id = 'nn_bg05_master_cave'
    elif ch_num == 8 or any(k in tl for k in ('stream', 'icy water', 'rapids', 'current', 'knee', 'wade', 'splash')):
        bg_id = 'nn_bg03_icy_stream'
    elif ch_num == 9 and any(k in tl for k in ('branch', 'bridge', 'log', 'balance', 'cross')):
        bg_id = 'nn_bg06_samurai_valley_bridge'
    elif any(k in tl for k in ('samurai', 'torch', 'armor', 'bamboo armor', 'valley', 'warrior')):
        bg_id = 'nn_bg06_samurai_valley_bridge'
    elif ch_num == 5 or any(k in tl for k in ('hillside', 'climb', 'rocky', 'mountain', 'steep', 'slope')):
        bg_id = 'nn_bg04_rocky_hillside'
    elif any(k in tl for k in ('bamboo', 'darkness', 'shadow')):
        bg_id = 'bg_iga_mountain_ninja_village' if 'bg_iga_mountain_ninja_village' in bgs_map else 'nn_bg02_pine_forest_night'
    else:
        bg_id = 'nn_bg02_pine_forest_night'

    # Character selection
    cids = []
    if any(k in tl for k in ('jack', 'glasses', 'notebook', 'backpack', 'pack', 'he ', 'his ')):
        cids.append('nn_c01_jack')
    if any(k in tl for k in ('annie', 'she ', 'her ', 'pouch', 'sock')):
        cids.append('nn_c02_annie')
    if any(k in tl for k in ('peanut', 'mouse', 'squeak')):
        cids.append('nn_c03_peanut')
    if any(k in tl for k in ('master', 'voice', 'moonstone')) and ch_num in (5, 6, 9):
        cids.append('nn_c06_ninja_master')
    if any(k in tl for k in ('tall ninja', 'two ninjas', 'ninjas', 'ninja')):
        cids.append('nn_c04_tall_ninja')
    if any(k in tl for k in ('short ninja', 'two ninjas', 'ninjas')):
        cids.append('nn_c05_short_ninja')
    if any(k in tl for k in ('samurai', 'warrior', 'armor', 'torch')) and 'samurai_warrior' in chars_map:
        cids.append('samurai_warrior')
    if 'morgan' in tl and ch_num in (1, 2, 10):
        cids.append('nn_c07_morgan')

    if not cids:
        cids = ['nn_c01_jack', 'nn_c02_annie']
    # Deduplicate and keep up to 3
    uniq = []
    for c in cids:
        if c in chars_map and c not in uniq:
            uniq.append(c)
    return bg_id, uniq[:3]

def main():
    book = json.load(open(os.path.join(DATA_DIR, 'book_text.json'), encoding='utf-8'))
    chars = json.load(open(os.path.join(DATA_DIR, 'characters.json'), encoding='utf-8'))['characters']
    bgs = json.load(open(os.path.join(DATA_DIR, 'backgrounds.json'), encoding='utf-8'))['backgrounds']
    chars_map = {c['id']: c for c in chars}
    bgs_map = {b['id']: b for b in bgs}

    scenes = []
    prev_angle = None
    idx = 0
    for pg in book['pages']:
        ch_num = pg['book_page']
        ch_title = pg['chapter']
        for sobj in pg['sentences']:
            idx += 1
            sid = f's{idx:03d}'
            raw_text = sobj['text']
            orig_page = sobj['orig_page']
            bg_id, cids = pick_bg_and_chars(ch_num, raw_text, chars_map, bgs_map)

            # Dynamic non-repeating cinematic camera angle
            ang_i = (idx * 5 + ch_num * 3) % len(ANGLES)
            ang_name, ang_desc = ANGLES[ang_i]
            if ang_name == prev_angle:
                ang_name, ang_desc = ANGLES[(ang_i + 1) % len(ANGLES)]
            prev_angle = ang_name

            clean_s = sanitize_text(raw_text)
            w_note = wardrobe_state_note(ch_num, raw_text)
            char_tokens = '; '.join(chars_map[c]['prompt_token'] for c in cids)
            bg_token = bgs_map[bg_id]['prompt_token']

            panel_prompt = (
                f"{ang_desc}; story moment: \"{clean_s[:160]}\"; "
                f"wardrobe/state: {w_note}; "
                f"characters: {char_tokens[:260]}; setting: {bg_token[:180]}."
            )
            scenes.append({
                'index': idx,
                'scene_id': sid,
                'chapter': ch_title,
                'book_page': ch_num,
                'orig_page': orig_page,
                'text': raw_text,
                'camera_angle': ang_name,
                'background_id': bg_id,
                'character_ids': cids,
                'panel_prompt': panel_prompt,
            })

    for i in range(1, len(scenes)):
        assert scenes[i]['camera_angle'] != scenes[i - 1]['camera_angle'], f'Dup angle at {i}'

    with open(os.path.join(DATA_DIR, 'scenes.json'), 'w', encoding='utf-8') as f:
        json.dump({'count': len(scenes), 'scenes': scenes}, f, ensure_ascii=False, indent=2)

    positions = ['Top-Left', 'Top-Center', 'Top-Right', 'Bottom-Left', 'Bottom-Center', 'Bottom-Right']
    sheets = []
    for s_i in range(0, len(scenes), 6):
        chunk = scenes[s_i:s_i + 6]
        sh_num = s_i // 6 + 1
        sh_id = f'sheet3x2_{sh_num:03d}'
        lines = []
        for pi in range(6):
            sc = chunk[pi] if pi < len(chunk) else chunk[-1]
            lines.append(f"[{positions[pi]}] {sc['panel_prompt']}")
        prompt = (
            "16:9 horizontal storyboard layout strictly divided into TWO regions: "
            "LEFT 84% contains a 3-column by 2-row grid of 6 equal 1:1 square cinematic live-action film panels separated by thin clean pure-white (#FFFFFF) divider lines; "
            "RIGHT 16% is a completely empty pure-white (#FFFFFF) blank margin with zero artwork, zero text, zero borders. "
            "Every panel is an ultra-realistic 35mm Kodak live-action cinema still with bold dynamic camera perspective, dramatic nocturnal lighting, authentic Sengoku Japan & Frog Creek realism, zero text, zero speech bubbles, zero anime: "
            + " ".join(lines)
        )
        sheets.append({
            'sheet_id': sh_id,
            'sheet_index': sh_num,
            'scene_ids': [sc['scene_id'] for sc in chunk],
            'angles': [sc['camera_angle'] for sc in chunk],
            'prompt': prompt,
        })

    out_sh = {'count': len(sheets), 'sheets': sheets}
    with open(os.path.join(DATA_DIR, 'scene_sheets_3x2.json'), 'w', encoding='utf-8') as f:
        json.dump(out_sh, f, ensure_ascii=False, indent=2)
    if os.path.exists(ASIDE_PWD):
        with open(os.path.join(ASIDE_PWD, 'ninjas_novel_sheets_3x2.json'), 'w', encoding='utf-8') as f:
            json.dump(out_sh, f, ensure_ascii=False, indent=2)

    print(f"Built {len(scenes)} Night of the Ninjas scenes (0 dup angles) -> {len(sheets)} 3x2 sheets staged to Aside PWD!")

if __name__ == '__main__':
    main()
