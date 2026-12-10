# Shared helpers for dossier waves (exec'd after `from lib import *`).
ds=DS()
P={p['id']:p for p in ds.d['people']}
H,A,F,S='hierarchy','association','family','succession'
NF='No footnote in the article.'
def src(sid,t,pg,lg='en'): wp(ds,sid,t,f'https://{lg}.wikipedia.org/wiki/{pg}',lg)
def promote(pid,role,orgs,summary,facts,gaps,conflicts=None,aliases=None):
    p=P[pid]; p.update(role=role,orgs=orgs,summary=summary,facts=facts,research={'status':'tertiary-index','gaps':gaps})
    if aliases is not None: p['aliases']=aliases
    if conflicts is not None: p['conflicts']=conflicts
def addpart(eid,pid,role,cls,note=None):
    e=[x for x in ds.d['events'] if x['id']==eid][0]
    e['participants']=[x for x in e['participants'] if x['person']!=pid]+[part(pid,role,cls,note)]
def hr(typ,pid,o,cls,evs,start=None,end=None,role=None,rank=None,notes=None,sa=False,ea=False):
    rel(ds,H,typ,pid,o,cls,evs,start,end,role=role,notes=notes,sa=sa,ea=ea)
    r=[x for x in ds.d['relationships'] if x['id']==f'{typ}--{pid}--{o}'][0]
    if rank: r['rank']=rank
    if o not in ('commission','cosa-nostra') and o not in P[pid]['orgs']: P[pid]['orgs'].append(o)
