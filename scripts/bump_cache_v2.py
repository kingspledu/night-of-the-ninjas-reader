import json, os

PROJ = r'C:\Users\고보민\.gemini\antigravity\scratch\night-of-the-ninjas-reader'
scenes = json.load(open(os.path.join(PROJ, 'data', 'scenes.json'), encoding='utf-8'))['scenes']
man = {sc['scene_id']: f"assets/scenes/{sc['scene_id']}.jpg?v=2" for sc in scenes}
with open(os.path.join(PROJ, 'data', 'illustrations_manifest.js'), 'w', encoding='utf-8') as f:
    f.write('window.ILLUSTRATIONS_MANIFEST = ' + json.dumps(man, ensure_ascii=False) + ';\n')
idx_p = os.path.join(PROJ, 'index.html')
idx = open(idx_p, encoding='utf-8').read().replace('data/illustrations_manifest.js?v=930', 'data/illustrations_manifest.js?v=931')
open(idx_p, 'w', encoding='utf-8').write(idx)
print('Applied ?v=2 cache-bust on all 930 scenes + ?v=931 in index.html!')
