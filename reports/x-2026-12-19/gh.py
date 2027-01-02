#!/usr/bin/env python3
import json, os

d = os.path.dirname(os.path.abspath(__file__))
out = []

def load(fn):
    with open(os.path.join(d, fn)) as fh:
        return json.load(fh)

try:
    comm = load('gh-agent.json')
    out.append(f"--- hermes-agent commits: {len(comm)}")
    for c in comm[:15]:
        out.append(f"{c['sha'][:7]} {c['commit']['author']['date']} {c['commit']['author']['name']} :: {c['commit']['message'].splitlines()[0]}")
except Exception as e:
    out.append(f"gh-agent ERR {e}")

try:
    comm = load('gh-plugins.json')
    out.append(f"--- hermes-official-plugins commits: {len(comm)}")
    for c in comm[:8]:
        out.append(f"{c['sha'][:7]} {c['commit']['author']['date']} {c['commit']['author']['name']} :: {c['commit']['message'].splitlines()[0]}")
except Exception as e:
    out.append(f"gh-plugins ERR {e}")

try:
    comm = load('gh-selfevo.json')
    out.append(f"--- hermes-agent-self-evolution commits: {len(comm)}")
    for c in comm[:5]:
        out.append(f"{c['sha'][:7]} {c['commit']['author']['date']} {c['commit']['author']['name']} :: {c['commit']['message'].splitlines()[0]}")
except Exception as e:
    out.append(f"gh-selfevo ERR {e}")

try:
    rel = load('gh-releases.json')
    out.append(f"--- releases: {len(rel)}")
    for r in rel[:3]:
        body = (r.get('body') or '').replace('\r', '')
        out.append(f"{r.get('tag_name')} name={r.get('name')} published={r.get('published_at')} prerelease={r.get('prerelease')} assets={len(r.get('assets') or [])}")
        out.append(body[:1500])
except Exception as e:
    out.append(f"gh-releases ERR {e}")

# t.co expanded urls from X json
import glob
out.append("--- expanded urls per file")
for f in sorted(glob.glob(os.path.join(d, 'core-*.json')) + glob.glob(os.path.join(d, 'kw-*.json'))):
    try:
        with open(f) as fh:
            j = json.load(fh)
    except Exception:
        continue
    for p in (j.get('data') or []):
        ents = p.get('entities') or {}
        urls = ents.get('urls') or []
        if urls:
            for u in urls:
                out.append(f"{os.path.basename(f)} id={p.get('id')} {u.get('expanded_url')}")

with open(os.path.join(d, 'gh-digest.txt'), 'w') as fh:
    fh.write('\n'.join(out))
print('ok', len(out))
