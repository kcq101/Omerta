# San Luca feud 'ndrine (Nirta-Strangio, Pelle-Vottari), Nuvoletta and Mazzarella clans.
import sys,json; sys.path.insert(0,'/home/user/omerta/scripts/cards')
from lib import *
exec(open('/home/user/omerta/scripts/cards/_common.py').read())
def L(id,name,lon,lat,region,within=None):
    if not any(x['id']==id for x in ds.d['locations']):
        o={'id':id,'name':name,'coords':[lon,lat],'region':region,'kind':'district' if within else 'town','coordsNote':'Approximate centre point for display; not a historical boundary.'}
        if within: o['within']=within
        ds.d['locations'].append(o)
def O(id,name,native,kind,parent,region,seat,summary,evs):
    ds.upsert('organizations',{'id':id,'name':name,'nativeName':native,'kind':kind,'parent':parent,'region':region,'seat':seat,'summary':summary,'evidence':evs,'research':'in-progress'})
def person(id,name,role,orgs,summary,facts,born=None,died=None,gaps=None,category='mafia',aliases=None):
    if id not in P:
        p={'id':id,'name':name,'category':category,'image':None,'born':born,'died':died,'aliases':aliases or [],'facts':[]}; ds.d['people'].append(p); P[id]=p
    p=P[id]; p.update(name=name,role=role,orgs=orgs,summary=summary,facts=facts,research={'status':'tertiary-index','gaps':(gaps or [])+([] if p.get('born') else ['Birth date and place not yet taken from a source'])})
    if aliases: p['aliases']=aliases
def addorg(pid,o):
    if o not in P[pid]['orgs']: P[pid]['orgs'].append(o)
for sid,t,pg in [('wp-san-luca-feud','San Luca feud','San_Luca_feud'),('wp-nuvoletta','Nuvoletta clan','Nuvoletta_clan'),('wp-mazzarella','Mazzarella clan','Mazzarella_clan')]: src(sid,t,pg,'en')
L('san-giovanni-a-teduccio','San Giovanni a Teduccio',14.3070,40.8370,'campania','naples')

# ---------- San Luca feud
s='wp-san-luca-feud'
O('nirta-strangio-ndrina',"Nirta-Strangio 'ndrina","'Ndrina Nirta-Strangio",'family','ndrangheta','calabria','san-luca',
 'Alliance of Nirta and Strangio families of San Luca, one side of the San Luca feud that began at the 1991 carnival. After Pelle-Vottari gunmen killed Maria Strangio, wife of Giovanni Luca Nirta, on Christmas Day 2006, Nirta-Strangio gunmen carried out the Duisburg massacre of August 2007. Its head Giuseppe Nirta was arrested in May 2008 and his son and successor Paolo in August 2008.',[ev(s,note='Cites BBC News, 16 August 2007; La Repubblica, 29 February 2012; ANSA, 23 May 2008; BBC News, 7 August 2008.')])
O('pelle-vottari-ndrina',"Pelle-Vottari 'ndrina","'Ndrina Pelle-Vottari-Romeo",'family','ndrangheta','calabria','san-luca',
 'Alliance of the Pelle (Vanchelli branch), Vottari and Romeo families of San Luca, the other side of the San Luca feud. Prosecutors said Francesco Vottari ordered, and Francesco Pelle "Ciccio Pakistan" instigated, the Christmas 2006 attack that killed Maria Strangio; six Pelle-Romeo men were killed in reprisal at Duisburg in 2007. The Pelle-Gambazza branch of the capo crimine Antonio Pelle stayed out of the feud.',[ev(s,note='Cites Antimafia Duemila, 3 June 2011; Gazzetta del Sud, 5 November 2009.')])
event(ds,'san-luca-carnival-1991','San Luca carnival killings','1991','san-luca','murder',
 'A fight at the carnival in San Luca left two young men of the Strangio-Nirta dead and began the San Luca feud between the Nirta-Strangio and the Pelle-Vottari. Four people were killed within an hour in May 1993; a peace imposed with the help of the De Stefanos of Reggio Calabria held for some years, and a truce was called in 2000.',
 'corroborated',[ev(s,note='Cites BBC News, 16 August 2007; Corriere della Sera, 3 May 1993; La Repubblica, 19 August 2007.')],[],['nirta-strangio-ndrina','pelle-vottari-ndrina'],approx=True)
