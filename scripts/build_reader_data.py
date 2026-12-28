import json
import os

PROJ = r'C:\Users\고보민\.gemini\antigravity\scratch\night-of-the-ninjas-reader'
DATA_DIR = os.path.join(PROJ, 'data')
SRC_INDEX = r'C:\Users\고보민\.gemini\antigravity\scratch\knights-castles-reader\index.html'

VOCAB_DICT = {
    'ninja': {'phon': '/ˈnɪn.dʒə/', 'def': '닌자 — 고대 일본에서 은밀한 정찰과 자연의 지혜를 활용하던 그림자 전사'},
    'samurai': {'phon': '/ˈsæm.ʊ.raɪ/', 'def': '사무라이 — 고대 일본의 무사 계급으로 갑옷과 검을 지닌 전사'},
    'master': {'phon': '/ˈmæs.tər/', 'def': '스승(마스터) — 무예와 지혜의 경지에 오른 지도자'},
    'moonstone': {'phon': '/ˈmuːn.stoʊn/', 'def': '문스톤 — 달빛처럼 은은하게 빛나는 신비로운 보석'},
    'spell': {'phon': '/spel/', 'def': '마법, 주문 — 모건 르 페이가 걸린 신비한 마법'},
    'pouch': {'phon': '/paʊtʃ/', 'def': '주머니 — 애니의 스웨트셔츠 앞쪽에 달린 캥거루 주머니'},
    'sweatshirt': {'phon': '/ˈswet.ʃɜːrt/', 'def': '스웨트셔츠(후드티) — 두툼한 면 소재의 긴팔 상의'},
    'hood': {'phon': '/hʊd/', 'def': '후드(모자) — 스웨트셔츠에 달려 머리를 덮을 수 있는 모자'},
    'shiver': {'phon': '/ˈʃɪv.ər/', 'def': '몸을 떨다 — 추위나 두려움으로 부르르 떨다'},
    'whisper': {'phon': '/ˈwɪs.pər/', 'def': '속삭이다 — 남에게 들리지 않게 아주 작은 소리로 말하다'},
    'shadow': {'phon': '/ˈʃæd.oʊ/', 'def': '그림자 — 어둠 속이나 달빛 아래 생기는 어두운 형태'},
    'stream': {'phon': '/striːm/', 'def': '시냇물, 계곡물 — 산속을 흐르는 차갑고 거센 물줄기'},
    'icy': {'phon': '/ˈaɪ.si/', 'def': '얼음처럼 차가운 — 뼈까지 시릴 정도로 매우 찬'},
    'current': {'phon': '/ˈkɜːr.ənt/', 'def': '물살, 급류 — 강이나 계곡물이 빠르게 흐르는 힘'},
    'swirl': {'phon': '/swɜːrl/', 'def': '소용돌이치다 — 물이나 안개가 빙글빙글 돌며 흐르다'},
    'cave': {'phon': '/keɪv/', 'def': '동굴 — 산속 바위 안에 형성된 어둡고 은밀한 공간'},
    'torch': {'phon': '/tɔːrtʃ/', 'def': '횃불 — 밤에 길을 밝히기 위해 불을 붙인 막대'},
    'bamboo': {'phon': '/bæmˈbuː/', 'def': '대나무 — 일본 산림에 자라며 가볍고 튼튼해 갑옷·도구에 쓰인 식물'},
    'armor': {'phon': '/ˈɑːr.mər/', 'def': '갑옷 — 전투에서 몸을 보호하기 위해 입는 방어구'},
    'branch': {'phon': '/bræntʃ/', 'def': '나뭇가지 — 계곡 위에 걸쳐져 다리 역할을 한 쓰러진 나뭇가지'},
    'balance': {'phon': '/ˈbæl.əns/', 'def': '균형 — 좁은 나뭇가지 위에서 넘어지지 않도록 중심을 잡는 것'},
    'crouch': {'phon': '/kraʊtʃ/', 'def': '웅크리다 — 들키지 않으려고 몸을 낮추어 쪼그리다'},
    'creep': {'phon': '/kriːp/', 'def': '살금살금 기다 — 소리 없이 조심스럽게 움직이다'},
    'nature': {'phon': '/ˈneɪ.tʃər/', 'def': '자연 — 닌자 마스터가 강조한 세 가지 가르침(자연을 이용하고, 자연이 되고, 자연을 따르라)'},
    'vanish': {'phon': '/ˈvæn.ɪʃ/', 'def': '사라지다 — 흔적도 없이 눈앞에서 감쪽같이 없어지다'},
    'glow': {'phon': '/ɡloʊ/', 'def': '은은히 빛나다 — 어둠 속에서 부드러운 빛을 내다'},
    'sneaker': {'phon': '/ˈsniː.kər/', 'def': '운동화 — 잭과 애니가 신고 있는 캔버스 운동화'},
    'squishy': {'phon': '/ˈskwɪʃ.i/', 'def': '질척거리는 — 물에 젖은 운동화에서 나는 찌걱찌걱한 느낌과 소리'},
    'pant': {'phon': '/pænt/', 'def': '헐떡이다 — 가파른 산길을 올라 숨을 거칠게 몰아쉬다'},
    'lantern': {'phon': '/ˈlæn.tərn/', 'def': '등불 — 어두운 밤길을 비추는 손잡이 달린 불빛'},
}

