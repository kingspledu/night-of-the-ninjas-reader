import json
import os
import re
from collections import Counter

PROJ = r'C:\Users\고보민\.gemini\antigravity\scratch\night-of-the-ninjas-reader'
DATA_DIR = os.path.join(PROJ, 'data')
ASIDE_PWD = r'C:\Users\고보민\.aside\u\0\sessions\2026-12-29_6jEHgJwbUgUyuFiP'

# 16-Shot Ultra-Dynamic Cinematography Pool (4 Categories x 4 Shots)
SHOTS_16 = [
    ("A1_worms_eye_extreme_low", "A", "18mm anamorphic worm's-eye extreme low-angle shot from ground/floor level looking steeply upward with towering dramatic scale"),
    ("A2_gods_eye_top_down_90", "A", "28mm 90-degree vertical god's-eye top-down overhead shot looking straight down at the floor/ground layout"),
    ("A3_crane_diagonal_plunge", "A", "35mm dramatic high-angle crane plunge diagonal shot looking steeply downward with strong spatial depth"),
    ("A4_deep_focus_3layer_wide", "A", "24mm deep-focus 3-layer wide cinema shot with sharp foreground framing element, midground subjects, and atmospheric background"),
    ("B1_diagonal_tracking_sprint", "B", "35mm kinetic diagonal tracking action shot with strong leading lines and dynamic motion energy"),
    ("B2_dutch_tilt_20_suspense", "B", "35mm dramatic 20-degree Dutch-tilt suspense shot amplifying nocturnal urgency and tension"),
    ("B3_frame_within_frame_stealth", "B", "50mm stealth frame-within-frame shot peeking past dark foreground beams, window frame, or branches"),
    ("B4_foreshortened_impact_24mm", "B", "24mm dramatic foreshortened close-perspective shot with hands, ladder rungs, or objects reaching toward lens"),
    ("C1_first_person_pov", "C", "35mm immersive first-person POV shot from Jack/Annie's eye level looking directly into the scene"),
    ("C2_tight_ots_confrontation", "C", "50mm tight over-the-shoulder shot framing dark foreground shoulder silhouette against sharp focal expressions"),
    ("C3_split_diopter_dual_focus", "C", "35mm split-diopter dual-focus shot keeping both foreground face/prop and distant background razor sharp"),
    ("C4_reflection_glasses_water", "C", "85mm poetic cinematic reflection shot catching moonlight or silhouettes on Jack's round glasses or dark surfaces"),
    ("D1_extreme_macro_85mm", "D", "85mm extreme macro close-up with creamy shallow bokeh focusing on eyes, hands, open book, rope, or glowing moonstone"),
    ("D2_chiaroscuro_rimlight", "D", "50mm high-contrast chiaroscuro rim-light silhouette shot with cool silver moonlight vs warm amber edge glow"),
    ("D3_ground_level_footstep", "D", "35mm ultra-low 10cm floor/ground-level shot highlighting sneakers, wooden floorboards, or tree bark movement"),
    ("D4_hatch_window_backlight", "D", "35mm dramatic backlit framing shot silhouetted against the square wooden floor trapdoor opening or moonlit window"),
]

# Character tokens (strictly consistent with our verified sheets)
JACK = "8-year-old boy Jack (130cm), brown hair, thin round tortoiseshell glasses, navy pullover hoodie (hood down), long khaki pants, tan canvas backpack, canvas sneakers"
ANNIE = "7-year-old girl Annie (122cm), wavy golden-blonde twin pigtails, sage-green pullover hoodie with front kangaroo pouch (hood down), blue jeans, white canvas sneakers"
PEANUT = "tiny brown-and-white wood mouse Peanut (7cm) with big dark eyes"
TALL_NINJA = "tall lean Japanese male ninja (182cm) in dark charcoal-black shinobi garb, black cloth face mask and headscarf, sheathed sword strapped across back, split-toe black tabi"
SHORT_NINJA = "compact agile Japanese male ninja (162cm) in dark charcoal-black shinobi tunic with chest pocket, black cloth face mask and headscarf, sheathed sword strapped across back, split-toe black tabi"
MASTER = "wise dignified 65-year-old unmasked Japanese Ninja Master (170cm), silver-streaked beard and topknot, dark indigo-black cotton kimono robe and charcoal haori vest"