event(ds,'murder-maria-strangio','Murder of Maria Strangio','2006-12-25','san-luca','murder',
 'Pelle-Vottari gunmen attacked the house of Giovanni Luca Nirta in San Luca on Christmas Day and killed his wife, Maria Strangio. The feud had resumed in January 2005 with the killing of Salvatore Favasuli and the reprisals that followed, including the shooting that paralysed Francesco Pelle. At trial, prosecutors said the attack was ordered by Francesco Vottari and instigated by Pelle.',
 'corroborated',[ev(s,note='Cites La Repubblica, 29 February 2012; Antimafia Duemila, 3 June 2011.')],
 [part('giovanni-luca-nirta','target; his wife was killed','corroborated'),part('francesco-vottari','ordered the attack, according to prosecutors','alleged'),part('francesco-pelle','instigated the attack, according to prosecutors','alleged')],['nirta-strangio-ndrina','pelle-vottari-ndrina'])
event(ds,'san-luca-feud-verdict','San Luca feud and Duisburg verdict','2011-07-12','locri','verdict',
 'The criminal court of Locri sentenced eight people to life imprisonment for the San Luca feud and the Duisburg massacre: Giovanni Strangio, Giovanni Luca Nirta, Francesco Nirta, Giuseppe Nirta, Francesco Pelle, Sebastiano Romeo, Francesco Vottari and Sebastiano Vottari. Three others received nine to twelve years and three were acquitted.',
 'judicial',[ev(s,note='Cites La Repubblica, 12 July 2011; Associated Press, 12 July 2011; Der Spiegel, 12 July 2011.')],
 [part(x,'sentenced to life imprisonment','judicial') for x in ['giovanni-strangio','giovanni-luca-nirta','francesco-nirta','giuseppe-nirta','francesco-pelle','francesco-vottari']],['nirta-strangio-ndrina','pelle-vottari-ndrina'],
 finding='Eight life sentences, three terms of 9–12 years, three acquittals (Locri, first instance).')
d=[e for e in ds.d['events'] if e['id']=='duisburg-massacre'][0]
if 'nirta-strangio-ndrina' not in d['orgs']: d['orgs']+=['nirta-strangio-ndrina','pelle-vottari-ndrina']
LIFE='Life imprisonment (Locri, first instance, 12 July 2011).'
VER=[ev(s,note='Cites La Repubblica, 12 July 2011; Associated Press, 12 July 2011.')]
P['giovanni-strangio']['facts']=[f for f in P['giovanni-strangio']['facts'] if f.get('event')!='san-luca-feud-verdict']+[fact('2011-07-12','Sentenced to life imprisonment for the Duisburg massacre and the feud.','judicial',VER,finding=LIFE,event='san-luca-feud-verdict')]
hr('member','giovanni-strangio','nirta-strangio-ndrina','corroborated',[ev(s,note='Cites Der Spiegel, 15 and 31 August 2007.')],role='Gunman at Duisburg; cousin of Maria Strangio',rank='member')
for pid,role,f in [('giuseppe-nirta','Head of the clan; arrested 23 May 2008',fact('2008-05-23','Arrested as head of the Strangio-Nirta clan.','corroborated',[ev(s,note='Cites ANSA, 23 May 2008.')])),
                   ('giovanni-luca-nirta','Described as a Strangio-Nirta boss; his wife Maria Strangio was killed in 2006',fact('2007-08','Arrested in the round-up after the Duisburg massacre.','corroborated',[ev(s,note='Cites La Repubblica, 30 August 2007.')])),
                   ('francesco-nirta','Strangio-Nirta member',None)]:
    p=P[pid]; addorg(pid,'nirta-strangio-ndrina')
    keep=[x for x in p['facts'] if x.get('event')!='san-luca-feud-verdict' and not (f and x['date']==f['date'])]
    p['facts']=keep+([f] if f else [])+[fact('2011-07-12','Sentenced to life imprisonment in the San Luca feud and Duisburg trial.','judicial',VER,finding=LIFE,event='san-luca-feud-verdict')]
