# Shared helpers for long-form organization profiles (public/data/profiles.json).
import sys, json
sys.path.insert(0, '/home/user/omerta/scripts/cards')
from lib import *
ds = DS()
def src(sid, t, pg, lg='en'): wp(ds, sid, t, f'https://{lg}.wikipedia.org/wiki/{pg}', lg)
def P(text, *evs, c='corroborated', note=None):
    o = {'text': text, 'evidence': list(evs), 'classification': c}
    if note: o['note'] = note
    return o
def S(id, heading, *paras): return {'id': id, 'heading': heading, 'paragraphs': list(paras)}
def save_profile(org, dek, sections, updated='2026-12-10'):
    ds.save()
    path = '/home/user/omerta/public/data/profiles.json'
    try: L = json.load(open(path))
    except Exception: L = []
    L = [x for x in L if x.get('org') != org] + [{'org': org, 'dek': dek, 'updated': updated, 'sections': sections}]
    json.dump(L, open(path, 'w'), ensure_ascii=False, indent=1)
    w = sum(len(p['text'].split()) for s in sections for p in s['paragraphs'])
    print(org, 'profile:', len(sections), 'sections,', w, 'words')

def save_bio(person, dek, sections, updated='2026-12-10'):
    """Life story for a person page; same shape as an org profile, keyed by person."""
    ds.save()
    path = '/home/user/omerta/public/data/profiles.json'
    try: L = json.load(open(path))
    except Exception: L = []
    L = [x for x in L if x.get('person') != person] + [{'person': person, 'dek': dek, 'updated': updated, 'sections': sections}]
    json.dump(L, open(path, 'w'), ensure_ascii=False, indent=1)
    w = sum(len(p['text'].split()) for s in sections for p in s['paragraphs'])
    print(person, 'life story:', len(sections), 'sections,', w, 'words')

def save_story(event, dek, sections, updated='2026-12-10'):
    """Full narrative account for an event page; same shape as a profile, keyed by event."""
    ds.save()
    path = '/home/user/omerta/public/data/profiles.json'
    L = json.load(open(path))
    L = [x for x in L if x.get('event') != event] + [{'event': event, 'dek': dek, 'updated': updated, 'sections': sections}]
    json.dump(L, open(path, 'w'), ensure_ascii=False, indent=1)
    w = sum(len(p['text'].split()) for s in sections for p in s['paragraphs'])
    print(event, 'account:', len(sections), 'sections,', w, 'words')
