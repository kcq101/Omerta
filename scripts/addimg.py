import json, shutil, sys
from PIL import Image
cand = json.load(open(sys.argv[1]))
adds = json.load(open(sys.argv[2]))  # list of {person, file, rights, caption, credit, focus, note}
base = sys.argv[3]
M = json.load(open('public/data/media.json')); S = json.load(open('public/data/sources.json')); P = json.load(open('public/data/people.json'))
byfile = {(p['person'], c['file']): c for p in cand for c in p['candidates']}
for a in adds:
    c = byfile[(a['person'], a['file'])]; pid = a['person']
    im = Image.open(f"{base}/{c['localThumb']}").convert('L')
    if a.get('crop'): im = im.crop(tuple(a['crop']))
    if a['rights'] == 'fair-use': im.thumbnail((320, 400))
    im.save(f'public/media/{pid}.jpg', quality=85)
    sid = f'photo-{pid}'
    lic = {'pd-italy': 'Public domain in Italy (simple photograph, art. 92 L. 633/1941)', 'fair-use': 'Fair use (low-resolution, for identification)', 'free': c['license']}[a['rights']]
    S = [x for x in S if x['id'] != sid] + [{ 'id': sid, 'title': f"{c['file']} — {'Italian' if 'it.wikipedia' in c['page'] else 'English' if 'en.wikipedia' in c['page'] else 'Wikimedia'} {'Wikipedia' if 'wikipedia' in c['page'] else 'Commons'}",
      'kind': 'image', 'tier': 'secondary', 'author': c['artist'] or 'Unknown author', 'url': c['page'], 'publisher': 'Wikipedia' if 'wikipedia' in c['page'] else 'Wikimedia Commons',
      'language': 'it' if 'it.wikipedia' in c['page'] else 'en', 'access': 'accessed', 'retrieved': '2026-12-10',
      'notes': f"Status recorded on the file page: {c['usageTerms'] or c['license']}. Description: \"{c['description'][:200]}\". Credit on file page: {c['credit'][:200] or 'none'}. {a.get('note','')} The identification of the sitter rests on the file page and its use on the person's Wikipedia article, not on an independent archival check." }]
    M = [x for x in M if x['person'] != pid] + [{ 'id': f'img-{pid}', 'person': pid, 'url': f'media/{pid}.jpg', 'source': sid, 'license': lic, 'licenseUrl': None,
      'credit': a.get('credit') or c['artist'] or 'Unknown photographer', 'caption': a['caption'], 'commonsPage': c['page'], 'focus': a.get('focus', '50% 30%'), 'rights': a['rights'] }]
    for p in P:
        if p['id'] == pid: p['image'] = f'img-{pid}'
json.dump(M, open('public/data/media.json', 'w'), ensure_ascii=False, indent=1)
json.dump(S, open('public/data/sources.json', 'w'), ensure_ascii=False, indent=1)
json.dump(P, open('public/data/people.json', 'w'), ensure_ascii=False, indent=1)
print('added', len(adds))
