import json
import os
import re

PROJ = r'C:\Users\고보민\.gemini\antigravity\scratch\night-of-the-ninjas-reader'
DATA_DIR = os.path.join(PROJ, 'data')
ASIDE_PWD = r'C:\Users\고보민\.aside\u\0\sessions\2026-12-28_M3WDq34jEanMtEOk'

scenes_data = json.load(open(os.path.join(DATA_DIR, 'scenes.json'), encoding='utf-8'))
scenes = scenes_data['scenes']
chars_map = {c['id']: c for c in json.load(open(os.path.join(DATA_DIR, 'characters.json'), encoding='utf-8'))['characters']}
bgs_map = {b['id']: b for b in json.load(open(os.path.join(DATA_DIR, 'backgrounds.json'), encoding='utf-8'))['backgrounds']}

ANGLES_MAP = {
    "extreme_low_angle_heroic": "dramatic extreme low-angle 24mm anamorphic film shot looking steeply upward with towering silhouettes and strong depth",
    "sweeping_wide_establishing": "sweeping wide cinematic 24mm establishing shot with deep atmospheric perspective, moonlight beams and layered foreground",
    "dynamic_over_the_shoulder": "tense cinematic over-the-shoulder 50mm tracking shot framing foreground silhouette and focal action ahead",
    "dramatic_high_angle_birds_eye": "vertiginous high-angle overhead 28mm bird's-eye cinematic shot looking steeply down into the scene",
    "dynamic_diagonal_action_tilt": "kinetic diagonal action 35mm motion-charged composition with dynamic leading lines and shallow depth",
    "intimate_macro_closeup": "razor-sharp intimate 85mm macro close-up shot with creamy bokeh, capturing eyes, hands, or key story object",
    "rimlit_backlit_silhouette": "moody silver-moonlight or candle-backlit 50mm silhouette shot with luminous glowing rim light and drifting mist",
    "dutch_angle_suspense": "subtle 15-degree Dutch-tilt 35mm suspense cinema shot amplifying nocturnal mystery and urgency",
}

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
def sanitize(t):
    for p, r in SANITIZE_RULES:
        t = re.sub(p, r, t, flags=re.I)
    return t

