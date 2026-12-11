#!/usr/bin/env python3
"""Build «مهجة الفؤاد» poster HTML from the Warraq model (muhjat.warraq.json)."""
import json, html, sys
src, tpl, out = 'muhjat.warraq.json', 'poster-template.html', sys.argv[1] if len(sys.argv) > 1 else 'muhjat-alfuad-final.html'
GOLD_WORDS = ['التسنيمٌ']          # words shown in clean glowing gold
FIXES = {'الفؤاد ِ': 'الفؤادِ'}    # detached kasra typed after a space

d = json.load(open(src, encoding='utf-8'))
verses = [b['parts'] for b in d['blocks'] if b['type'] == 'verse']

def cell(t):
    for k, v in FIXES.items(): t = t.replace(k, v)
    t = html.escape(t)
    for w in GOLD_WORDS: t = t.replace(w, f'<span class="gold">{w}</span>')
    return f'<span class="s"><span class="t">{t}</span></span>'

rows = '\n'.join(f'<div class="bayt">{cell(a)}<span class="mid"></span>{cell(b)}</div>' for a, b in verses)
open(out, 'w', encoding='utf-8').write(open(tpl, encoding='utf-8').read().replace('{{ROWS}}', rows))
print(out, len(verses), 'verses')
