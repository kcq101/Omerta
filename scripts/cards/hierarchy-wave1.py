import sys,json; sys.path.insert(0,'/home/user/omerta/scripts/cards')
from lib import *
ds=DS()
H,S='hierarchy','succession'
NF='No footnote in the article.'
C=lambda s: [ev(f'wpit-{s}')] if any(x['id']==f'wpit-{s}' for x in ds.d['sources']) else [ev(f'wpen-{s}')]
wp(ds,'wp-sicilian-mafia','Sicilian Mafia','https://en.wikipedia.org/wiki/Sicilian_Mafia','en')
# new family/mandamento orgs
loc(ds,'noce','Noce',13.3405,38.1235,'district','palermo')
loc(ds,'resuttana','Resuttana',13.3370,38.1560,'district','palermo')
org(ds,'noce-family','Noce family','Famiglia della Noce','noce','Family of the Noce district of Palermo. Its heads included Calcedonio Di Pisa, a member of the first Commission, Salvatore Scaglione, who disappeared in 1982, and Raffaele Ganci, who killed Scaglione and took over the mandamento for the Corleonesi.',C('calcedonio-di-pisa')+[ev('wp-raffaele-ganci')])
org(ds,'resuttana-family','Resuttana family','Famiglia di Resuttana','resuttana','Family of the Resuttana district of Palermo, led by Antonino Matranga and then, from 1971, by Francesco Madonia, who joined the Commission in 1978 and backed the Corleonesi.',[ev('wp-francesco-madonia')]+C('antonino-matranga'))
org(ds,'altofonte-family','Altofonte family','Famiglia di Altofonte','altofonte','Family of Altofonte, near Palermo. Francesco Di Carlo became its head in the mid-1970s; Gioacchino La Barbera was its regent from 1986.',[ev('wp-di-carlo'),ev('wp-gioacchino-la-barbera')])
P={p['id']:p for p in ds.d['people']}
def addorg(pid,o):
    if o not in P[pid]['orgs']: P[pid]['orgs'].append(o)
def hr(typ,pid,o,cls,evs,start=None,end=None,role=None,rank=None,notes=None,sa=False,ea=False):
    rel(ds,H,typ,pid,o,cls,evs,start,end,role=role,notes=notes,sa=sa,ea=ea)
    r=[x for x in ds.d['relationships'] if x['id']==f'{typ}--{pid}--{o}'][0]
    if rank: r['rank']=rank
    if o!='commission' and o!='cosa-nostra': addorg(pid,o)
# Commission seats
hr('member','calcedonio-di-pisa','commission','corroborated',C('calcedonio-di-pisa'),'1958','1962-12-26',role='Member of the first Commission',rank='capomandamento',sa=True)
hr('member','francesco-madonia','commission','corroborated',[ev('wp-francesco-madonia',note=NF)],'1978','1987',role='Capomandamento, Resuttana',rank='capomandamento')
hr('member','raffaele-ganci','commission','corroborated',[ev('wp-raffaele-ganci',note='Cites Paoli (2003), p. 54.')],'1983','1993-06-10',role='Capomandamento, Noce',rank='capomandamento')
hr('member','salvatore-cancemi','commission','corroborated',[ev('wp-cancemi',note=NF)],'1985','1993-07-22',role='Capomandamento, Porta Nuova (replacing Calò)',rank='capomandamento')
hr('member','michelangelo-la-barbera','commission','corroborated',C('michelangelo-la-barbera'),role='Member of the provincial Commission',rank='capomandamento')
# Family heads
hr('boss','calcedonio-di-pisa','noce-family','corroborated',C('calcedonio-di-pisa'),end='1962-12-26',role='Head',rank='boss')
hr('boss','salvatore-scaglione','noce-family','corroborated',C('salvatore-scaglione'),end='1982-11-30',role='Boss',rank='boss')
hr('boss','raffaele-ganci','noce-family','corroborated',[ev('wp-raffaele-ganci',note='Cites Paoli (2003), p. 54.')],'1983','1993-06-10',role='Capomandamento',rank='capomandamento')
hr('boss','antonino-matranga','resuttana-family','corroborated',C('antonino-matranga')+[ev('wp-francesco-madonia',note=NF)],end='1971',role='Head',rank='boss')
hr('boss','francesco-madonia','resuttana-family','corroborated',[ev('wp-francesco-madonia',note=NF)],'1971','2007-03-13',role='Patriarch; capomandamento from 1978',rank='capomandamento')
hr('boss','francesco-di-carlo','altofonte-family','corroborated',[ev('wp-di-carlo',note=NF)],'1975','1982',role='Capofamiglia',rank='boss',sa=True)
hr('boss','gioacchino-la-barbera','altofonte-family','corroborated',[ev('wp-gioacchino-la-barbera',note=NF)],'1986','1993-03-23',role='Regent after Bernardo Brusca\'s arrest',rank='regent')
hr('member','gioacchino-la-barbera','altofonte-family','testimony',[ev('wp-gioacchino-la-barbera',note=NF)],'1981','1986',role='Initiated 1981',rank='member')
hr('member','francesco-di-carlo','altofonte-family','official',[ev('wp-di-carlo',note='Cites the Dell\'Utri ruling of 11 December 2004.')],'1966','1975',role='Initiated 1966',rank='member')
hr('boss','giuseppe-calderone','catania-family','corroborated',C('giuseppe-calderone'),'1960','1978-09-13',role='Head',rank='boss',sa=True)
hr('deputy','francesco-ferrera','catania-family','corroborated',C('francesco-ferrera'),role='Considered number two to Santapaola',rank='underboss')
hr('member','aldo-ercolano','catania-family','corroborated',C('aldo-ercolano'),role='Santapaola\'s nephew and right-hand man',rank='member')
hr('member','eugenio-galea','catania-family','corroborated',C('eugenio-galea'),role='One of Santapaola\'s most trusted lieutenants',rank='member')
hr('boss','sebastiano-cannizzaro','catania-family','corroborated',C('sebastiano-cannizzaro'),'1995','1996',role='Led the family in the mid-1990s',rank='regent',sa=True,ea=True)
hr('boss','vincenzo-santapaola','catania-family','corroborated',C('vincenzo-santapaola'),end='2026-05-21',role='Considered by the authorities the official head',rank='boss')
for pid,role in [('vincenzo-aiello','Trusted confidant of Santapaola'),('umberto-di-fazio','High-ranking member'),('santo-la-causa','High-ranking member until 2009'),('francesco-mangion','High-ranking member'),('giuseppe-mangion','Senior member'),('maurizio-zuccaro','Member'),('roberto-vacante','Financial strategist'),('santo-mazzei','Member; attempted to overthrow Santapaola'),('giuseppe-pulvirenti','Member'),('francesco-ferrera','Leading member')]:
    if pid=='francesco-ferrera': continue
    hr('member',pid,'catania-family','corroborated',C(pid),role=role,rank='member')