def ground_truth_location(idx):
    """Exact 100% verified narrative location timeline for Night of the Ninjas (s001..s930)."""
    # Ch.1 (s001..s097)
    if idx <= 54:
        return ('nn_bg01_treehouse_woods',
                'EXTERIOR of Pennsylvania Frog Creek woods at dusky twilight, tall oak trees and wooden Magic Tree House high in branches with hanging rope ladder')
    if idx <= 97:
        return ('nn_bg01_treehouse_woods',
                'COZY INTERIOR of the wooden Magic Tree House in Frog Creek woods at twilight, wooden plank walls, small square window, scattered antique books and glowing letter M on wooden floor (NO Morgan present, only Jack, Annie, and tiny mouse Peanut)')
    # Ch.2 (s098..s168) — ENTIRE chapter is INSIDE the Magic Tree House
    if idx <= 168:
        return ('nn_bg01_treehouse_woods',
                'INTERIOR of the wooden Magic Tree House at twilight/night, wooden plank walls and window, Jack and Annie examining open ninja book and Morgan note on wooden floor, tiny mouse Peanut in Annie pouch (tree house spins at end of chapter)')
    # Ch.3 (s169..s239) — ENTIRE chapter is INSIDE the Magic Tree House in Ancient Japan
    if idx <= 239:
        return ('nn_bg01_treehouse_woods',
                'INTERIOR of the wooden Magic Tree House perched in a white-blossomed tree in moonlit Ancient Japan at night, looking out the square wooden window into misty dark pines, pulling up the rope ladder as two masked ninjas climb into the wooden tree house')
    # Ch.4 (s240..s355)
    if idx <= 306:
        return ('nn_bg01_treehouse_woods',
                'INTERIOR of the wooden Magic Tree House at night in Ancient Japan, two silent masked ninjas (tall & short) standing inside with Jack and Annie, tossing the rope ladder out the window and descending down the rope ladder')
    if idx <= 319:
        return ('nn_bg02_pine_forest_night',
                'EXTERIOR moonlit ancient Japanese mountain pine forest at night, mist drifting between tall mossy cedar and pine trunks, ninjas leading Jack and Annie silently along dark forest path')
    if idx <= 355:
        return ('nn_bg03_icy_stream',
                'EXTERIOR wide rushing icy Japanese mountain stream at night under silver moonlight, foaming cold white rapids swirling around wet granite boulders, tall & short ninjas wading across stream carrying Jack and Annie on their shoulders')
    # Ch.5 (s356..s421)
    if idx <= 418:
        return ('nn_bg04_rocky_hillside',
                'EXTERIOR steep rocky Japanese mountain hillside at night under cool moonlight, jagged mossy stones and twisted pines, Jack and Annie climbing breathlessly behind the ninjas with distant samurai torches visible far down in the dark valley')
    if idx <= 421:
        return ('nn_bg05_master_cave',
                'ENTRANCE and INTERIOR of a secluded rocky Japanese mountain cave at night, warm flickering candlelight glowing from inside the dark stone cave where the Ninja Master awaits')
    # Ch.6 (s422..s508) — ENTIRE chapter is INSIDE the Candlelit Cave
    if idx <= 508:
        return ('nn_bg05_master_cave',
                'INTERIOR of the Ninja Master secluded stone mountain cave at night, warmly lit by flickering beeswax candles on iron holders, woven tatami mat on stone floor, deep dramatic shadows on rough rock walls (strictly INSIDE the cave)')
    # Ch.7 (s509..s610)
    if idx <= 535:
        return ('nn_bg04_rocky_hillside',
                'EXTERIOR rocky Japanese mountain hillside outside the cave at night under moonlight, Jack and Annie pulling their sweatshirt hoods up tightly and tying the drawstrings like ninjas')
    if idx <= 595:
        return ('nn_bg02_pine_forest_night',
                'EXTERIOR dark moonlit ancient Japanese mountain pine forest at night, Jack and Annie with hoods pulled up tightly creeping eastward through shadowy pines and mist')
    if idx <= 610:
        return ('nn_bg04_rocky_hillside',
                'EXTERIOR rocky moonlit Japanese mountain ridge overlooking dark trail, Jack and Annie with hoods up crouching behind mossy boulders as a samurai warrior in shining bamboo armor passes nearby')
    # Ch.8 (s611..s719)
    if idx <= 647:
        return ('nn_bg04_rocky_hillside',
                'EXTERIOR rocky moonlit Japanese mountain hillside, Jack and Annie pressed completely still against a large mossy boulder hiding in shadows until the samurai warrior moves away')
    if idx <= 710:
        return ('nn_bg03_icy_stream',
                'EXTERIOR wide rushing icy Japanese mountain stream at night under silver moonlight, Jack stepping into cold foaming water and getting soaked, pulling hoods off on rocky wet shore, tiny mouse Peanut leaping out and darting along the stream bank')
    if idx <= 719:
        return ('nn_bg06_samurai_valley_bridge',
                'EXTERIOR narrow moonlit fallen pine tree branch spanning across a rushing icy Japanese mountain gorge at night, tiny brown mouse Peanut scampering across the narrow branch bridge')
    # Ch.9 (s720..s858)
    if idx <= 769:
        return ('nn_bg06_samurai_valley_bridge',
                'EXTERIOR narrow moonlit fallen pine tree branch bridging high over foaming icy mountain rapids at night, Jack and Annie carefully balancing and crossing the narrow branch bridge like Peanut')
    if idx <= 799:
        return ('nn_bg01_treehouse_woods',
                'EXTERIOR moonlit Japanese pine woods at night with the wooden Magic Tree House silhouetted high in a tree and rope ladder hanging down, distant samurai torches flickering through trees as Jack and Annie scramble up the rope ladder')
    if idx <= 858:
        return ('nn_bg01_treehouse_woods',
                'INTERIOR of the wooden Magic Tree House at night in Japan, the wise Ninja Master waiting inside holding tiny mouse Peanut and handing the glowing clear moonstone to Jack before swinging down the rope ladder as the tree house begins to spin')
    # Ch.10 (s859..s930)
    if idx <= 912:
        return ('nn_bg01_treehouse_woods',
                'COZY INTERIOR of the wooden Magic Tree House back in Frog Creek woods at twilight, Jack holding glowing moonstone and putting it in pocket, Annie tucking Peanut into her white sock beside Morgan note on the glowing M on wooden floor')
    return ('nn_bg01_treehouse_woods',
            'EXTERIOR Frog Creek woods at twilight, Jack and Annie climbing down the rope ladder from the oak tree house and running silently home through leafy twilight woods')

