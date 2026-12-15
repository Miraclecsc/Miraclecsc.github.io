#!/usr/bin/env python3
"""Check local links, content counts, identifiers, and section order."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import json

ROOT=Path(__file__).resolve().parents[1]
class Page(HTMLParser):
    def __init__(self):
        super().__init__(); self.ids=[]; self.refs=[]; self.sections=[]; self.images=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:self.ids.append(a['id'])
        if tag=='section':self.sections.append(a.get('id'))
        for key in ('href','src'):
            if key in a:self.refs.append(a[key])
        if tag=='img':self.images.append(a)
page=Page(); content=(ROOT/'index.html').read_text();page.feed(content)
assert len(page.ids)==len(set(page.ids)), 'Duplicate IDs'
assert page.sections==['about-me','education','news','publications','experience','honors']
for ref in page.refs:
    if ref.startswith('#'):assert ref[1:] in page.ids,ref
    elif not urlsplit(ref).scheme:
        assert (ROOT/unquote(urlsplit(ref).path)).exists(),ref
for img in page.images:
    assert 'alt' in img and img.get('width') and img.get('height'),img
    assert img['alt'] or img.get('aria-hidden')=='true',img
papers=json.loads((ROOT/'data/publications.json').read_text())
assert sum(p['status']=='accepted' for p in papers)==10
assert sum(p['status']=='preprint' for p in papers)==5
assert all(p['id'] in page.ids and p['summary'] in content for p in papers if p['status']=='accepted')
assert 'preprints' not in page.ids
assert all(p['id'] not in page.ids and p['summary'] in content for p in papers if p['status']=='preprint')
assert 'Lorem' not in content and '{{' not in content and 'YOUR_' not in content
assert 'Shuochen Chang' in content and 'avatar.jpg' in content
print(f'PASS: six sections in order, 10 visible papers, 5 preprints preserved in comments, {len(page.images)} images, all local links and anchors resolve.')
