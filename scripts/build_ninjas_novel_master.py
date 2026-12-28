import json
import os
import shutil

PROJ = r'C:\Users\고보민\.gemini\antigravity\scratch\night-of-the-ninjas-reader'
DATA_DIR = os.path.join(PROJ, 'data')
FT_PROJ = r'C:\Users\고보민\.gemini\antigravity\scratch\ninjas-and-samurai-reader'
ASIDE_PWD = r'C:\Users\고보민\.aside\u\0\sessions\2026-12-28_M3WDq34jEanMtEOk'
os.makedirs(DATA_DIR, exist_ok=True)
for sub in ('characters', 'lineups', 'backgrounds'):
    os.makedirs(os.path.join(PROJ, 'assets', sub), exist_ok=True)

STYLE_PREFIX = (
    "Ultra-realistic 35mm Kodak Vision3 500T / Portra 400 cinematic live-action film still, "
    "historically authentic Sengoku-period Japan & Pennsylvania Frog Creek woods, subtle natural film grain, "
    "zero anime or cartoon elements, crisp optical sharpness."
)

# 7 Novel-Exclusive / Novel-Wardrobe Characters (to be newly generated)
NOVEL_CHARS = [
    {
        "id": "nn_c01_jack",
        "name": "Jack (Night of the Ninjas Wardrobe)",
        "ko": "잭 (소설 전용 복장 · 8세)",
        "group": "주인공 · 소설 신규 복장 (Protagonists)",
        "height_cm": 130,
        "era": "Frog Creek / Ancient Japan",
        "age": "8세 소년 (130cm)",
        "pages": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
        "source": "new",
        "historical_notes": "기존 Fact Tracker 잭과 동일한 얼굴·갈색 단발·둥근 뿔테 안경·신장(130cm)을 100% 유지하되, Ch.7 후드 쓰기·Ch.8 차가운 계곡물·Ch.10 주머니 문스톤 보관에 완벽히 일치하도록 네이비 풀오버 후드 스웨트셔츠(끈 포함) + 긴 카키 바지 + 탄색 배낭 + 캔버스 운동화로 신규 제작.",
        "prompt_token": "8-year-old Caucasian American boy Jack (130cm tall), exact same face as Fact Tracker with neatly combed light brown hair and thin round tortoiseshell glasses, curious earnest expression, wearing a navy blue pullover hooded sweatshirt with hood drawstrings and front kangaroo pocket over a red collar peek, long khaki chino pants with side pockets, scuffed gray-white canvas sneakers, and a worn tan canvas backpack"
    },
    {
        "id": "nn_c02_annie",
        "name": "Annie (Night of the Ninjas Wardrobe)",
        "ko": "애니 (소설 전용 복장 · 7세)",
        "group": "주인공 · 소설 신규 복장 (Protagonists)",
        "height_cm": 122,
        "era": "Frog Creek / Ancient Japan",
        "age": "7세 소녀 (122cm)",
        "pages": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
        "source": "new",
        "historical_notes": "기존 Fact Tracker 애니와 동일한 얼굴·금발 양갈래·신장(122cm)을 100% 유지하되, 원문 핵심 소품인 '생쥐 Peanut을 넣는 스웨트셔츠 앞 캥거루 포켓(Ch.2,4,8,10)'과 '끈을 꽉 묶는 후드(Ch.7,8)', '양말+운동화(Ch.10)'를 100% 구현한 세이지그린 후드 스웨트셔츠 + 청바지 + 흰 운동화 복장으로 신규 제작.",
        "prompt_token": "7-year-old Caucasian American girl Annie (122cm tall), exact same face as Fact Tracker with shoulder-length wavy golden-blonde hair in loose twin pigtails and bright expressive blue-green eyes, wearing a soft sage-green pullover hooded sweatshirt with hood drawstrings and a roomy front kangaroo pouch pocket (tiny brown field mouse Peanut peeking subtly from pouch), medium-wash blue jeans, white socks and scuffed white canvas sneakers"
    },
    {
        "id": "nn_c03_peanut",
        "name": "Peanut the Mouse",
        "ko": "피넛 (마법의 생쥐)",
        "group": "소설 전용 캐릭터 (Novel Exclusive)",
        "height_cm": 7,
        "era": "Magic Tree House Companion",
        "age": "작은 갈색 생쥐 (~7cm)",
        "pages": [1, 2, 4, 5, 6, 7, 8, 9, 10],
        "source": "new",
        "historical_notes": "애니의 스웨트셔츠 앞 주머니에 쏙 들어가는 작고 영리한 갈색 들쥐. Ch.8~9에서 나무집과 닌자 마스터에게 길을 안내하는 핵심 조력자.",
        "prompt_token": "tiny adorable photorealistic brown wood mouse named Peanut (7cm body length), soft warm chestnut-brown fur, big round dark expressive eyes, delicate pink ears, long thin whiskers, curious alert posture"
    },
    {
        "id": "nn_c04_tall_ninja",
        "name": "Tall Ninja",
        "ko": "키 큰 닌자 (안내자 1)",
        "group": "소설 전용 캐릭터 (Novel Exclusive)",
        "height_cm": 182,
        "era": "Sengoku Japan (16th c.)",
        "age": "성인 남성 (182cm)",
        "pages": [2, 3, 4, 5, 6],
        "source": "new",
        "historical_notes": "Ch.2~6에서 잭과 애니를 닌자 마스터의 동굴로 안내하는 키 큰 닌자. 원문 묘사대로 어두운 먹색/남색 시노비 복장, 얼굴을 가린 검은 두건(복면), 등에 멘 도검(닌자토/카타나), 지카타비 착용.",
        "prompt_token": "tall lean 32-year-old Japanese male ninja (182cm tall), intense calm dark eyes visible above charcoal-black cotton shinobi face mask and headscarf, wearing historically authentic dark charcoal-indigo cotton shinobi jacket and loose hakama trousers tied at shins, cloth hand wraps, split-toe black tabi footwear, straight-hilted sword strapped diagonally across back"
    },
    {
        "id": "nn_c05_short_ninja",
        "name": "Short Ninja",
        "ko": "키 작은 닌자 (안내자 2)",
        "group": "소설 전용 캐릭터 (Novel Exclusive)",
        "height_cm": 162,
        "era": "Sengoku Japan (16th c.)",
        "age": "성인 남성 (162cm)",
        "pages": [2, 3, 4, 5, 6],
        "source": "new",
        "historical_notes": "키 큰 닌자와 짝을 이루는 민첩하고 체구가 작은 닌자(162cm). Ch.4에서 차가운 계곡물이 허리까지 차오르며, 모건의 쪽지를 상의 주머니에 넣는 세심한 인물.",
        "prompt_token": "compact agile 28-year-old Japanese male ninja (162cm tall), sharp focused eyes above dark black cotton shinobi face wrap and headscarf, wearing authentic dark charcoal-black cotton shinobi tunic with chest pocket, bound shin wraps, split-toe black tabi boots, katana sword strapped across back"
    },
    {
        "id": "nn_c06_ninja_master",
        "name": "The Ninja Master",
        "ko": "닌자 마스터 (동굴의 스승)",
        "group": "소설 전용 캐릭터 (Novel Exclusive)",
        "height_cm": 170,
        "era": "Sengoku Japan (16th c.)",
        "age": "60대 원로 스승 (170cm)",
        "pages": [5, 6, 9],
        "source": "new",
        "historical_notes": "촛불 켜진 산속 동굴에서 잭과 애니에게 '자연의 일부가 되라(Use nature, be nature, follow nature)'는 가르침과 빛나는 문스톤(Moonstone)을 건네는 지혜로운 노닌자 마스터.",
        "prompt_token": "wise dignified 65-year-old Japanese Ninja Master (170cm tall), weathered serene face, silver-streaked beard and hair tied in traditional topknot, penetrating gentle eyes, wearing dark indigo-black heavy cotton kimono robe with charcoal haori vest and woven obi sash, seated or standing with calm martial stillness"
    },
    {
        "id": "nn_c07_morgan",
        "name": "Morgan le Fay",
        "ko": "모건 르 페이 (마법사 사서)",
        "group": "소설 전용 캐릭터 (Novel Exclusive)",
        "height_cm": 168,
        "era": "Camelot / Magic Tree House",
        "age": "신비로운 마법사 (168cm)",
        "pages": [1, 2, 10],
        "source": "new",
        "historical_notes": "마법의 나무집 주인이자 카멜롯의 마법사 사서. 본편에서는 저주에 걸려 사라지고 쪽지와 'M' 표식·피넛을 통해 단서를 남김.",
        "prompt_token": "graceful enigmatic 38-year-old medieval enchantress librarian Morgan le Fay (168cm tall), long flowing silver-white hair, luminous gentle eyes, wearing deep midnight-blue velvet hooded cloak over silver-embroidered wool gown, holding ancient leather-bound book"
    },
]