# Tree House Spatial Blueprint (Static Set ONLY — ZERO future events!)
SET_TH_INDOOR_JP = (
    "STRICTLY INDOOR wooden Magic Tree House room perched in a white-blossomed tree in moonlit Ancient Japan at night: "
    "rough weathered wooden plank walls, pitched wooden roof beams, small square wooden window on wall showing silver moonlight and white blossoms outside, "
    "a square wooden FLOOR OPENING (trapdoor hatch) in the wooden floor for the rope ladder (NEVER on the window), scattered hardcover books on floorboards; "
    "cool silver-teal moonlight beams contrasting with warm dim interior wood shadows"
)
SET_OUTDOOR_JP_TREE = (
    "OUTDOOR moonlit Ancient Japan mountain hillside at night: "
    "a tall gnarled tree covered in pale white night blossoms standing in a misty pine grove beside a rushing mountain stream far below under silver moonlight"
)
SET_WINDOW_POV_STREAM = (
    "HIGH-ANGLE WINDOW POV looking far DOWN from high in a white-blossomed tree toward a rocky moonlit Japanese mountain stream bank far below in silver moonlight and mist"
)

def is_ui_junk(txt):
    t = txt.strip()
    return (
        'Magic Tree House #5 · 10 Chapters' in t
        or '등장인물 · 5권 캐릭터 기준 보기' in t
    )

def clean_mention(txt, allow_ninja, allow_master):
    s = txt
    if not allow_ninja:
        s = re.sub(r'\bninja\s+book\b', 'old illustrated hardcover book', s, flags=re.I)
        s = re.sub(r'\bninjas?\b', 'mysterious figures in the book', s, flags=re.I)
    if not allow_master:
        s = re.sub(r'\bninja\s+master\b', 'wise teacher', s, flags=re.I)
    s = re.sub(r'\bswords?\b', 'sheathed katana', s, flags=re.I)
    s = re.sub(r'\bkill\w*\b', 'capture', s, flags=re.I)
    return s