def wardrobe_state(ch_num, idx, text):
    tl = text.lower()
    if idx <= 319:
        return "Jack & Annie dry, hoodies down; Jack wears navy pullover hoodie, long khaki pants, tan backpack, sneakers; Annie wears sage-green pullover hoodie with front kangaroo pouch, blue jeans, white sneakers"
    if idx <= 508:
        return "Jack & Annie with damp muddy sneakers and damp cuffs from stream crossing, hoodies down; tiny brown mouse Peanut peeking from Annie's sage-green sweatshirt front pouch"
    if idx <= 647:
        return "BOTH Jack (navy hoodie) and Annie (sage-green hoodie) have their sweatshirt hoods pulled tightly up over their heads with drawstrings tied snug like ninjas; Peanut tucked in Annie's pouch"
    if idx <= 685:
        return "Jack drenched wet from falling into the icy stream, glasses damp; Jack & Annie pulling their sweatshirt hoods OFF on rocky stream bank"
    if idx <= 858:
        return "Jack still damp from stream fall, BOTH Jack and Annie with hoodies down; tiny brown mouse Peanut leading them across branch bridge and back into the tree house"
    if idx <= 912:
        return "Back inside warm Frog Creek Magic Tree House: Annie tucking Peanut into her white sock as a tiny bed on the glowing M on wooden floor; Jack holding clear glowing moonstone"
    return "Back in Frog Creek woods at twilight, Jack wearing tan backpack and navy hoodie, Annie in sage-green hoodie and blue jeans, running silently home"

mismatched = []
reasons = {}

for sc in scenes:
    idx = sc['index']
    ch = sc['book_page']
    exp_bg, loc_desc = ground_truth_location(idx)
    old_bg = sc['background_id']
    old_chars = sc.get('character_ids', [])

    # Check if background mismatched OR Morgan physically hallucinated OR tree house interior wrongly rendered as exterior forest
    bad_bg = (old_bg != exp_bg)
    bad_morgan = ('nn_c07_morgan' in old_chars)  # Morgan is missing throughout the entire book!
    # Also in Ch.1 (s055..s097), Ch.2 (s098..s168), Ch.3 (s169..s239), Ch.4 (s240..s306), Ch.9 (s800..s858): check if prompt lacked INTERIOR emphasis
    need_interior = (idx in range(98, 307) or idx in range(800, 859)) and ('INTERIOR' not in sc.get('panel_prompt', ''))

    if bad_bg or bad_morgan or need_interior:
        reason = []
        if bad_bg: reason.append(f'bg:{old_bg}->{exp_bg}')
        if bad_morgan: reason.append('remove_morgan')
        if need_interior and not bad_bg: reason.append('clarify_treehouse_interior')
        reasons[sc['scene_id']] = ','.join(reason)

        # Fix character_ids (remove Morgan physically; ensure Ninja Master in Ch.6 & Ch.9 s806..s846)
        new_chars = [c for c in old_chars if c != 'nn_c07_morgan']
        if idx in range(422, 505) or idx in range(806, 846):
            if 'nn_c06_ninja_master' not in new_chars:
                new_chars.append('nn_c06_ninja_master')
        if idx in range(605, 641) and 'samurai_warrior' in chars_map:
            if 'samurai_warrior' not in new_chars:
                new_chars.append('samurai_warrior')
        if not new_chars:
            new_chars = ['nn_c01_jack', 'nn_c02_annie']

        sc['background_id'] = exp_bg
        sc['character_ids'] = new_chars[:3]
        ang_desc = ANGLES_MAP.get(sc['camera_angle'], 'dynamic 35mm cinematic shot')
        char_tokens = '; '.join(chars_map[c]['prompt_token'] for c in sc['character_ids'] if c in chars_map)
        w_note = wardrobe_state(ch, idx, sc['text'])
        sc['panel_prompt'] = (
            f"{ang_desc}; STRICT LOCATION: {loc_desc}; "
            f"story moment: \"{sanitize(sc['text'])[:155]}\"; "
            f"wardrobe/state: {w_note}; characters: {char_tokens[:240]}."
        )
        mismatched.append(sc)

