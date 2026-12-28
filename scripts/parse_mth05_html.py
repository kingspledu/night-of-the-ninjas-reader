import json
import os
import re
import urllib.request
from bs4 import BeautifulSoup

PROJ = r'C:\Users\고보민\.gemini\antigravity\scratch\night-of-the-ninjas-reader'
DATA_DIR = os.path.join(PROJ, 'data')
RAW_DIR = os.path.join(DATA_DIR, 'source_parts')
os.makedirs(RAW_DIR, exist_ok=True)

BASE = 'https://kingspledu.github.io/mth05-reading-room/'

# Magic Tree House #5: Night of the Ninjas (Random House, 69 pages)
# 10 chapters across 13 HTML parts
PARTS_META = [
    (1, 'part-01-01.html', '1. Back into the Woods', 1, 7),
    (2, 'part-02-01.html', '2. The Book', 8, 13),
    (3, 'part-03-01.html', '3. Eek!', 14, 19),
    (4, 'part-04-01.html', '4. Night Crossing', 20, 24),
    (4, 'part-04-02.html', '4. Night Crossing', 25, 29),
    (5, 'part-05-01.html', '5. Up the Mountain', 30, 35),
    (6, 'part-06-01.html', '6. Shadow Warrior', 36, 42),
    (7, 'part-07-01.html', '7. To the East', 43, 46),
    (7, 'part-07-02.html', '7. To the East', 47, 50),
    (8, 'part-08-01.html', '8. The Icy Stream', 51, 56),
    (9, 'part-09-01.html', '9. Mouse Walk', 57, 60),
    (9, 'part-09-02.html', '9. Mouse Walk', 61, 64),
    (10, 'part-10-01.html', '10. Night-Night', 65, 69),
]

ABBREV_RE = re.compile(r'\b(?:Mr|Mrs|Ms|Dr|St|Jr|Sr)\.$')


def split_sentences(para_text):
    """Split a story paragraph into clean sentences without breaking dialogue or abbreviations."""
    s = re.sub(r'\s+', ' ', para_text).strip()
    if not s:
        return []
    # Tokenize by spaces and split after sentence-ending punctuation (. ! ? optionally followed by closing quote)
    tokens = s.split(' ')
    out = []
    buf = []
    for i, tok in enumerate(tokens):
        buf.append(tok)
        clean_end = tok.rstrip('”"\'’)')
        is_end = bool(re.search(r'[.!?]$', clean_end)) and not ABBREV_RE.search(clean_end)
        # Don't split if next token starts with lowercase (e.g. `"Wait!" said Annie.`)
        next_tok = tokens[i + 1] if i + 1 < len(tokens) else ''
        next_clean = next_tok.lstrip('“"\'‘(')
        if is_end and next_clean and next_clean[0].islower():
            is_end = False
        if is_end:
            out.append(' '.join(buf).strip())
            buf = []
    if buf:
        out.append(' '.join(buf).strip())
    return [x for x in out if x]


def main():
    chapters_by_num = {}
    for ch_num, fn, ch_title, p_start, p_end in PARTS_META:
        raw_p = os.path.join(RAW_DIR, fn)
        if not os.path.exists(raw_p):
            html = urllib.request.urlopen(BASE + fn, timeout=20).read().decode('utf-8', 'replace')
            with open(raw_p, 'w', encoding='utf-8') as f:
                f.write(html)
        else:
            html = open(raw_p, encoding='utf-8').read()

        soup = BeautifulSoup(html, 'html.parser')
        art = soup.select_one('article, main') or soup
        # Extract chapter heading if available
        h_el = art.select_one('h2, h3')
        h_txt = h_el.get_text(' ', strip=True) if h_el else ''

        part_sents = []
        part_paras = []
        for p in art.select('p'):
            if p.find_parent('figcaption'):
                continue
            # Preserve italics as *text*
            p_clone = BeautifulSoup(str(p), 'html.parser').find('p')
            for em in p_clone.find_all(['em', 'i']):
                em.replace_with(f"*{em.get_text(' ', strip=True)}*")
            txt = re.sub(r'\s+', ' ', p_clone.get_text(' ')).strip()
            if not txt:
                continue
            # Skip UI nav/footer boilerplate if any
            if re.match(r'^(Previous|Next|Chapter \d+|Part \d+|←|→)', txt) and len(txt) < 35:
                continue
            part_paras.append(txt)
            sents = split_sentences(txt)
            part_sents.extend(sents)

        # Assign original book pages proportionally within [p_start, p_end]
        n = len(part_sents)
        span = p_end - p_start + 1
        sent_objs = []
        for i, stxt in enumerate(part_sents):
            orig_p = p_start + int((i * span) / max(1, n))
            if orig_p > p_end:
                orig_p = p_end
            sent_objs.append({'text': stxt, 'orig_page': orig_p})

        if ch_num not in chapters_by_num:
            chapters_by_num[ch_num] = {
                'book_page': ch_num,
                'chapter': ch_title,
                'orig_page_start': p_start,
                'orig_page_end': p_end,
                'headings': [ch_title] + ([h_txt] if h_txt and h_txt != ch_title else []),
                'body_paragraphs': [],
                'sentences': [],
                'sidebars': [],
                'captions': [],
            }
        else:
            chapters_by_num[ch_num]['orig_page_end'] = p_end

        chapters_by_num[ch_num]['body_paragraphs'].extend(part_paras)
        chapters_by_num[ch_num]['sentences'].extend(sent_objs)

    pages_out = []
    total_sents = 0
    for ch_num in sorted(chapters_by_num.keys()):
        ch = chapters_by_num[ch_num]
        ch['orig_page_range'] = f"p.{ch['orig_page_start']}–{ch['orig_page_end']}"
        total_sents += len(ch['sentences'])
        pages_out.append(ch)
        print(f"  Ch.{ch_num:02d} ({ch['orig_page_range']:7s}): {ch['chapter']:28s} -> {len(ch['sentences']):3d} sentences")

    out = {
        'title': 'Night of the Ninjas',
        'subtitle': 'Magic Tree House #5 — Complete 1:1 Dynamic Cinematic Reader (Linked with Fact Tracker)',
        'source_url': BASE,
        'total_chapters': len(pages_out),
        'total_sentences': total_sents,
        'pages': pages_out,
    }
    out_path = os.path.join(DATA_DIR, 'book_text.json')
    with open(out_path, 'w', encoding='utf-8') as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    print(f"\nSaved {out_path} | Chapters: {len(pages_out)} | Total sentences: {total_sents}")


if __name__ == '__main__':
    main()