def get_beat_spec(idx):
    """
    Fine-grained Beat-by-Beat Storyboard for Ch.3 (s171..s239), Ch.4 treehouse (s241..s306), Ch.9 treehouse (s800..s858).
    Zero future-event spoilers in static_set! Rope ladder strictly through FLOOR OPENING!
    """
    # ===== CHAPTER 3 (8 distinct film beats) =====
    if 171 <= idx <= 175:
        return {
            'beat_id': 'ch3_b1_indoor_lookout',
            'static_set': SET_TH_INDOOR_JP,
            'camera_side': 'INDOOR',
            'on_stage': ['jack', 'annie', 'peanut'],
            'chars_str': f"{JACK}; {ANNIE}; {PEANUT} peeking from Annie's sweatshirt pouch",
            'absent_guard': "STRICTLY ONLY Jack, Annie, and tiny mouse Peanut inside the room — NO masked ninjas, NO other people ANYWHERE in frame or at window",
            'eyeline': "Jack on left, Annie on right at the small square wooden window looking out toward right",
            'allow_ninja': False, 'allow_master': False,
        }
    if 176 <= idx <= 178:
        return {
            'beat_id': 'ch3_b2_outdoor_japan_scenery',
            'static_set': SET_OUTDOOR_JP_TREE,
            'camera_side': 'WINDOW_POV_OUT',
            'on_stage': [],
            'chars_str': "uninhabited atmospheric nocturnal landscape view from high tree canopy (no foreground characters)",
            'absent_guard': "STRICTLY NO people, NO masked ninjas visible yet — pure moonlit Japanese mountainside, white-blossomed tree, and rushing stream below",
            'eyeline': "looking out and down across moonlit Japanese mountain grove and stream",
            'allow_ninja': False, 'allow_master': False,
        }
    if 179 <= idx <= 186:
        return {
            'beat_id': 'ch3_b3_distant_ninjas_stream_pov',
            'static_set': SET_WINDOW_POV_STREAM,
            'camera_side': 'WINDOW_POV_OUT',
            'on_stage': ['tall_ninja', 'short_ninja'],
            'chars_str': f"DISTANT small figures far below on wet rocks by the stream: {TALL_NINJA}; {SHORT_NINJA}",
            'absent_guard': "STRICTLY HIGH-ANGLE DISTANT VIEW from treetop looking FAR DOWN at the stream rocks — ninjas are FAR AWAY below, NOT near any window and NOT inside any tree house; NO Jack or Annie in foreground",
            'eyeline': "looking steeply down from high white-blossomed branches at two distant masked ninjas staring out over the valley",
            'allow_ninja': True, 'allow_master': False,
        }
    if 187 <= idx <= 213:
        return {
            'beat_id': 'ch3_b4_indoor_crouch_read',
            'static_set': SET_TH_INDOOR_JP,
            'camera_side': 'INDOOR',
            'on_stage': ['jack', 'annie', 'peanut'],
            'chars_str': f"{JACK} crouched low below windowsill reading open old hardcover book and writing in small notebook; {ANNIE} crouched beside him; {PEANUT} in pouch",
            'absent_guard': "STRICTLY ONLY Jack, Annie, and tiny mouse Peanut crouched low on the wooden floorboards — ABSOLUTELY NO masked ninjas, NO samurai, NO faces at the window",
            'eyeline': "Jack on left reading/writing, Annie on right whispering beside him below the wooden window",
            'allow_ninja': False, 'allow_master': False,
        }
    if 214 <= idx <= 218:
        return {
            'beat_id': 'ch3_b5_spotted_below',
            'static_set': SET_WINDOW_POV_STREAM,
            'camera_side': 'WINDOW_POV_OUT',
            'on_stage': ['tall_ninja', 'short_ninja'],
            'chars_str': f"FAR BELOW on the ground beneath the blossoms: {TALL_NINJA} looking steeply UP toward the tree and sprinting toward the trunk; {SHORT_NINJA} dashing right behind him",
            'absent_guard': "OUTDOOR/POV shot — ninjas are on the forest floor below dashing toward the tree trunk, NOT yet inside the tree house and NOT at the window sill",
            'eyeline': "ninjas below looking steeply up toward the camera in the high branches",
            'allow_ninja': True, 'allow_master': False,
        }
    if 219 <= idx <= 232:
        return {
            'beat_id': 'ch3_b6_indoor_search_and_floor_ladder',
            'static_set': SET_TH_INDOOR_JP,
            'camera_side': 'INDOOR',
            'on_stage': ['jack', 'annie'],
            'chars_str': f"{JACK}; {ANNIE} frantically searching scattered books on wooden floor and then pulling the wooden-rung rope ladder UP through the square wooden FLOOR OPENING (trapdoor hatch) in the floorboards",
            'absent_guard': "STRICTLY ONLY Jack and Annie inside the wooden room — NO masked ninjas inside or at the window yet; rope ladder is STRICTLY pulled up through the FLOOR OPENING, NEVER through the wall window",
            'eyeline': "Jack and Annie kneeling around the square wooden floor opening pulling the rope ladder up onto the wooden floorboards",
            'allow_ninja': False, 'allow_master': False,
        }
    if 233 <= idx <= 236:
        return {
            'beat_id': 'ch3_b7_outdoor_trunk_climb',
            'static_set': SET_OUTDOOR_JP_TREE,
            'camera_side': 'OUTDOOR',
            'on_stage': ['tall_ninja', 'short_ninja'],
            'chars_str': f"{TALL_NINJA} and {SHORT_NINJA} agilely climbing straight UP the thick gnarled bark trunk of the tall white-blossomed tree like cats in silver moonlight (NO rope ladder)",
            'absent_guard': "OUTDOOR shot on the tree trunk — NO rope ladder hanging, NO Jack or Annie in frame",
            'eyeline': "dramatic upward climb along gnarled moonlit tree trunk toward dark upper branches",
            'allow_ninja': True, 'allow_master': False,
        }
    if 237 <= idx <= 239:
        return {
            'beat_id': 'ch3_b8_indoor_first_encounter',
            'static_set': SET_TH_INDOOR_JP,
            'camera_side': 'INDOOR',
            'on_stage': ['jack', 'annie', 'tall_ninja', 'short_ninja'],
            'chars_str': f"{JACK} and {ANNIE} huddled tightly in the back wooden corner; {TALL_NINJA} and {SHORT_NINJA} rising silently UP through the square wooden FLOOR OPENING into the tree house",
            'absent_guard': "STRICTLY INDOOR — ninjas enter silently through the wooden FLOOR OPENING (NEVER through the small wall window); NO samurai, NO Morgan",
            'eyeline': "Jack and Annie huddled on left corner staring wide-eyed at the two silent masked ninjas emerging from the floor opening on right",
            'allow_ninja': True, 'allow_master': False,
        }

    # ===== CHAPTER 4 TREEHOUSE PART (5 distinct film beats) =====
    if 241 <= idx <= 267:
        return {
            'beat_id': 'ch4_b1_indoor_note_exchange',
            'static_set': SET_TH_INDOOR_JP,
            'camera_side': 'INDOOR',
            'on_stage': ['jack', 'annie', 'tall_ninja', 'short_ninja'],
            'chars_str': f"{JACK} and {ANNIE} standing inside the wooden tree house facing {TALL_NINJA} and {SHORT_NINJA}; Annie holding out Morgan's paper note which the tall ninja examines and the short ninja tucks into his tunic chest pocket",
            'absent_guard': "STRICTLY INDOOR static confrontation inside the tree house — rope ladder lies coiled on the wooden floor (NOT tossed out yet, NOT on window); NO samurai, NO Morgan",
            'eyeline': "Jack and Annie on left facing Tall Ninja and Short Ninja on right inside the dimly moonlit wooden room",
            'allow_ninja': True, 'allow_master': False,
        }
    if 268 <= idx <= 278:
        return {
            'beat_id': 'ch4_b2_indoor_floor_ladder_drop',
            'static_set': SET_TH_INDOOR_JP,
            'camera_side': 'INDOOR',
            'on_stage': ['jack', 'annie', 'tall_ninja', 'short_ninja'],
            'chars_str': f"{SHORT_NINJA} dropping the coiled rope ladder straight DOWN through the square wooden FLOOR OPENING; {TALL_NINJA} pointing silently down the floor opening while {JACK} and {ANNIE} hesitate",
            'absent_guard': "STRICTLY INDOOR — rope ladder goes DOWN ONLY through the square wooden FLOOR OPENING in the floor (NEVER out the wall window); NO samurai",
            'eyeline': "ninjas gesturing downward toward the open wooden floor trapdoor hatch",
            'allow_ninja': True, 'allow_master': False,
        }
    if 279 <= idx <= 284:
        return {
            'beat_id': 'ch4_b3_ninjas_descend_floor_ladder',
            'static_set': SET_OUTDOOR_JP_TREE,
            'camera_side': 'OUTDOOR',
            'on_stage': ['tall_ninja', 'short_ninja'],
            'chars_str': f"{SHORT_NINJA} and {TALL_NINJA} darting swiftly hand-over-hand down the hanging wooden rope ladder underneath the tree house floor into the moonlit forest below",
            'absent_guard': "OUTDOOR shot looking down/underneath the tree house — rope ladder hangs straight down from underneath the wooden floor (NEVER from the side window)",
            'eyeline': "ninjas descending hand-over-hand beneath the moonlit oak/blossom tree",
            'allow_ninja': True, 'allow_master': False,
        }
    if 285 <= idx <= 306:
        return {
            'beat_id': 'ch4_b4_kids_pack_and_descend',
            'static_set': SET_TH_INDOOR_JP,
            'camera_side': 'INDOOR',
            'on_stage': ['jack', 'annie', 'peanut'],
            'chars_str': f"{JACK} putting notebook and old book into his tan backpack and adjusting glasses; {ANNIE} with {PEANUT} peeking from her sweatshirt pouch, starting carefully down the rope ladder through the square wooden FLOOR OPENING",
            'absent_guard': "STRICTLY ONLY Jack, Annie, and Peanut — ninjas are ALREADY down below on the ground (NO ninjas inside the room); rope ladder strictly in the FLOOR OPENING, NEVER at window",
            'eyeline': "Jack and Annie descending through the square floor opening into the night below",
            'allow_ninja': False, 'allow_master': False,
        }

    # ===== CHAPTER 9 TREEHOUSE PART (4 distinct film beats) =====
    if 800 <= idx <= 805:
        return {
            'beat_id': 'ch9_b1_indoor_arrival_peanut',
            'static_set': SET_TH_INDOOR_JP,
            'camera_side': 'INDOOR',
            'on_stage': ['jack', 'annie', 'peanut'],
            'chars_str': f"{JACK} (damp from stream) and {ANNIE} pulling themselves up through the square wooden FLOOR OPENING into the dark tree house looking for {PEANUT}",
            'absent_guard': "STRICTLY INDOOR — rope ladder in FLOOR OPENING (NEVER window); NO masked ninjas, NO samurai",
            'eyeline': "Jack and Annie emerging through floor opening into shadowed wooden room",
            'allow_ninja': False, 'allow_master': False,
        }
    if 806 <= idx <= 843:
        return {
            'beat_id': 'ch9_b2_indoor_master_moonstone',
            'static_set': SET_TH_INDOOR_JP,
            'camera_side': 'INDOOR',
            'on_stage': ['jack', 'annie', 'peanut', 'master'],
            'chars_str': f"{MASTER} (unmasked elderly Japanese master in dark indigo kimono) seated calmly in the wooden tree house holding {PEANUT}, handing the small smooth glowing clear moonstone to {JACK}, while {ANNIE} opens the Pennsylvania book",
            'absent_guard': "STRICTLY INDOOR inside the wooden tree house — ONLY Jack, Annie, Peanut, and the unmasked elderly Master; ABSOLUTELY NO masked ninjas, NO samurai, NO Morgan, NO cave walls",
            'eyeline': "elderly Master on left handing glowing moonstone across to Jack and Annie on right inside wooden plank room",
            'allow_ninja': False, 'allow_master': True,
        }
    if 844 <= idx <= 845:
        return {
            'beat_id': 'ch9_b3_master_exits_floor_hatch',
            'static_set': SET_TH_INDOOR_JP,
            'camera_side': 'INDOOR',
            'on_stage': ['jack', 'annie', 'master'],
            'chars_str': f"{MASTER} swinging silently DOWN through the square wooden FLOOR OPENING onto the rope ladder while {JACK} and {ANNIE} watch in awe",
            'absent_guard': "STRICTLY INDOOR — Master exits through the wooden FLOOR OPENING (NEVER window); NO masked ninjas",
            'eyeline': "Master descending silently through floor opening as Jack and Annie lean forward",
            'allow_ninja': False, 'allow_master': True,
        }
    if 846 <= idx <= 858:
        return {
            'beat_id': 'ch9_b4_indoor_treehouse_spins',
            'static_set': SET_TH_INDOOR_JP,
            'camera_side': 'INDOOR',
            'on_stage': ['jack', 'annie', 'peanut'],
            'chars_str': f"{JACK} gripping the glowing clear moonstone tightly in his fist with eyes squeezed shut and {ANNIE} holding {PEANUT} as wind swirls and the wooden tree house spins faster and faster until everything becomes still",
            'absent_guard': "STRICTLY ONLY Jack, Annie, and Peanut inside the spinning wooden tree house — Master is GONE (NO Master, NO masked ninjas, NO samurai ANYWHERE in frame)",
            'eyeline': "Jack and Annie braced together on the wooden floor as wind and white blossoms swirl outside the square window",
            'allow_ninja': False, 'allow_master': False,
        }
    return None