hr('boss','giuseppe-nirta','nirta-strangio-ndrina','corroborated',[ev(s,note='Cites ANSA, 23 May 2008.')],end='2008-05-23',role='Head of the clan ("Peppe u versu")',rank='boss')
hr('member','giovanni-luca-nirta','nirta-strangio-ndrina','corroborated',[ev(s,note='Cites La Repubblica, 29 February 2012.')],role='Described in the article as a Strangio-Nirta boss',rank='member')
hr('member','francesco-nirta','nirta-strangio-ndrina','corroborated',VER,rank='member')
for pid,role,rank in [('francesco-vottari','Prosecutors said he ordered the Christmas 2006 attack; arrested 12 October 2007','boss'),('francesco-pelle','"Ciccio Pakistan"; paralysed in a 2005–06 attack; prosecutors said he instigated the Christmas 2006 attack','member')]:
    p=P[pid]; addorg(pid,'pelle-vottari-ndrina')
    p['facts']=[x for x in p['facts'] if x.get('event') not in ('san-luca-feud-verdict','murder-maria-strangio')]+[
      fact('2006-12-25',('Ordered' if pid=='francesco-vottari' else 'Instigated')+' the attack that killed Maria Strangio, according to prosecutors at trial.','alleged',[ev(s,note='Cites Antimafia Duemila, 3 June 2011.')],event='murder-maria-strangio'),
      fact('2011-07-12','Sentenced to life imprisonment in the San Luca feud and Duisburg trial.','judicial',VER,finding=LIFE,event='san-luca-feud-verdict')]
    hr('member','francesco-vottari' if pid=='francesco-vottari' else pid,'pelle-vottari-ndrina','corroborated',VER,role=role,rank=rank)
rel(ds,F,'in-law','antonio-pelle','francesco-vottari','corroborated',[ev(s,note='Cites Gazzetta del Sud, 5 November 2009; Gnosis no. 3, 2007.')],notes='Vottari married Antonio Pelle\'s daughter Maria.')
rel(ds,A,'rival','giuseppe-nirta','francesco-vottari','corroborated',[ev(s)],'1991',sa=True,notes='Opposing sides of the San Luca feud.')
rel(ds,A,'rival','giovanni-strangio','francesco-pelle','corroborated',[ev(s)],'2006',notes='Opposing sides of the San Luca feud.')
rel(ds,F,'relative','giovanni-strangio','giovanni-luca-nirta','corroborated',[ev(s,note=NF)],notes='Strangio was a cousin of Nirta\'s murdered wife Maria Strangio.')

# ---------- Nuvoletta clan
s='wp-nuvoletta'
O('nuvoletta-clan','Nuvoletta clan','Clan Nuvoletta','family','camorra','campania','marano-di-napoli',
 'Camorra clan of Marano di Napoli, active from the 1960s to the 2000s, built by the brothers Lorenzo, Ciro and Angelo Nuvoletta from cigarette smuggling into an agricultural, construction and hotel empire with legal assets of about US$280 million around 1990. It was the Camorra family closest to Cosa Nostra: Buscetta said Lorenzo Nuvoletta represented Campania on the Commission. Part of the Nuova Famiglia against Cutolo, it later fought Bardellino. Its cell structure of decine and capodecine kept it largely free of informants. The Polverino clan is seen as its successor in Marano.',
 [ev(s,note='Cites Behan, The Camorra (1996), pp. 76–77, 90; Behan, See Naples and Die (2002), pp. 111, 129.')])
person('ciro-nuvoletta','Ciro Nuvoletta','Nuvoletta clan; killed by Bardellino\'s men in 1984',['camorra','nuvoletta-clan'],
 'Brother of Lorenzo and Angelo Nuvoletta, described as the most violent of the three. He was killed on 10 June 1984 when a commando led by Antonio Bardellino attacked the Nuvoletta stronghold at Poggio Vallesana in Marano.',
 [fact('1984-06-10','Killed in an attack led by Antonio Bardellino on the Nuvoletta stronghold at Poggio Vallesana.','corroborated',[ev(s,note='Cites De Stefano, I boss della camorra (2011).')],event='murder-ciro-nuvoletta')],
 died={'date':'1984-06-10','place':'marano-di-napoli','evidence':[ev(s)]})
event(ds,'murder-ciro-nuvoletta','Attack on Poggio Vallesana','1984-06-10','marano-di-napoli','murder',
 'A commando led by Antonio Bardellino attacked the Nuvoletta stronghold at Poggio Vallesana in Marano and killed Ciro Nuvoletta, splitting the Nuova Famiglia. On 26 August 1984 gunmen killed eight people linked to Valentino Gionta, a Nuvoletta ally, in Torre Annunziata.',
 'corroborated',[ev(s,note='Cites De Stefano, I boss della camorra (2011).')],
 [part('ciro-nuvoletta','killed','corroborated'),part('antonio-bardellino','led the attack','corroborated')],['nuvoletta-clan','casalesi','nuova-famiglia'])
event(ds,'torre-annunziata-massacre','Torre Annunziata massacre','1984-08-26','torre-annunziata','massacre',
 'Gunmen killed eight people linked to Valentino Gionta in Torre Annunziata, during the war that followed Bardellino\'s attack on the Nuvolettas.',
 'corroborated',[ev(s,note='Cites De Stefano, I boss della camorra (2011).')],[part('valentino-gionta','his men were targeted','corroborated')],['nuvoletta-clan','casalesi'])