hr('boss','calogero-lo-bue','corleone-family','corroborated',C('calogero-lo-bue'),'1930','1945',role='Head',rank='boss')
hr('boss','rosario-lo-bue','corleone-family','corroborated',C('rosario-lo-bue'),end='2015',role='Considered head of the Corleonesi clan',rank='boss')
hr('boss','procopio-di-maggio','cinisi','corroborated',C('procopio-di-maggio'),'1981',role='Capomandamento after Badalamenti\'s expulsion',rank='capomandamento')
hr('boss','gregorio-agrigento','san-giuseppe-jato','corroborated',C('gregorio-agrigento'),role='Boss of the San Giuseppe Jato group',rank='boss')
hr('boss','giuseppe-lucchese','brancaccio-family','corroborated',[ev('wp-filippo-graviano',note=NF)],end='1990',role='Boss until his arrest',rank='capomandamento')
hr('boss','gaspare-spatuzza','brancaccio-family','alleged',[ev('wp-spatuzza',note=NF)],'1994','1997-07',role='"Apparently" regent after the Graviano arrests',rank='regent')
hr('member','francesco-giuliano','brancaccio-family','corroborated',C('francesco-giuliano'),role='Member of the group of killers',rank='soldier')
hr('member','giuseppe-guttadauro','brancaccio-family','corroborated',C('giuseppe-guttadauro'),role='Member of the Roccella family, Brancaccio mandamento',rank='member')
hr('member','francesco-paolo-bontate','santa-maria-di-gesu','corroborated',C('francesco-paolo-bontate'),end='1974-02-25',role='Leading figure',rank='member')
hr('member','salvatore-adelfio','santa-maria-di-gesu','corroborated',C('salvatore-adelfio'),role='Man of honour, Villagrazia-Santa Maria di Gesù',rank='soldier')
hr('member','salvatore-biondo','san-lorenzo-family','corroborated',C('salvatore-biondo'),role='Member',rank='member')
hr('member','gaspare-pulizzi','san-lorenzo-family','corroborated',C('gaspare-pulizzi'),role='One of Lo Piccolo\'s right-hand men',rank='member')
hr('member','gerlando-alberti','porta-nuova','corroborated',[ev('wp-alberti',note=NF)],role='Member under Calò',rank='member')
# ranks on existing rels
RK={'secretary':'secretary','leadership-body':'triumvir','head':'head','deputy':'underboss','founder':'founder'}
for r in ds.d['relationships']:
    if r['category']!='hierarchy' or 'rank' in r: continue
    role=(r.get('role') or '').lower(); t=r['type']
    if r['to']=='antimafia-pool': continue
    if t in RK: r['rank']=RK[t]
    elif t=='boss':
        r['rank']='regent' if 'regent' in role else 'capomandamento' if 'mandamento' in role else 'boss'
    elif t=='member':
        r['rank']='capomandamento' if r['to']=='commission' else 'soldier' if 'soldier' in role else 'member'
# Graviano: co-regents
for r in ds.d['relationships']:
    if r['id'] in ('boss--giuseppe-graviano--brancaccio-family','boss--filippo-graviano--brancaccio-family'): r['rank']='regent'
ds.save(); print('ok')