# 6 Novel-Exclusive 4-View Backgrounds (to be newly generated)
NOVEL_BGS = [
    {
        "id": "nn_bg01_treehouse_woods",
        "name": "Frog Creek Woods & Magic Tree House",
        "ko": "프로그 크릭 숲과 마법의 나무집",
        "era": "Pennsylvania Twilight",
        "pages": [1, 2, 10],
        "source": "new",
        "description": "펜실베이니아 프로그 크릭 숲의 거대한 참나무 위 목조 나무집과 밧줄 사다리, 바닥의 빛나는 'M' 문양과 고서들.",
        "prompt_token": "wooden Magic Tree House perched high in the branches of a giant oak tree in leafy Pennsylvania Frog Creek woods at dusky twilight, hanging rope ladder, cozy wooden interior floor with carved glowing letter M and scattered antique books"
    },
    {
        "id": "nn_bg02_pine_forest_night",
        "name": "Moonlit Japanese Mountain Pine Forest",
        "ko": "달빛 비치는 일본 산악 소나무 숲",
        "era": "Sengoku Japan (Night)",
        "pages": [2, 3, 4, 7, 9],
        "source": "new",
        "description": "안개와 은빛 달빛이 스며드는 고대 일본의 울창한 소나무·삼나무 산림과 좁은 밤산길.",
        "prompt_token": "atmospheric ancient Japanese mountain pine and cedar forest at night illuminated by bright silver moonlight filtering through drifting mist, gnarled mossy pine trunks, shadowy forest floor with ferns and fallen needles"
    },
    {
        "id": "nn_bg03_icy_stream",
        "name": "Wild Icy Mountain Stream",
        "ko": "거칠고 차가운 산악 계곡물",
        "era": "Sengoku Japan (Night)",
        "pages": [4, 8],
        "source": "new",
        "description": "Ch.4 닌자들과의 도하 및 Ch.8 잭이 미끄러져 빠지는 거세고 얼음처럼 차가운 산악 급류와 이끼 낀 바위들.",
        "prompt_token": "wide rushing icy Japanese mountain stream at night under silver moonlight, foaming white rapids swirling around dark wet granite boulders, overhanging mossy pine branches, cold mist rising from dark water"
    },
    {
        "id": "nn_bg04_rocky_hillside",
        "name": "Steep Rocky Mountain Hillside",
        "ko": "가파른 바위 산비탈",
        "era": "Sengoku Japan (Night)",
        "pages": [5, 7, 8],
        "source": "new",
        "description": "Ch.5 젖은 운동화로 숨 가쁘게 오르고, Ch.7 사무라이를 피해 기어 내려가는 가파른 일본 산악 바위 언덕.",
        "prompt_token": "steep rocky Japanese mountain hillside at night under cool moonlight, jagged mossy stones, twisted dwarf pines, winding narrow dirt trail overlooking misty dark valley below"
    },
    {
        "id": "nn_bg05_master_cave",
        "name": "Ninja Master's Candlelit Mountain Cave",
        "ko": "촛불 켜진 닌자 마스터의 동굴",
        "era": "Sengoku Japan (Night)",
        "pages": [5, 6],
        "source": "new",
        "description": "Ch.5~6 닌자 마스터가 앉아 있는 암석 동굴. 따뜻한 촛불 불빛, 대나무 돗자리, 신비로운 고요함.",
        "prompt_token": "secluded ancient Japanese mountain stone cave interior at night warmly lit by flickering beeswax candles in iron holders, woven tatami straw mat on rock floor, dramatic warm amber light contrasting with cool blue moonlight at cave mouth"
    },
    {
        "id": "nn_bg06_samurai_valley_bridge",
        "name": "Moonlit Valley & Narrow Fallen-Branch Bridge",
        "ko": "사무라이 정찰 계곡과 좁은 통나무 다리",
        "era": "Sengoku Japan (Night)",
        "pages": [7, 8, 9],
        "source": "new",
        "description": "Ch.7~9 사무라이 전사들이 횃불을 들고 순찰하는 계곡과, Ch.9 잭과 애니가 피넛을 따라 건너는 급류 위 좁은 나뭇가지 다리.",
        "prompt_token": "dramatic moonlit Japanese mountain gorge at night with a narrow weathered fallen pine tree trunk spanning high across foaming icy rapids, distant warm flickering samurai patrol torches moving through misty valley trees"
    },
]

