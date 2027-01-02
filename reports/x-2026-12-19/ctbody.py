#!/usr/bin/env python3
import os, re, glob
from html.parser import HTMLParser

class P(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_art = 0
        self.skip = 0
        self.cur = []
        self.paras = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'article':
            self.in_art += 1
        if tag in ('script', 'style', 'noscript'):
            self.skip += 1
        if tag in ('p', 'h2', 'h3') and self.in_art:
            self.cur = []
    def handle_endtag(self, tag):
        if tag == 'article' and self.in_art:
            self.in_art -= 1
        if tag in ('script', 'style', 'noscript') and self.skip:
            self.skip -= 1
        if tag in ('p', 'h2', 'h3') and self.in_art and self.cur:
            t = ' '.join(''.join(self.cur).split())
            if len(t) > 30:
                self.paras.append(t)
            self.cur = []
    def handle_data(self, data):
        if self.in_art and not self.skip:
            self.cur.append(data)

d = os.path.dirname(os.path.abspath(__file__))
out = []
for f in sorted(glob.glob(os.path.join(d, 'ct-*.htm'))):
    if f.endswith('ct-home.htm') or 'broadridge' in f:
        continue
    with open(f, encoding='utf-8', errors='replace') as fh:
        h = fh.read()
    p = P()
    p.feed(h)
    out.append(f"=== {os.path.basename(f)} ({len(p.paras)} paras)")
    for t in p.paras[:8]:
        out.append('  - ' + t[:400])
with open(os.path.join(d, 'ct-body.txt'), 'w', encoding='utf-8') as fh:
    fh.write('\n'.join(out))
print('ok')
