import json
import os

PROJ = r'C:\Users\고보민\.gemini\antigravity\scratch\night-of-the-ninjas-reader'
DATA_DIR = os.path.join(PROJ, 'data')
ASIDE_PWD = r'C:\Users\고보민\.aside\u\0\sessions\2026-12-28_M3WDq34jEanMtEOk'

scenes_data = json.load(open(os.path.join(DATA_DIR, 'scenes.json'), encoding='utf-8'))
scenes = scenes_data['scenes']
chars_map = {c['id']: c for c in json.load(open(os.path.join(DATA_DIR, 'characters.json'), encoding='utf-8'))['characters']}

ANGLES_MAP = {
    "extreme_low_angle_heroic": "dramatic extreme low-angle 24mm anamorphic film shot looking steeply upward",
    "sweeping_wide_establishing": "sweeping wide cinematic 24mm establishing shot with deep atmospheric perspective",
    "dynamic_over_the_shoulder": "tense cinematic over-the-shoulder 50mm tracking shot",
    "dramatic_high_angle_birds_eye": "vertiginous high-angle overhead 28mm bird's-eye cinematic shot looking steeply down",
    "dynamic_diagonal_action_tilt": "kinetic diagonal action 35mm motion-charged composition",
    "intimate_macro_closeup": "razor-sharp intimate 85mm macro close-up shot with creamy bokeh",
    "rimlit_backlit_silhouette": "moody twilight-backlit 50mm silhouette shot with warm rim light",
    "dutch_angle_suspense": "subtle 15-degree Dutch-tilt 35mm cinema shot amplifying anticipation",
}

JACK_TOK = "8-year-old boy Jack (130cm), light brown hair, thin round tortoiseshell glasses, navy pullover hoodie (hood down), long khaki pants, tan canvas backpack, sneakers"
ANNIE_TOK = "7-year-old girl Annie (122cm), wavy golden-blonde twin pigtails, sage-green pullover hoodie with front kangaroo pouch (hood down), blue jeans, white canvas sneakers"
PEANUT_TOK = "tiny cute brown-and-white wood mouse Peanut (7cm) with big dark eyes"

def strict_loc_and_chars(idx, text):
    # Chapter 1 (s001..s097)
    if 1 <= idx <= 18:
        loc = (
            "OUTDOOR Pennsylvania suburban dirt footpath right along the leafy edge of Frog Creek woods at late dusk, "
            "tall oak and maple trees, fallen autumn leaves on ground; "
            "ABSOLUTELY NO TREE HOUSE AND NO ROPE LADDER ANYWHERE IN THE FRAME"
        )
        chars = f"{JACK_TOK}; {ANNIE_TOK}" if idx <= 16 else f"{JACK_TOK} alone staring into dark trees"
        return loc, chars
    if 19 <= idx <= 41:
        loc = (
            "DEEP INSIDE dark shadowy Pennsylvania Frog Creek woods at twilight as night falls fast, "
            "dense oak trunks, mossy ground, deep blue-gray dusk shadows between trees; "
            "ABSOLUTELY NO TREE HOUSE VISIBLE YET, NO ROPE LADDER"
        )
        chars = f"{JACK_TOK} walking alone searching through dark trees"
        return loc, chars
    if 42 <= idx <= 49:
        loc = (
            "OUTDOOR Frog Creek woods looking steeply UP at the tallest giant oak tree at dusk: "
            "the wooden Magic Tree House is perched high in the oak branches with a long rope ladder hanging down, "
            "Annie waving from the small square wooden window while Jack stands on the forest floor below looking up in amazement"
        )
        chars = f"{JACK_TOK} on ground looking up; {ANNIE_TOK} waving from high tree house window"
        return loc, chars
    if 50 <= idx <= 54:
        loc = (
            "OUTDOOR giant oak tree trunk at dusk: Jack climbing UP the long wooden-rung rope ladder toward the wooden Magic Tree House high above the leafy treetops against a glowing twilight sky"
        )
        chars = f"{JACK_TOK} climbing the rope ladder"
        return loc, chars
    if 55 <= idx <= 97:
        loc = (
            "STRICTLY INDOOR COZY INTERIOR of a small wooden tree house room at dim twilight, "
            "rough weathered wooden plank walls, pitched wooden roof beams, small square wooden window showing dark blue twilight sky outside, "
            "scattered antique hardcover books on wooden plank floor, a softly glowing carved letter M on the wooden floor; "
            "STRICTLY INSIDE THE WOODEN ROOM — NO EXTERIOR FOREST VIEW, NO MORGAN PRESENT"
        )
        chars = f"{JACK_TOK}; {ANNIE_TOK}" + (f"; {PEANUT_TOK} sitting on the glowing M on wooden floor" if idx >= 66 else "")
        return loc, chars

    # Chapter 10 (s859..s930)
    if 859 <= idx <= 912:
        loc = (
            "STRICTLY INDOOR COZY INTERIOR of the small wooden Magic Tree House back in Frog Creek at warm sunset twilight, "
            "rough wooden plank walls and floor, scattered books, softly glowing carved letter M on floor, small square window showing orange-pink sunset sky over suburban treetops; "
            "STRICTLY INSIDE THE WOODEN ROOM — NO EXTERIOR TREE OR FOREST SHOT"
        )
        extra = ""
        if 890 <= idx <= 912:
            extra = "; Annie holding her white sock tucked around tiny brown-and-white mouse Peanut as a cozy sock bed on the glowing M beside Morgan's paper note"
        elif 861 <= idx <= 889:
            extra = "; Jack holding a smooth clear glowing moonstone in his palm"
        chars = f"{JACK_TOK}; {ANNIE_TOK}; {PEANUT_TOK}{extra}"
        return loc, chars
    if 913 <= idx <= 919:
        loc = (
            "STRICTLY INDOOR COZY INTERIOR of the wooden Magic Tree House at dusk: "
            "wooden plank floor with glowing M, tiny mouse Peanut nestled cozily inside Annie's white sock beside Morgan's note; "
            "Jack crouching gently to kiss Peanut's tiny head before leaving through the floor trapdoor/ladder opening"
        )
        chars = f"{JACK_TOK}; {PEANUT_TOK} tucked in white sock on glowing M"
        return loc, chars
    if 920 <= idx <= 922:
        loc = (
            "OUTDOOR giant oak tree at pitch-black night: Jack climbing DOWN the wooden-rung rope ladder into deep dark shadows beneath the oak tree"
        )
        chars = f"{JACK_TOK} descending rope ladder in darkness"
        return loc, chars
    # 923..930
    loc = (
        "OUTDOOR pitch-dark cool Pennsylvania Frog Creek woods at night, dark leafy forest trail under faint starlight, "
        "Jack and Annie holding hands and moving swiftly and silently home through the dark trees; "
        "NO TREE HOUSE IN FRAME"
    )
    chars = f"{JACK_TOK}; {ANNIE_TOK}"
    return loc, chars

