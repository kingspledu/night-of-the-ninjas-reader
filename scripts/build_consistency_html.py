import os
import re

SRC = r'C:\Users\고보민\.gemini\antigravity\scratch\knights-castles-reader\consistency.html'
DST = r'C:\Users\고보민\.gemini\antigravity\scratch\night-of-the-ninjas-reader\consistency.html'

s = open(SRC, encoding='utf-8').read()
reps = [
    ('Knights and Castles — Character &amp; Background Consistency Bible', 'Night of the Ninjas — Character &amp; Background Consistency Bible (Fact Tracker Linked)'),
    ('🏰 Knights &amp; Castles', '🥷 Night of the Ninjas'),
    ('Magic Tree House Fact Tracker: <em>Knights and Castles</em> — 전체 캐릭터 &amp; 모든 배경 일관성 바이블',
     'Magic Tree House #5: <em>Night of the Ninjas</em> — Fact Tracker 연계 캐릭터·배경 일관성 바이블'),
    ('캐릭터 (24)', '캐릭터 (11 · 신규 7 + FT연계 4)'),
    ('키 비교 라인업 (2)', '키 비교 라인업 (1)'),
    ('배경 4뷰 (20)', '배경 4뷰 (10 · 신규 6 + FT연계 4)'),
    ('등장인물 단독 시트: <strong>24명</strong>', '등장인물 시트: <strong>11명 (소설 신규 7 + FT연계 4)</strong>'),
    ('키 비교 라인업: <strong>2종 (182cm → 122cm)</strong>', '키 비교 라인업: <strong>1종 (182cm → 122cm + Peanut)</strong>'),
    ('핵심 배경 4뷰 시트: <strong>20곳</strong>', '핵심 배경 4뷰 시트: <strong>10곳 (소설 신규 6 + FT연계 4)</strong>'),
    ('모트-앤-베일리/동심원 성채 구분 · 사슬/판금갑옷 시대 고증 · 판타지 뿔 투구 금지 · 중세 일상 검증',
     '원문 100% 복장 대조(애니 캥거루 포켓·끈 달린 후드, 잭 긴 바지·후드) · 4단계 복장 상태 연속성 · Fact Tracker 세계관 연계'),
    ('중세 유럽(11~15세기 성채·기사·공성전) 역사 고증 검증 완료 (46종 시트)',
     '소설 원문 10장 930문장 대조 · Fact Tracker: Ninjas and Samurai 세계관 100% 연계 (22종 통합 시트)'),
    ('assets/lineups/lineup_1_nobility_knights.jpg', 'assets/lineups/nn_lineup_novel_cast.jpg'),
    ('키 비교 라인업 1 — 기사 · 왕족 · 영주 · 병사 (182cm → 165cm)', 'Night of the Ninjas Cast 키 비교 라인업 (182cm → 122cm + Peanut)'),
    ('전체 24명 신장(cm) 비교 스케일표', '등장인물 신장(cm) 비교 스케일표'),
    ('kc_theme', 'nn_cons_theme'),
    ('data/consistency_bundle.js?v=2', 'data/consistency_bundle.js?v=1'),
    ("const bgEras = ['ALL', '11th–13th c. Early Castles', '13th–15th c. Knights & Life', 'Modern Research'];",
     "const bgEras = ['ALL', 'Novel Exclusive (Night)', 'Fact Tracker Linked'];"),
]
for old, new in reps:
    s = s.replace(old, new)

# Remove second lineup card since we have 1 unified novel cast lineup
s = re.sub(r'<div class="lineup-card">\s*<h2>키 비교 라인업 2.*?</div>\s*</div>', '</div>', s, flags=re.S)
s = re.sub(r'<div class="lineup-card">\s*<h2>키 비교 라인업 2[^<]*</h2>.*?</div>', '', s, flags=re.S)

# Replace matchEra function cleanly
s = re.sub(
    r'function matchEra\(bg, cat\)\s*\{.*?\}',
    """function matchEra(bg, cat) {
  if (cat === 'ALL') return true;
  if (cat === 'Fact Tracker Linked') return bg.source === 'fact_tracker';
  return bg.source !== 'fact_tracker';
}""",
    s, flags=re.S
)

# Replace History rules with Night of the Ninjas continuity rules
new_rules = """    <div class="rules-grid">
      <div class="rule-card"><h3>1. 잭 &amp; 애니 소설 원문 100% 맞춤 복장</h3><p>기존 Fact Tracker의 얼굴·신장(130cm/122cm)은 그대로 계승하고, 원문 핵심 단서에 맞춰 잭은 네이비 풀오버 후드티·긴 카키 바지·탄색 배낭, 애니는 생쥐 Peanut이 들어가는 캥거루 포켓·끈 달린 세이지그린 후드티·청바지·흰 운동화/양말로 제작했습니다.</p></div>
      <div class="rule-card"><h3>2. 4단계 복장 상태 연속성 자동 반영</h3><p>Ch.1~4 초(마른 상태·포켓 속 Peanut) → Ch.4 후~6(계곡 도하 후 젖은 운동화) → Ch.7(둘 다 후드 쓰고 끈 묶음) → Ch.8~10(잭 흠뻑 젖음·후드 벗음·Ch.10 애니 양말 침대)을 전 문장에 자동 연동했습니다.</p></div>
      <div class="rule-card"><h3>3. Fact Tracker: Ninjas and Samurai 세계관 연계</h3><p>사무라이 전사·다이묘·닌자 시노비·고대 일본 산촌·이가 닌자 마을 등 기존 Fact Tracker의 검수 완료 시트를 직접 연계해 소설과 논픽션이 하나의 실사 세계관으로 이어집니다.</p></div>
      <div class="rule-card"><h3>4. 초역동적 시네마틱 8종 화각 (중복 0%)</h3><p>익스트림 로우앵글·버즈아이 부감·더치 틸트·달빛 역광 실루엣·매크로 클로즈업 등 8종 영화적 화각을 연속 중복 0%로 배분해 밤산행과 추격전의 긴장감을 극대화했습니다.</p></div>
    </div>"""
s = re.sub(r'    <div class="rules-grid">.*?</div>\s*</section>', new_rules + '\n  </section>', s, flags=re.S)

# Add link to Fact Tracker Ninjas right next to hub link
s = s.replace(
    '<a class="util-btn" href="hub.html">📦 제작 허브</a>',
    '<a class="util-btn" href="https://kingspledu.github.io/ninjas-and-samurai-reader/" target="_blank">📚 Fact Tracker 연계 ↗</a>\n      <a class="util-btn" href="hub.html">📦 제작 허브</a>'
)

with open(DST, 'w', encoding='utf-8') as f:
    f.write(s)
print('Generated', DST, len(s), 'bytes')