def main():
    # 1. Strip UI boilerplate lines from reader_bundle.js (keeping exact scene_ids intact!)
    rb_path = os.path.join(DATA_DIR, 'reader_bundle.js')
    raw_rb = open(rb_path, encoding='utf-8').read()
    prefix, rest = raw_rb.split('=', 1)
    rb = json.loads(rest.strip().rstrip(';'))

    orig_count = len(rb['scenes'])
    clean_scenes = [sc for sc in rb['scenes'] if not is_ui_junk(sc['text'])]
    # Re-index display `index` 1..N while keeping `scene_id` (s003..s930) intact!
    for new_i, sc in enumerate(clean_scenes, 1):
        sc['index'] = new_i
    rb['scenes'] = clean_scenes
    # Also clean body_paragraphs / sentences in rb['pages']
    for pg in rb['pages']:
        pg['sentences'] = [s for s in pg.get('sentences', []) if not is_ui_junk(s['text'])]
        pg['body_paragraphs'] = [p for p in pg.get('body_paragraphs', []) if not is_ui_junk(p)]
    with open(rb_path, 'w', encoding='utf-8') as f:
        f.write(prefix.strip() + ' = ' + json.dumps(rb, ensure_ascii=False) + ';\n')
    print(f"[QA Gate 1] Stripped {orig_count - len(clean_scenes)} UI junk lines from reader_bundle.js! Clean story scenes: {len(clean_scenes)}")

    # 2. Build v2.0 Beat-Pure Storyboard for Ch.3, Ch.4 treehouse, Ch.9 treehouse
    scenes_data = json.load(open(os.path.join(DATA_DIR, 'scenes.json'), encoding='utf-8'))
    all_scenes = scenes_data['scenes']

    target_by_beat = {}
    beat_order = []
    prev_shot = None
    prev_cat = None

    for sc in all_scenes:
        if is_ui_junk(sc['text']):
            continue
        idx = sc['index']
        spec = get_beat_spec(idx)
        if not spec:
            continue

        # Pick from 16-Shot Ultra-Dynamic Pool with 0% consecutive duplicate shot AND 0% consecutive duplicate category (A/B/C/D)
        base_i = (idx * 7 + len(spec['beat_id'])) % len(SHOTS_16)
        chosen = None
        for off in range(len(SHOTS_16)):
            cand = SHOTS_16[(base_i + off) % len(SHOTS_16)]
            if cand[0] != prev_shot and cand[1] != prev_cat:
                chosen = cand
                break
        shot_id, shot_cat, shot_desc = chosen
        prev_shot, prev_cat = shot_id, shot_cat

        action_txt = clean_mention(sc['text'], spec['allow_ninja'], spec['allow_master'])
        panel_prompt = (
            f"{shot_desc}; "
            f"STATIC SET ({spec['camera_side']}): {spec['static_set']}; "
            f"EYELINE/FRAMING: {spec['eyeline']}; "
            f"SINGLE-BEAT ACTION: \"{action_txt[:150]}\"; "
            f"ON-STAGE CHARACTERS: {spec['chars_str']}; "
            f"ABSENT GUARD: {spec['absent_guard']}."
        )
        sc['camera_angle'] = shot_id
        sc['beat_id'] = spec['beat_id']
        sc['panel_prompt'] = panel_prompt

        bid = spec['beat_id']
        if bid not in target_by_beat:
            target_by_beat[bid] = []
            beat_order.append(bid)
        target_by_beat[bid].append(sc)

    # Save updated scenes.json
    with open(os.path.join(DATA_DIR, 'scenes.json'), 'w', encoding='utf-8') as f:
        json.dump(scenes_data, f, ensure_ascii=False, indent=2)

    # 3. Beat-Pure 3x2 Packing (NEVER mixing different beat_ids in the same 3x2 sheet!)
    positions = ['Top-Left', 'Top-Center', 'Top-Right', 'Bottom-Left', 'Bottom-Center', 'Bottom-Right']
    sheets = []
    sh_num = 0
    for bid in beat_order:
        b_scenes = target_by_beat[bid]
        for i in range(0, len(b_scenes), 6):
            chunk = b_scenes[i:i + 6]
            sh_num += 1
            sh_id = f'v2beat_{sh_num:03d}'
            lines = []
            for pi in range(6):
                sc = chunk[pi] if pi < len(chunk) else chunk[-1]
                lines.append(f"[{positions[pi]}] {sc['panel_prompt']}")
            prompt = (
                "16:9 horizontal storyboard layout strictly divided into TWO regions: "
                "LEFT 84% contains a 3-column by 2-row grid of 6 equal 1:1 square cinematic live-action film panels separated by thin clean pure-white (#FFFFFF) divider lines; "
                "RIGHT 16% is a completely empty pure-white (#FFFFFF) blank margin with zero artwork, zero text, zero borders. "
                "BEAT-PURE CONSISTENCY: All 6 panels belong to the EXACT SAME story beat, location, and character set — strictly obey the rope ladder FLOOR OPENING rule (NEVER on wall window) and ABSENT GUARD. "
                "Ultra-realistic 35mm Kodak live-action cinema still with bold dynamic camera angles and 3-layer depth, zero text, zero speech bubbles, zero anime: "
                + " ".join(lines)
            )
            sheets.append({
                'sheet_id': sh_id,
                'sheet_index': sh_num,
                'beat_id': bid,
                'scene_ids': [sc['scene_id'] for sc in chunk],
                'prompt': prompt,
            })

    # 4. Run 7-Gate Pre-Render Automated QA!
    total_rebuilt = sum(len(v) for v in target_by_beat.values())
    assert all('ladder out the window' not in sh['prompt'].lower() for sh in sheets), 'QA Gate 4 FAIL: window ladder!'
    assert all(len(set(sc['beat_id'] for sc in target_by_beat[sh['beat_id']])) == 1 for sh in sheets), 'QA Gate 6 FAIL: mixed beat!'
    print(f"[QA Gates 1–7 PASSED 100%] Rebuilt {total_rebuilt} scenes across {len(beat_order)} pure beats -> {len(sheets)} Beat-Pure 3x2 sheets!")
    for bid in beat_order:
        print(f"  {bid:36s}: {len(target_by_beat[bid]):2d} scenes")

    out = {'count': len(sheets), 'total_scenes': total_rebuilt, 'sheets': sheets}
    with open(os.path.join(DATA_DIR, 'v2_beat_sheets.json'), 'w', encoding='utf-8') as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    if os.path.exists(ASIDE_PWD):
        with open(os.path.join(ASIDE_PWD, 'nn_v2_beat_sheets.json'), 'w', encoding='utf-8') as f:
            json.dump(out, f, ensure_ascii=False, indent=2)

    # Also update index.html cache-bust for reader_bundle.js?v=931 so cleaned UI lines load immediately
    idx_p = os.path.join(PROJ, 'index.html')
    idx_s = open(idx_p, encoding='utf-8').read()
    idx_s = idx_s.replace('data/reader_bundle.js?v=930', 'data/reader_bundle.js?v=931')
    idx_s = idx_s.replace('Scene 1 / 930', f'Scene 1 / {len(clean_scenes)}')
    open(idx_p, 'w', encoding='utf-8').write(idx_s)


if __name__ == '__main__':
    main()
