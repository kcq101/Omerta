# Adds birth/death from the Italian Wikipedia leads (cross-checked with Wikidata) to the southern dossiers written from clan articles.
import sys,json; sys.path.insert(0,'/home/user/omerta/scripts/cards')
from lib import *
ds=DS(); P={p['id']:p for p in ds.d['people']}
T={p['slug']:p for p in json.load(open('/tmp/hs/todo.json'))}
locs={l['id'] for l in ds.d['locations']}
def L(id,name,lon,lat,reg):
    if id not in locs: ds.d['locations'].append({'id':id,'name':name,'coords':[lon,lat],'region':reg,'kind':'town','coordsNote':'Approximate centre point for display; not a historical boundary.'}); locs.add(id)
L('san-cipriano-d-aversa',"San Cipriano d'Aversa",14.1325,41.0103,'campania'); L('saviano','Saviano',14.5108,40.9100,'campania'); L('san-giuseppe-vesuviano','San Giuseppe Vesuviano',14.5050,40.8358,'campania')
# pid: (todo slug, born, born place id or None, born place text, died, died place id, died place text, conflict)
M={
 'raffaele-cutolo':('raffaele-cutolo','1941-11-04','ottaviano',None,'2021-02-17',None,'Parma','Wikidata gives 20 December 1941 as date of birth; the English and Italian articles give 4 November 1941.'),
 'rosetta-cutolo':('rosetta-cutolo','1937-01-01','ottaviano',None,'2023-10-14','ottaviano',None,None),
 'vincenzo-casillo':('vincenzo-casillo','1942-07-08','san-giuseppe-vesuviano',None,'1983-01-29','rome',None,None),
 'pasquale-barra':('pasquale-barra','1942-01-18','ottaviano',None,'2015-02-27',None,'Ferrara',None),
 'carmine-alfieri':('carmine-alfieri','1943-02-18','saviano',None,None,None,None,None),
 'antonio-bardellino':('antonio-bardellino','1945-05-04','san-cipriano-d-aversa',None,'1988-05-26',None,'Armação dos Búzios, Brazil',None),
 'mario-iovine':('mario-iovine','1938-03-15','san-cipriano-d-aversa',None,'1991-03-06',None,'Cascais, Portugal','Wikidata gives 15 March 1953 as date of birth; the Italian article gives 15 March 1938. The article\'s date is used.'),
 'francesco-schiavone':('francesco-schiavone','1954-03-03','casal-di-principe',None,None,None,None,'Wikidata gives 6 January 1953 as date of birth; the Italian article gives 3 March 1954. The article\'s date is used.'),
 'francesco-bidognetti':('francesco-bidognetti','1951-01-29','casal-di-principe',None,None,None,None,'Wikidata gives 21 January 1951 as date of birth; the Italian article gives 29 January 1951. The article\'s date is used.'),
 'antonio-iovine':('antonio-iovine','1964-09-20','san-cipriano-d-aversa',None,None,None,None,None),
 'michele-zagaria':('michele-zagaria','1958-05-21','san-cipriano-d-aversa',None,None,None,None,None),
 'gennaro-licciardi':('gennaro-licciardi','1956-11-30','naples',None,'1994-08-03',None,'Voghera',None),
 'maria-licciardi':('maria-licciardi','1951-03-24','naples',None,None,None,None,None),
 'edoardo-contini':('edoardo-contini','1955-07-06','naples',None,None,None,None,None),
 'francesco-mallardo':('francesco-mallardo','1951-04-01','giugliano',None,'2025-05-29',None,'Parma',None),
 'paolo-di-lauro':('paolo-di-lauro','1953-08-26','naples',None,None,None,None,'Wikidata gives 23 August 1953 as date of birth; the Italian article gives 26 August 1953. The article\'s date is used.'),
 'cosimo-di-lauro':('cosimo-di-lauro','1973-12-08','naples',None,'2022-06-13','milan',None,None),
 'marco-di-lauro':('marco-di-lauro','1980-06-16','naples',None,None,None,None,None),
 'paolo-de-stefano':('paolo-de-stefano','1943-01-24','reggio-calabria',None,'1985-10-13','reggio-calabria',None,None),
 'giorgio-de-stefano-1977':('giorgio-de-stefano','1941-07-15','reggio-calabria',None,'1977-11-07',None,'Santo Stefano in Aspromonte','Wikidata conflates him with his cousin Giorgio De Stefano (born 27 November 1948); the Italian article gives 15 July 1941.'),
 'domenico-tripodo':('domenico-tripodo','1923-01-01','reggio-calabria',None,'1976-08-26','naples',None,None),
 'girolamo-piromalli':('girolamo-piromalli','1918-10-07','gioia-tauro',None,'1979-02-11','gioia-tauro',None,None),
 'giuseppe-piromalli-1921':('giuseppe-piromalli','1921-03-01','gioia-tauro',None,'2005-02-19','gioia-tauro',None,None),
 'antonio-pelle':('antonio-pelle','1932-03-01','san-luca',None,'2009-11-04','locri',None,None),
 'giovanni-strangio':('giovanni-strangio','1979-01-03','siderno',None,None,None,None,None),
}
for pid,(sl,b,bp,bt,d,dp,dt,conf) in M.items():
    t=T[sl]; sid=f"wpit-{sl}" if sl==pid else f"wpit-{pid}"
    ds.upsert('sources',{'id':sid,'title':f"{t.get('itwiki') or t['name']} — Wikipedia (Italian)",'kind':'reference','tier':'tertiary','publisher':'Wikipedia','url':t['introUrl'],'language':'it','access':'accessed','retrieved':'2026-12-10',
      'notes':'Lead section used for dates and places of birth and death, cross-checked against Wikidata '+t['qid']+'. The references the article cites have not yet been consulted directly.'})
    E=[ev(sid),ev('wikidata',locator=t['qid'])]
    p=P[pid]; p['wikidata']=t['qid']
    p['born']=life(b,bp,E,None if bp else (f'Born in {bt}.' if bt else None))
    if d: p['died']=life(d,dp,E if not p.get('died') else E+[x for x in p['died']['evidence'] if x['source'] not in (sid,'wikidata')],None if dp else (f'Died in {dt}.' if dt else None))
    if conf: p['conflicts']=list(dict.fromkeys((p.get('conflicts') or [])+[conf]))
    p['research']['gaps']=[g for g in p['research'].get('gaps',[]) if 'Birth date' not in g and 'Dates of birth' not in g and 'Dates not given' not in g]
ds.save(); print('merged',len(M))