def main():
    book = json.load(open(os.path.join(DATA_DIR, 'book_text.json'), encoding='utf-8'))
    scenes = json.load(open(os.path.join(DATA_DIR, 'scenes.json'), encoding='utf-8'))['scenes']

    toc = []
    for pg in book['pages']:
        toc.append({
            'title': pg['chapter'],
            'chapter': pg['chapter'],
            'page': pg['book_page'],
            'orig_page_range': pg['orig_page_range'],
        })

    bundle = {
        'title': 'Night of the Ninjas',
        'subtitle': 'Magic Tree House #5 — 930-Scene 1:1 Dynamic Cinematic Reader (Linked with Fact Tracker)',
        'toc': toc,
        'pages': book['pages'],
        'scenes': scenes,
    }
    with open(os.path.join(DATA_DIR, 'reader_bundle.js'), 'w', encoding='utf-8') as f:
        f.write('window.READER_DATA = ' + json.dumps(bundle, ensure_ascii=False) + ';\n')

    with open(os.path.join(DATA_DIR, 'vocab_dict.js'), 'w', encoding='utf-8') as f:
        f.write('window.VOCAB_DICT = ' + json.dumps(VOCAB_DICT, ensure_ascii=False) + ';\n')

    man_path = os.path.join(DATA_DIR, 'illustrations_manifest.js')
    if not os.path.exists(man_path):
        with open(man_path, 'w', encoding='utf-8') as f:
            f.write('window.ILLUSTRATIONS_MANIFEST = {};\n')

    s = open(SRC_INDEX, encoding='utf-8').read()
    reps = [
        ('Knights and Castles — Original Text Reader (115p · 620 Scenes)',
         'Night of the Ninjas — Dynamic Cinematic Reader (69p · 930 Scenes)'),
        ('🏰 Knights &amp; Castles', '🥷 Night of the Ninjas'),
        ('전권 13장 620문장 · 1문장 1삽화 1:1 전면 재제작', '전권 10장 930문장 · 1문장 1삽화 초역동 시네마틱 재제작 (Fact Tracker 연계)'),
        ('예: knight, castle, moat, trebuchet, joust, armor',
         '예: ninja, samurai, Peanut, moonstone, master, stream'),
        ('Scene 1 / 620', 'Scene 1 / 930'),
        ('data/reader_bundle.js?v=621', 'data/reader_bundle.js?v=930'),
        ('data/vocab_dict.js?v=620', 'data/vocab_dict.js?v=930'),
        ('data/illustrations_manifest.js?v=620', 'data/illustrations_manifest.js?v=930'),
        ("'kc_", "'nn_"),
        ('p.book_page >= 1 && p.book_page <= 13', 'p.book_page >= 1 && p.book_page <= 10'),
        ('Math.max(1, Math.min(13, parseInt(m[1], 10)))', 'Math.max(1, Math.min(10, parseInt(m[1], 10)))'),
        ('<a class="tb-btn" href="hub.html">📦 제작 허브</a>',
         '<a class="tb-btn" href="https://kingspledu.github.io/ninjas-and-samurai-reader/" target="_blank">📚 Fact Tracker ↗</a>\n    <a class="tb-btn" href="hub.html">📦 제작 허브</a>'),
    ]
    for old, new in reps:
        s = s.replace(old, new)

    assert 'data/illustrations_manifest.js?v=930' in s
    assert 'renderSentenceRefBadge(sc)' in s
    with open(os.path.join(PROJ, 'index.html'), 'w', encoding='utf-8') as f:
        f.write(s)

    print(f"Built Night of the Ninjas reader_bundle.js ({len(scenes)} scenes), vocab_dict.js ({len(VOCAB_DICT)}), index.html OK!")

if __name__ == '__main__':
    main()
