import json,glob
for f in glob.glob('/root/.hermes/profiles/raziel-news/x-queue/2026-11-30.json')+sorted(glob.glob('/root/.hermes/profiles/raziel-news/x-queue/2026-12-0*.json')):
    d=json.load(open(f))
    for dr in d.get('drafts',[]):
        print(f.split('/')[-1], dr.get('slot'), dr.get('scheduled'), 'len', len(dr.get('text','')), 'th', len(dr.get('thread') or []), 'appr', dr.get('approved'), 'pub', bool(dr.get('published_tweet_id')), 'guard', dr.get('guard'), '|', (dr.get('text') or '')[:40].replace('\n',' '))
