# Add reviewed news lead photos (fair use). Usage: python3 scripts/addimg-og.py <candidates-og dir> <adds.json>
import json, sys
from PIL import Image
base, adds = sys.argv[1], json.load(open(sys.argv[2]))
cand = {c['localThumb']: c for p in json.load(open(f'{base}/candidates.json')) for c in p['candidates']}
M = json.load(open('public/data/media.json')); S = json.load(open('public/data/sources.json')); P = json.load(open('public/data/people.json'))
for a in adds:
    c = cand[a['file']]; pid = a['person']; site = c['via'].replace('news article: ', '')
    im = Image.open(f"{base}/{a['file']}").convert('L')
    if a.get('crop'): im = im.crop(tuple(a['crop']))
    im.thumbnail((320, 400)); im.save(f'public/media/{pid}.jpg', quality=85)
    sid = f'photo-{pid}'
    S = [x for x in S if x['id'] != sid] + [{'id': sid, 'title': c['description'].replace('&#x27;', "'")[:200], 'kind': 'image', 'tier': 'secondary', 'author': site,
        'url': c['page'], 'publisher': site, 'language': a.get('lang', 'it'), 'access': 'accessed', 'retrieved': '2026-12-10',
        'notes': f"Lead image (og:image) of a news article about this person, used as a small low-resolution fair-use copy. Image URL: {c['file']}. {a.get('note', '')} The identification rests on the article's subject; not independently verified."}]
    M = [x for x in M if x['person'] != pid] + [{'id': f'img-{pid}', 'person': pid, 'url': f'media/{pid}.jpg', 'source': sid, 'license': 'Fair use (low-resolution, for identification)',
        'licenseUrl': None, 'credit': site, 'caption': a['caption'], 'commonsPage': c['page'], 'focus': a.get('focus', '50% 30%'), 'rights': 'fair-use'}]
    for p in P:
        if p['id'] == pid: p['image'] = f'img-{pid}'
for f, d in (('media', M), ('sources', S), ('people', P)): json.dump(d, open(f'public/data/{f}.json', 'w'), ensure_ascii=False, indent=1)
print('added', len(adds))