# Save updated scenes.json
with open(os.path.join(DATA_DIR, 'scenes.json'), 'w', encoding='utf-8') as f:
    json.dump({'count': len(scenes), 'scenes': scenes}, f, ensure_ascii=False, indent=2)

# Pack ONLY mismatched scenes into 3x2 fix sheets!
positions = ['Top-Left', 'Top-Center', 'Top-Right', 'Bottom-Left', 'Bottom-Center', 'Bottom-Right']
fix_sheets = []
for i in range(0, len(mismatched), 6):
    chunk = mismatched[i:i + 6]
    sh_num = i // 6 + 1
    sh_id = f'fix3x2_{sh_num:03d}'
    lines = []
    for pi in range(6):
        sc = chunk[pi] if pi < len(chunk) else chunk[-1]
        lines.append(f"[{positions[pi]}] {sc['panel_prompt']}")
    prompt = (
        "16:9 horizontal storyboard layout strictly divided into TWO regions: "
        "LEFT 84% contains a 3-column by 2-row grid of 6 equal 1:1 square cinematic live-action film panels separated by thin clean pure-white (#FFFFFF) divider lines; "
        "RIGHT 16% is a completely empty pure-white (#FFFFFF) blank margin with zero artwork, zero text, zero borders. "
        "Every panel MUST strictly obey its stated STRICT LOCATION (wooden tree house interior vs moonlit forest vs icy stream vs candlelit cave vs narrow branch bridge), "
        "ultra-realistic 35mm Kodak live-action cinema still with bold dynamic camera perspective, zero text, zero speech bubbles, zero anime: "
        + " ".join(lines)
    )
    fix_sheets.append({
        'sheet_id': sh_id,
        'sheet_index': sh_num,
        'scene_ids': [sc['scene_id'] for sc in chunk],
        'prompt': prompt,
    })

out_fix = {'count': len(fix_sheets), 'mismatched_scenes': len(mismatched), 'sheets': fix_sheets}
with open(os.path.join(DATA_DIR, 'fix_bg_sheets_3x2.json'), 'w', encoding='utf-8') as f:
    json.dump(out_fix, f, ensure_ascii=False, indent=2)
if os.path.exists(ASIDE_PWD):
    with open(os.path.join(ASIDE_PWD, 'nn_fix_bg_sheets_3x2.json'), 'w', encoding='utf-8') as f:
        json.dump(out_fix, f, ensure_ascii=False, indent=2)

from collections import Counter
by_ch = Counter(sc['book_page'] for sc in mismatched)
print(f"Total audited: {len(scenes)} | Mismatched scenes to regenerate: {len(mismatched)} -> {len(fix_sheets)} 3x2 fix sheets!")
for ch in sorted(by_ch):
    print(f"  Ch.{ch:02d}: {by_ch[ch]:3d} scenes to fix")