# Copy key linked Fact Tracker Ninjas & Samurai sheets for shared visual universe!
LINKED_FT_CHARS = [
    ("samurai_warrior", "Samurai Warrior (Fact Tracker Linked)"),
    ("daimyo_warlord", "Feudal Daimyo Warlord (Fact Tracker Linked)"),
    ("ninja_master_jonin", "Ninja Master Jonin (Fact Tracker Linked)"),
    ("shinobi_operative_genin", "Shinobi Operative Genin (Fact Tracker Linked)"),
]
LINKED_FT_BGS = [
    ("bg_countryside_fuji", "Ancient Japanese Countryside & Mt. Fuji (FT Linked)"),
    ("bg_iga_mountain_ninja_village", "Iga Mountain Ninja Village (FT Linked)"),
    ("bg_moonlit_castle_rooftops", "Moonlit Castle Rooftops (FT Linked)"),
    ("bg_mountain_waterfall_snow", "Mountain Waterfall & Gorge (FT Linked)"),
]

ft_chars_raw = json.load(open(os.path.join(FT_PROJ, 'data', 'characters.json'), encoding='utf-8'))
ft_bgs_raw = json.load(open(os.path.join(FT_PROJ, 'data', 'backgrounds.json'), encoding='utf-8'))
ft_c_map = {c['id']: c for c in (ft_chars_raw if isinstance(ft_chars_raw, list) else ft_chars_raw.get('characters', []))}
ft_b_map = {b['id']: b for b in (ft_bgs_raw if isinstance(ft_bgs_raw, list) else ft_bgs_raw.get('backgrounds', []))}