p=P['lorenzo-nuvoletta']; addorg('lorenzo-nuvoletta','nuvoletta-clan')
p.update(summary='Head of the Nuvoletta clan of Marano, heir to a family of landowners and the Camorra boss closest to Cosa Nostra: his calls with Luciano Leggio were intercepted, and Tommaso Buscetta testified that he represented Campania on the Commission. Pasquale Galasso said Riina, Provenzano and Bagarella attended Camorra meetings at the Nuvoletta farmhouse in 1981. He died in 1994 after a long illness.',
 research={'status':'tertiary-index','gaps':['Dates of his time at the head of the clan not given']},role='Head of the Nuvoletta clan; Camorra member of the Sicilian Commission',
 facts=[fact('1981','Hosted Camorra meetings at his farmhouse attended by Riina, Provenzano and Bagarella, according to Pasquale Galasso.','testimony',[ev(s,note='Cites Behan, See Naples and Die (2002), p. 111.')]),
        fact('1984','Represented Campania on the Sicilian Mafia Commission, according to Tommaso Buscetta.','testimony',[ev(s,note='Cites napolionline, "Clan Nuvoletta".')],approx=True)])
hr('boss','lorenzo-nuvoletta','nuvoletta-clan','corroborated',[ev(s,note=NF)],end='1994-04-07',role='Head ("regent") of the clan',rank='boss')
hr('member','lorenzo-nuvoletta','commission','testimony',[ev(s,note='Cites napolionline, "Clan Nuvoletta".')],role='Represented Campania, according to Buscetta',rank='member')
rel(ds,A,'ally','lorenzo-nuvoletta','luciano-leggio','corroborated',[ev(s,note=NF)],notes='Their telephone calls were intercepted.')
rel(ds,A,'ally','lorenzo-nuvoletta','michele-greco','testimony',[ev(s,note='Cites Behan (2002), p. 111, reporting Antonino Calderone.')])
rel(ds,A,'rival','antonio-bardellino','lorenzo-nuvoletta','corroborated',[ev(s,note='Cites De Stefano (2011).')],'1984-06-10')
rel(ds,F,'sibling','lorenzo-nuvoletta','angelo-nuvoletta','corroborated',[ev(s)]); rel(ds,F,'sibling','lorenzo-nuvoletta','ciro-nuvoletta','corroborated',[ev(s)]); rel(ds,F,'sibling','angelo-nuvoletta','ciro-nuvoletta','corroborated',[ev(s)])
rel(ds,A,'ally','valentino-gionta','lorenzo-nuvoletta','corroborated',[ev(s,note='Cites De Stefano (2011).')],end='1985',notes='Gionta was arrested in Marano in 1985; Giancarlo Siani suggested the Nuvolettas had helped the arrest.')
p=P['angelo-nuvoletta']; addorg('angelo-nuvoletta','nuvoletta-clan')
p['facts']=[f for f in p['facts'] if f['date'] not in ('2001-05',)]+[fact('2001-05','Arrested, after being on the list of most dangerous fugitives since 1995.','corroborated',[ev(s,note='Cites La Repubblica, 17 May 2001.')]),
  fact(None,'The article reports a life sentence as an organiser of the murder of Giancarlo Siani; the judgment has not been consulted.','corroborated',[ev(s,note='Cites La Repubblica, 17 May 2001; swissinfo.ch, 21 October 2013.')],event='murder-giancarlo-siani')]
hr('member','angelo-nuvoletta','nuvoletta-clan','corroborated',[ev(s,note=NF)],role='Managed the clan\'s finances',rank='underboss')

# ---------- Mazzarella clan
s='wp-mazzarella'
O('mazzarella-clan','Mazzarella clan','Clan Mazzarella','family','camorra','campania','san-giovanni-a-teduccio',
 'Camorra clan founded in the 1960s by the brothers Ciro, Gennaro and Vincenzo Mazzarella in San Giovanni a Teduccio, Naples, as a branch of the smuggling organisation of their relative Michele Zaza; Ciro broke away by buying his own ships. Allied with the Misso and Sarno clans against the Secondigliano Alliance from the late 1980s until 2008, it fought long wars with the Contini and Rinaldi clans and has operated in Spain, Switzerland and the Dominican Republic. Roberto Mazzarella was described as its head when arrested in April 2026.',
 [ev(s,note='Cites InterNapoli, 15 April 2019; Globalist, 8 May 2016; crimeblog.it, 9 May 2015; The Guardian, 4 April 2026.')])