target_scenes = [sc for sc in scenes if sc['book_page'] in (1, 10)]
for sc in target_scenes:
    idx = sc['index']
    loc, chars = strict_loc_and_chars(idx, sc['text'])
    ang = ANGLES_MAP.get(sc['camera_angle'], 'dynamic 35mm cinematic shot')
    sc['panel_prompt'] = (
        f"{ang}; STRICT LOCATION: {loc}; "
        f"story moment: \"{sc['text'][:150]}\"; "
        f"characters: {chars}."
    )

with open(os.path.join(DATA_DIR, 'scenes.json'), 'w', encoding='utf-8') as f:
    json.dump({'count': len(scenes), 'scenes': scenes}, f, ensure_ascii=False, indent=2)

positions = ['Top-Left', 'Top-Center', 'Top-Right', 'Bottom-Left', 'Bottom-Center', 'Bottom-Right']
sheets = []
for i in range(0, len(target_scenes), 6):
    chunk = target_scenes[i:i + 6]
    sh_num = i // 6 + 1
    sh_id = f'ch1_10_fix_{sh_num:03d}'
    lines = []
    for pi in range(6):
        sc = chunk[pi] if pi < len(chunk) else chunk[-1]
        lines.append(f"[{positions[pi]}] {sc['panel_prompt']}")
    prompt = (
        "16:9 horizontal storyboard layout strictly divided into TWO regions: "
        "LEFT 84% contains a 3-column by 2-row grid of 6 equal 1:1 square cinematic live-action film panels separated by thin clean pure-white (#FFFFFF) divider lines; "
        "RIGHT 16% is a completely empty pure-white (#FFFFFF) blank margin with zero artwork, zero text, zero borders. "
        "CRITICAL CONTINUITY: Strictly obey whether each panel is OUTDOOR WOODS WITH NO TREE HOUSE, TREE HOUSE EXTERIOR, or STRICTLY INDOOR WOODEN TREE HOUSE ROOM. "
        "Ultra-realistic 35mm Kodak live-action film still, zero text, zero speech bubbles, zero anime: "
        + " ".join(lines)
    )
    sheets.append({
        'sheet_id': sh_id,
        'sheet_index': sh_num,
        'scene_ids': [sc['scene_id'] for sc in chunk],
        'prompt': prompt,
    })

out = {'count': len(sheets), 'target_scenes': len(target_scenes), 'sheets': sheets}
with open(os.path.join(DATA_DIR, 'ch1_ch10_fix_sheets.json'), 'w', encoding='utf-8') as f:
    json.dump(out, f, ensure_ascii=False, indent=2)
if os.path.exists(ASIDE_PWD):
    with open(os.path.join(ASIDE_PWD, 'nn_ch1_ch10_fix_29.json'), 'w', encoding='utf-8') as f:
        json.dump(out, f, ensure_ascii=False, indent=2)

print(f"Built {len(target_scenes)} Ch.1+Ch.10 strict-separation scenes -> {len(sheets)} 3x2 sheets staged to Aside PWD!")