linked_chars_out = []
for cid, label in LINKED_FT_CHARS:
    src_img = os.path.join(FT_PROJ, 'assets', 'characters', f'{cid}.jpg')
    if os.path.exists(src_img) and cid in ft_c_map:
        shutil.copy2(src_img, os.path.join(PROJ, 'assets', 'characters', f'{cid}.jpg'))
        c = dict(ft_c_map[cid])
        c['group'] = 'Fact Tracker 연계 (Shared Universe)'
        c['source'] = 'fact_tracker'
        c['pages'] = c.get('pages', [7, 8])
        c['age'] = c.get('age', 'Sengoku Japan')
        c['historical_notes'] = '[Fact Tracker: Ninjas and Samurai 연계] ' + c.get('historical_notes', '')
        linked_chars_out.append(c)

linked_bgs_out = []
for bid, label in LINKED_FT_BGS:
    src_img = os.path.join(FT_PROJ, 'assets', 'backgrounds', f'{bid}.jpg')
    if os.path.exists(src_img) and bid in ft_b_map:
        shutil.copy2(src_img, os.path.join(PROJ, 'assets', 'backgrounds', f'{bid}.jpg'))
        b = dict(ft_b_map[bid])
        b['source'] = 'fact_tracker'
        b['pages'] = b.get('pages', [3, 7])
        b['description'] = '[Fact Tracker: Ninjas and Samurai 연계] ' + b.get('description', '')
        linked_bgs_out.append(b)

all_chars = NOVEL_CHARS + linked_chars_out
all_bgs = NOVEL_BGS + linked_bgs_out

