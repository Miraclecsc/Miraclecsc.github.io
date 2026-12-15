#!/usr/bin/env python3
"""Render the complete static homepage. Python 3 standard library only."""
from pathlib import Path
from html import escape as esc
import json
import hashlib

ROOT = Path(__file__).resolve().parents[1]
papers = json.loads((ROOT/'data/publications.json').read_text())
news = json.loads((ROOT/'data/news.json').read_text())

def render_paper(p):
    authors = ', '.join('<strong>'+esc(a)+'</strong>' if a.startswith('Shuochen Chang') else esc(a) for a in p['authors'])
    links = ''.join(f'<a href="{esc(x["url"],quote=True)}">{esc(x["label"])}</a>' for x in p['links'])
    img = ''
    if p['image']:
        img = f'<a class="paper-figure" href="{esc(p["image"])}" aria-label="View figure: {esc(p["title"],quote=True)}"><img src="{esc(p["image"])}" alt="{esc(p["image_alt"],quote=True)}" loading="lazy" width="640" height="400"></a>'
    return f'''<article class="paper {'has-figure' if img else 'text-only'}" id="{p['id']}">
      {img}
      <div class="paper-body">
        <div class="paper-meta"><span class="venue {'under-review' if p['status']=='preprint' else ''}">{esc(p['venue'])}</span><span class="author-role">{esc(p['role'])}</span></div>
        <h4>{esc(p['title'])}</h4>
        <p class="paper-summary">{esc(p['summary'])}</p>
        <p class="authors">{authors}</p>
        {f'<div class="paper-links">{links}</div>' if links else ''}
      </div>
    </article>'''

news_html='\n'.join(f'<li><a class="news-date" href="#{n["paper_ids"][0]}" aria-label="Related paper, {n["month"]}"><time datetime="{n["month"].replace(".","-")}">{n["month"]}</time></a><span>🎉 {esc(n["text"].rstrip(".!"))}!</span></li>' for n in news)
template=(ROOT/'scripts/page.html').read_text()
template=template.replace('{{ACCEPTED_COUNT}}', str(sum(p['status']=='accepted' for p in papers)))
template=template.replace('{{PREPRINT_COUNT}}', str(sum(p['status']=='preprint' for p in papers)))
template=template.replace('{{STYLE_VERSION}}', hashlib.sha256((ROOT/'assets/css/style.css').read_bytes()).hexdigest()[:12])
for key,value in {'NEWS':news_html,'ACCEPTED':'\n'.join(render_paper(p) for p in papers if p['status']=='accepted'),'PREPRINTS':'\n'.join(render_paper(p) for p in papers if p['status']=='preprint')}.items():
    template=template.replace('{{'+key+'}}',value)
(ROOT/'index.html').write_text('\n'.join(line.rstrip() for line in template.splitlines())+'\n')
print(f'Built index.html: {len(papers)} papers, {len(news)} news items.')