p=P['ciro-mazzarella']; addorg('ciro-mazzarella','mazzarella-clan')
p['facts']=[fact('1992','Moved to Switzerland and ran the clan\'s operations from Lugano.','corroborated',[ev(s,note='Cites Limes, 11 March 2000.')],approx=True),
            fact('2002','Arrested in Spain; released in 2006.','corroborated',[ev(s,note='Cites Stylo24, 3 September 2018.')]),
            fact('2018-09-02','Died at his villa in Posillipo.','corroborated',[ev(s,note='Cites Il Roma.')])]
p['summary']='Co-founder of the Mazzarella clan with his brothers Gennaro and Vincenzo, known as "\'o Scellone". A relative of Michele Zaza, he built his own cigarette-smuggling fleet and is described as Zaza\'s true heir, with ties to Sicilian mafiosi: the Catania boss Giuseppe Calderone was reportedly godfather to one of his sons. He died in Naples in 2018.'
hr('founder','ciro-mazzarella','mazzarella-clan','corroborated',[ev(s,note='Cites InterNapoli, 15 April 2019.')],role='Co-founder and boss',rank='boss')
rel(ds,F,'relative','michele-zaza','ciro-mazzarella','corroborated',[ev(s,note='Cites InterNapoli, 15 April 2019.')])
rel(ds,S,'succeeded','michele-zaza','ciro-mazzarella','corroborated',[ev(s,note='Cites Stylo24, 4 September 2018.')],notes='Described as Zaza\'s "true heir" in cigarette smuggling.')
rel(ds,A,'associate','giuseppe-calderone','ciro-mazzarella','corroborated',[ev(s,note='Cites Stylo24, 4 September 2018.')],notes='Calderone was reportedly godfather to one of Mazzarella\'s sons.')
person('vincenzo-mazzarella','Vincenzo Mazzarella','Co-founder of the Mazzarella clan ("\'o Pazzo")',['camorra','mazzarella-clan'],
 'Youngest of the Mazzarella brothers who founded the clan. He was arrested in Paris in 2004, reportedly dealt in diamonds with African criminals, and died in 2018.',
 [fact('2004-12','Arrested in Paris.','corroborated',[ev(s,note='Cites Corriere della Sera, 17 December 2004.')])],
 born={'date':'1956','place':None,'evidence':[ev(s)]},died={'date':'2018','place':None,'evidence':[ev(s,note='Cites Voce di Napoli, 5 November 2018.')]},
 gaps=['The article gives conflicting places of death (Milan; in prison)'],aliases=[{'name':"'o Pazzo",'evidence':[ev(s)]}])
person('gennaro-mazzarella','Gennaro Mazzarella','Co-founder of the Mazzarella clan ("\'o Schizzo")',['camorra','mazzarella-clan'],
 'One of the three Mazzarella brothers who founded the clan. In January 2025 he was arrested in an investigation into extortion in the port of Naples.',
 [fact('2025-01','Arrested in a DDA investigation into extortion at the port of Naples.','corroborated',[ev(s,note='Cites Fanpage, 28 January 2025.')])],
 born={'date':'1949','place':None,'evidence':[ev(s)]},aliases=[{'name':"'o Schizzo",'evidence':[ev(s)]}])
person('roberto-mazzarella','Roberto Mazzarella','Head of the Mazzarella clan until 2026',['camorra','mazzarella-clan'],
 'Described as head of the Mazzarella clan when he was arrested on a murder charge at a resort in Vietri sul Mare on 3 April 2026.',
 [fact('2026-04-03','Arrested on a murder charge at a resort in Vietri sul Mare.','corroborated',[ev(s,note='Cites The Guardian, Euronews and BBC, 4 April 2026.')])],
 gaps=['Relationship to the founding brothers not stated'])
for x in ['vincenzo-mazzarella','gennaro-mazzarella']:
    hr('founder',x,'mazzarella-clan','corroborated',[ev(s)],role='Co-founder',rank='member')
    rel(ds,F,'sibling','ciro-mazzarella',x,'corroborated',[ev(s)])
rel(ds,F,'sibling','gennaro-mazzarella','vincenzo-mazzarella','corroborated',[ev(s)])
hr('boss','roberto-mazzarella','mazzarella-clan','corroborated',[ev(s,note='Cites The Guardian, 4 April 2026.')],end='2026-04-03',role='Head of the clan',rank='boss')
ds.save(); print('ok')