with open(os.path.join(DATA_DIR, 'characters.json'), 'w', encoding='utf-8') as f:
    json.dump({'characters': all_chars}, f, ensure_ascii=False, indent=2)
with open(os.path.join(DATA_DIR, 'backgrounds.json'), 'w', encoding='utf-8') as f:
    json.dump({'backgrounds': all_bgs}, f, ensure_ascii=False, indent=2)

# Build the 14 NEW consistency prompts (7 chars + 1 height lineup + 6 bgs)
CONS_PROMPTS = []
for c in NOVEL_CHARS:
    if c['id'] == 'nn_c03_peanut':
        prompt = (
            f"Photorealistic animal character consistency reference sheet on clean neutral light-gray studio backdrop, "
            f"4 angles side by side (front sitting, side profile, three-quarter curious look, macro face close-up), "
            f"exact same tiny mouse across all views: {c['prompt_token']}. {STYLE_PREFIX} No text labels."
        )
    else:
        prompt = (
            f"Character consistency reference turnaround sheet on clean neutral light-gray studio backdrop, "
            f"3 full-body views side by side (front view, three-quarter view, side profile view) plus 1 upper-body portrait close-up on the right, "
            f"exact same person across all views: {c['prompt_token']}. {STYLE_PREFIX} No text labels."
        )
    CONS_PROMPTS.append({'id': c['id'], 'type': 'character', 'name': c['name'], 'prompt': prompt})

# 1 Novel Height Comparison Lineup
CONS_PROMPTS.append({
    'id': 'nn_lineup_novel_cast',
    'type': 'lineup',
    'name': 'Night of the Ninjas Cast Height Lineup (182cm → 122cm + Peanut)',
    'prompt': (
        "Full-body height comparison lineup photograph on clean neutral studio backdrop with subtle horizontal height scale lines in background, "
        "standing side by side facing forward from tallest on left to shortest on right: "
        "1) 182cm Tall Ninja in dark charcoal shinobi garb, face wrap, sword on back, "
        "2) 170cm 65-year-old Ninja Master in dark indigo kimono and haori vest, "
        "3) 168cm Morgan le Fay with silver-white hair in midnight-blue velvet cloak, "
        "4) 162cm Short Ninja in dark black shinobi tunic and face wrap, "
        "5) 130cm 8-year-old boy Jack with round glasses, navy pullover hoodie, long khaki pants, tan backpack, canvas sneakers, "
        "6) 122cm 7-year-old girl Annie with blonde twin pigtails, sage-green pullover hoodie with tiny brown mouse Peanut peeking from front kangaroo pouch, blue jeans, white sneakers. "
        f"Exact relative height proportions strictly preserved. {STYLE_PREFIX} No text labels."
    )
})

for b in NOVEL_BGS:
    CONS_PROMPTS.append({
        'id': b['id'],
        'type': 'background',
        'name': b['name'],
        'prompt': (
            f"Location consistency 2x2 four-view reference sheet (4 equal panels separated by thin clean white borders: "
            f"top-left wide establishing shot, top-right dramatic low-angle detail, bottom-left alternate atmosphere angle, bottom-right close environmental texture) "
            f"of the exact same cinematic location: {b['prompt_token']}. "
            f"Uninhabited location reference without foreground characters. {STYLE_PREFIX} No text labels."
        )
    })

out_cons = {'count': len(CONS_PROMPTS), 'sheets': CONS_PROMPTS}
with open(os.path.join(DATA_DIR, 'consistency_prompts.json'), 'w', encoding='utf-8') as f:
    json.dump(out_cons, f, ensure_ascii=False, indent=2)
if os.path.exists(ASIDE_PWD):
    with open(os.path.join(ASIDE_PWD, 'ninjas_novel_consistency_14.json'), 'w', encoding='utf-8') as f:
        json.dump(out_cons, f, ensure_ascii=False, indent=2)

print(f"Built {len(NOVEL_CHARS)} new chars + {len(linked_chars_out)} FT-linked chars, {len(NOVEL_BGS)} new bgs + {len(linked_bgs_out)} FT-linked bgs -> {len(CONS_PROMPTS)} new consistency prompts staged!")
