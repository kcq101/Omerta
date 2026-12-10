import sys, json, re, unicodedata
sys.path.insert(0,'/home/user/omerta/scripts/cards')
from lib import *
ds=DS()
todo={p['slug']:p for p in json.load(open('/tmp/hs/todo.json'))}
OVR=json.load(open(__import__('os').path.dirname(__file__)+'/overrides-south.json'))
norm=lambda s: unicodedata.normalize('NFKD',s or '').encode('ascii','ignore').decode().lower()
def slug(s): return re.sub(r'[^a-z0-9]+','-',norm(s)).strip('-')
locs={l['id']:l for l in ds.d['locations']}
byname={norm(l['name']):l['id'] for l in ds.d['locations']}
ORGS={o['id'] for o in ds.d['organizations']}
def pdate(t,prec):
    if not t: return None
    y,m,d=t[1:5],t[6:8],t[9:11]
    if prec is None: prec=11
    if prec>=11 and d!='00': return f'{y}-{m}-{d}'
    if prec>=10 and m!='00': return f'{y}-{m}'
    return y
def place(pl):
    if not pl: return None, None
    name=pl.get('it') or pl.get('en'); c=pl.get('coords')
    if not name: return None, None
    if norm(name) in byname: return byname[norm(name)], name
    reg=None
    if c and 13.7<=c[0]<=15.85 and 39.98<=c[1]<=41.5: reg='campania'
    if c and 15.55<=c[0]<=17.25 and 37.9<=c[1]<=40.1: reg='calabria'
    if reg:
        lid=slug(name)
        if lid not in locs:
            o={'id':lid,'name':name,'coords':[round(c[0],4),round(c[1],4)],'region':reg,'kind':'town','coordsNote':'Coordinates from Wikidata; centre point for display only.'}
            ds.d['locations'].append(o); locs[lid]=o; byname[norm(name)]=lid
        return lid, name
    return None, name
n=0; skipped=[]
for f in sys.argv[1:]:
    for line in open(f):
        line=line.rstrip('\n')
        if not line.strip(): continue
        parts=line.split('|')
        sl=parts[0]
        if parts[1]=='X': skipped.append(sl); continue
        cat,orgs,role,summary=parts[1],parts[2],parts[3],parts[4]
        o=OVR.get(sl,{}); p=todo[o.get('src',sl)]
        ex=[q for q in ds.d['people'] if q['id']==o.get('id',sl)]
        if ex and ex[0].get('research',{}).get('status')!='index-card': continue
        src=f"wp{p['introLang']}-{sl}"
        title=(p.get('itwiki') if p['introLang']=='it' else p.get('enwiki')) or p['name']
        ds.upsert('sources',{'id':src,'title':f"{title} — Wikipedia ({'Italian' if p['introLang']=='it' else 'English'})",'kind':'reference','tier':'tertiary','publisher':'Wikipedia','url':p['introUrl'],'language':p['introLang'],'access':'accessed','retrieved':'2026-12-10',
            'notes':'Encyclopedia article used as a research index for an index card. Dates and places are cross-checked against Wikidata '+p['qid']+'. The references the article cites have not yet been consulted directly.'})
        E=[ev(src),ev('wikidata',locator=p['qid'])]
        bl,bn=place(p.get('birthPlace')); dl,dn=place(p.get('deathPlace'))
        born=None; bd=o.get('born',pdate(p.get('birth'),p.get('birthPrec')))
        if bd or bl: born=life(bd,bl,E, None if bl or not bn else f'Born in {bn}.')
        died=None; dd=o.get('died',pdate(p.get('death'),p.get('deathPrec')))
        if dd or dl: died=life(dd,dl,E, None if dl or not dn else f'Died in {dn}.')
        orgl=[x for x in orgs.split(',') if x]
        for x in orgl: assert x in ORGS, (sl,x)
        
        if 'bornPlace' in o: born['place']=o['bornPlace']; born.pop('circumstances',None)
        if o.get('bornText') and born: born['place']=None; born['circumstances']=o['bornText']
        if o.get('noDied'): died=None
        if 'diedPlace' in o and died:
            died['place']=o['diedPlace'] or None
            if o['diedPlace']: died.pop('circumstances',None)
        if o.get('diedNote') and died: died['circumstances']=o['diedNote']
        pid=o.get('id',sl)
        obj={'id':pid,'name':o.get('name',p['name']),'category':cat,'role':role,'orgs':orgl,'summary':summary,'born':born,'died':died,'aliases':[],'facts':[],'image':None,
             'research':{'status':'index-card','gaps':['Index card: only the essentials are recorded so far']},'wikidata':p['qid']}
        if o.get('conflicts'): obj['conflicts']=o['conflicts']
        ds.upsert('people',obj); n+=1
if not any(s['id']=='wikidata' for s in ds.d['sources']):
    ds.d['sources'].append({'id':'wikidata','title':'Wikidata','kind':'database','tier':'tertiary','publisher':'Wikimedia Foundation','url':'https://www.wikidata.org/','language':'mul','access':'accessed','retrieved':'2026-12-10','notes':'Structured data used to cross-check dates and places on index cards. The locator gives the item id.'})
ds.save(); print('cards',n,'skipped',len(skipped))
