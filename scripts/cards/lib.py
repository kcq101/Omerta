import json
D='/home/user/omerta/public/data/'
def load(n): return json.load(open(D+n+'.json'))
def save(n,v): json.dump(v,open(D+n+'.json','w'),ensure_ascii=False,indent=1)
class DS:
    def __init__(s):
        s.d={n:load(n) for n in ['sources','people','organizations','locations','events','relationships']}
    def upsert(s,n,obj):
        L=s.d[n]; ids=[x['id'] for x in L]
        if obj['id'] in ids: L[ids.index(obj['id'])]=obj
        else: L.append(obj)
    def save(s):
        for n,v in s.d.items(): save(n,v)
def ev(src,note=None,locator=None,quote=None):
    e={'source':src}
    if note: e['note']=note
    if locator: e['locator']=locator
    if quote: e['quote']=quote
    return e
def wp(ds,sid,title,url,lang='en',retrieved_note=''):
    ds.upsert('sources',{'id':sid,'title':f"{title} — Wikipedia ({'English' if lang=='en' else 'Italian'})",'kind':'reference','tier':'tertiary','publisher':'Wikipedia','url':url,'language':lang,'access':'accessed','retrieved':'2026-12-10',
      'notes':'Encyclopedia article used as a research index. Facts taken from it are attributed to the references it cites; those underlying references have not yet been consulted directly.'+retrieved_note})
def life(date,place,evs,circ=None):
    o={'date':date,'place':place,'evidence':evs}
    if circ: o['circumstances']=circ
    return o
def fact(date,text,cls,evs,finding=None,approx=False,event=None):
    o={'date':date,'text':text,'classification':cls,'evidence':evs}
    if finding: o['finding']=finding
    if approx: o['approx']=True
    if event: o['event']=event
    return o
def person(ds,id,name,category,role,orgs,summary,born,died,aliases,facts,gaps,fullName=None,conflicts=None):
    o={'id':id,'name':name,'category':category,'role':role,'orgs':orgs,'summary':summary,'born':born,'died':died,'aliases':aliases,'facts':facts,'image':None,'research':{'status':'tertiary-index','gaps':gaps}}
    if fullName: o['fullName']=fullName
    if conflicts: o['conflicts']=conflicts
    ds.upsert('people',o)
def rel(ds,cat,typ,a,b,cls,evs,start=None,end=None,role=None,notes=None,dispute=None,finding=None,sa=False,ea=False):
    o={'id':f'{typ}--{a}--{b}','category':cat,'type':typ,'from':a,'to':b,'classification':cls,'evidence':evs,
       'start':{'date':start,'approx':sa} if start else None,'end':{'date':end,'approx':ea} if end else None}
    for k,v in [('role',role),('notes',notes),('dispute',dispute),('finding',finding)]:
        if v: o[k]=v
    ds.upsert('relationships',o)
def loc(ds,id,name,lon,lat,kind='town',within=None,note=None):
    o={'id':id,'name':name,'coords':[lon,lat],'region':'sicily','kind':kind,'coordsNote':'Approximate centre point for display; not a historical boundary.'}
    if within: o['within']=within
    if note: o['note']=note
    ds.upsert('locations',o)
def org(ds,id,name,native,seat,summary,evs,kind='family'):
    ds.upsert('organizations',{'id':id,'name':name,'nativeName':native,'kind':kind,'parent':'cosa-nostra','region':'sicily','seat':seat,'summary':summary,'evidence':evs,'research':'in-progress'})
def event(ds,id,title,date,location,typ,summary,cls,evs,participants,orgs,finding=None,notes=None,approx=False,endDate=None):
    o={'id':id,'title':title,'date':date,'location':location,'type':typ,'summary':summary,'classification':cls,'evidence':evs,'participants':participants,'orgs':orgs}
    if finding: o['finding']=finding
    if notes: o['notes']=notes
    if approx: o['approx']=True
    if endDate: o['endDate']=endDate
    ds.upsert('events',o)
def part(p,role,cls,note=None):
    o={'person':p,'role':role,'classification':cls}
    if note: o['note']=note
    return o
