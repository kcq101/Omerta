# Southern dossiers: Giuliano clan, Lo Russo clan, Barbaro and Morabito 'ndrine; Panaro, Sebastiano Pelle.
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
for sid,t,pg in [('wp-erminia-giuliano','Erminia Giuliano','Erminia_Giuliano'),('wp-lo-russo','Salvatore Lo Russo','Salvatore_Lo_Russo'),('wp-panaro','Nicola Panaro','Nicola_Panaro'),('wp-seb-pelle','Sebastiano Pelle','Sebastiano_Pelle'),('wp-g-barbaro','Giuseppe Barbaro','Giuseppe_Barbaro'),('wp-rocco-morabito-1960','Rocco Morabito (mobster, born 1960)','Rocco_Morabito_(mobster,_born_1960)')]: src(sid,t,pg,'en')
L('forcella','Forcella',14.2620,40.8510,'campania','naples'); L('miano','Miano',14.2360,40.8840,'campania','naples'); L('lusciano','Lusciano',14.1900,40.9700,'campania'); L('melito-di-porto-salvo','Melito di Porto Salvo',15.7830,37.9230,'calabria')

O('giuliano-clan','Giuliano clan','Clan Giuliano','clan','camorra','campania','forcella','Camorra clan of the Giuliano family, based in the Forcella district of Naples, with interests in drugs, counterfeit banknotes and illegal football betting. Its male leaders were all arrested by 2000; Erminia Giuliano then ran it until her own arrest that December, and her brother Luigi turned state witness in 2002.',[ev('wp-erminia-giuliano',note='Cites refs [1], [3] and [5] of the article; clan membership and interests partly uncited.')])
O('lo-russo-clan','Lo Russo clan','Clan Lo Russo','clan','camorra','campania','miano','Camorra clan of the Lo Russo family, based in Miano in northern Naples and active for over thirty years. Its leaders Salvatore and later his son Antonio became collaborators; the clan is considered to have ended with the arrest of its last leader, Vincenzo Lo Russo, around 2016.',[ev('wp-lo-russo',note='Cites refs [3]–[5]; the clan\'s reach and duration are uncited.')])
O('barbaro-ndrina',"Barbaro 'ndrina","'Ndrina Barbaro",'family','ndrangheta','calabria','plati','\'Ndrina of the Barbaro family of Platì, to which seventeen high-profile kidnappings are attributed. Kidnapping ransoms were invested in cocaine trafficking (in a cartel with the Mafia family of Mariano Agate) and in construction around Buccinasco near Milan. Platì is honeycombed with bunkers and tunnels used to hide fugitives.',[ev('wp-g-barbaro',note='Cites refs [5], [7], [8], [11] and [12] of the article.')])
O('morabito-ndrina',"Morabito 'ndrina","'Ndrina Morabito",'family','ndrangheta','calabria','africo','\'Ndrina of the Morabito family of Africo, led by Giuseppe Morabito ("Tiradrittu") until his arrest in February 2004 and then, according to the article, by his son Rocco.',[ev('wp-rocco-morabito-1960',note='Leadership succession has no footnote in the article.')])

event(ds,'arrest-erminia-giuliano','Erminia Giuliano arrested in Forcella','2000-12-23','forcella','arrest','After more than ten months on the run, Erminia "Celeste" Giuliano, then running the Giuliano clan, was found by police hiding in a secret room behind a kitchen cupboard at her daughter\'s house in Forcella.','corroborated',[ev('wp-erminia-giuliano',note='Cites refs [3] (Corriere della Sera) and [5] (BBC News, 24 December 2000).')],[part('erminia-giuliano','arrested','corroborated')],['camorra','giuliano-clan'])
event(ds,'kidnapping-sgarella','Kidnapping of Alessandra Sgarella','1997-12-11',None,'kidnapping','Alessandra Sgarella was kidnapped and held for 266 days before her release on 4 September 1998 after a ransom of about US$5 million. Giuseppe Barbaro of Platì is described as a key figure in the negotiations.','corroborated',[ev('wp-g-barbaro',note='Cites ref [6] of the article.')],[part('giuseppe-barbaro','described as key figure in ransom negotiations','corroborated')],['ndrangheta','barbaro-ndrina'],endDate='1998-09-04')
event(ds,'arrest-giuseppe-barbaro','Giuseppe Barbaro arrested in a Platì bunker','2001-12-10','plati','arrest','Giuseppe Barbaro, "\'u Sparitu", on the run since 1987 and on the list of the 30 most wanted fugitives, was arrested with his wife in an underground bunker in Platì.','corroborated',[ev('wp-g-barbaro',note='Cites refs [2] and [9] of the article.')],[part('giuseppe-barbaro','arrested','corroborated')],['ndrangheta','barbaro-ndrina'])
event(ds,'arrest-panaro','Nicola Panaro arrested','2010-04-14','lusciano','arrest','Nicola Panaro, considered the effective leader of the Casalesi clan and on the most-wanted list, was arrested in Lusciano.','corroborated',[ev('wp-panaro',note='Cites ref [4] of the article (La Repubblica, 14 April 2010).')],[part('nicola-panaro','arrested','corroborated')],['camorra','casalesi'])
event(ds,'arrest-sebastiano-pelle','Sebastiano Pelle arrested','2011-11-09','reggio-calabria','arrest','Sebastiano Pelle of San Luca, nephew of the capo crimine Antonio Pelle and on the Interior Ministry\'s most-wanted list, was arrested in Reggio Calabria.','corroborated',[ev('wp-seb-pelle',note='Cites ref [1] of the article.')],[part('sebastiano-pelle','arrested','corroborated')],['ndrangheta','pelle-vottari-ndrina'])

s='wp-erminia-giuliano'
promote('erminia-giuliano','Head of the Giuliano clan of Forcella ("Celeste")',['camorra','giuliano-clan'],
 'Sister of the Giuliano brothers of Forcella, nicknamed "Celeste" for her blue eyes. After her brother Luigi\'s arrest in 2000 she ran the clan\'s business, specialising in counterfeit banknotes, and was ranked among Italy\'s 30 most dangerous criminals. She was found in a hidden room in Forcella in December 2000; police chief Carlo Gualdi called her "a true leader". Later released, she lived in Formia; in 2019 the state seized her assets over a past conviction for mafia-type association.',
 [fact('2000','Took over the clan\'s business after her brother Luigi\'s arrest; her nephew Pio Vittorio was considered inept.','corroborated',[ev(s,note='Cites ref [4] (New York Times) for the nephew; the takeover sentence has no footnote of its own.')]),
  fact('2000-12-23','Arrested after more than ten months on the run, in a secret room at her daughter\'s house in Forcella.','corroborated',[ev(s,note='Cites refs [3] and [5] of the article.')],event='arrest-erminia-giuliano'),
  fact('2002-09','Her brother Luigi became a state witness and testified against Camorra figures, including members of his own clan.','corroborated',[ev(s,note='Cites ref [3] of the article.')]),
  fact('2019-01','The state seized her assets on the basis of a past conviction for mafia-type association.','judicial',[ev(s,note='Cites ref [8] of the article (InterNapoli, 22 January 2019).')],finding='Past conviction for mafia-type association (court and date not given).')],
 ['Birth date has no footnote','The 1997 stabbing and 1999 car attack are uncited allegations'],aliases=[{'name':'Celeste','evidence':[ev(s)]}])
hr('boss','erminia-giuliano','giuliano-clan','corroborated',[ev(s,note='Cites refs [1], [4] and [6] of the article.')],'2000','2000-12-23',role='Ran the clan after her brothers\' arrests',rank='regent')
rel(ds,F,'sibling','luigi-giuliano','erminia-giuliano','corroborated',[ev(s,note='Cites ref [3] of the article.')])
hr('boss','luigi-giuliano','giuliano-clan','corroborated',[ev(s,note='Cites ref [3] of the article.')],end='2000',role='Leader of the clan until his arrest',rank='boss')
if 'giuliano-clan' not in P['luigi-giuliano']['orgs']: P['luigi-giuliano']['orgs'].append('giuliano-clan')

s='wp-lo-russo'
promote('salvatore-lo-russo','Head of the Lo Russo clan of Miano; later a collaborator',['camorra','lo-russo-clan'],
 'Head of the Lo Russo clan of Miano in northern Naples, officially unemployed. Arrested at home in Miano in August 2007 on charges of conspiring to murder rival Camorristi during the Scampia feud, he later became a collaborator, as did his son Antonio after his own arrest in Nice.',
 [fact('2007-08-30','Arrested by the Carabinieri at his home in Miano; charged with conspiracy to murder rival Camorristi during the Scampia feud.','official',[ev(s,note='Cites ref [2] of the article (La Repubblica, 30 August 2007).')],event='scampia-feud'),
  fact(None,'Said that his son Antonio joined the clan against his wishes; Antonio, a top member, became a collaborator after his arrest in Nice.','testimony',[ev(s,note='Cites refs [4] and [5] of the article.')])],
 ['Leadership of the clan, the 2006 arrest and his collaboration from 2010 have no footnote','No sentences are given'])
hr('boss','salvatore-lo-russo','lo-russo-clan','corroborated',[ev(s,note=NF)],end='2007-08-30',role='Head of the clan',rank='boss')
addpart('scampia-feud','salvatore-lo-russo','charged with conspiracy to murder rivals','official')

s='wp-panaro'
promote('nicola-panaro','Considered the effective leader of the Casalesi clan',['camorra','casalesi'],
 'Casalesi clan member from Casal di Principe, considered in 2008 the effective leader of the clan. Convicted of extortion and Camorra membership, he was a fugitive and on the Interior Ministry\'s most-wanted list until his arrest in Lusciano in April 2010. He was accused of being the clan\'s intermediary in financial dealings with the politician Nicola Cosentino.',
 [fact(None,'Convicted of extortion and Camorra membership; still had nine years and four months to serve.','judicial',[ev(s,note='Cites ref [1] (Interior Ministry notice).')],finding='Nine years and four months to serve.'),
  fact('2008-09-30','Considered the effective leader of the clan.','corroborated',[ev(s,note='Cites ref [2] (Rai News).')]),
  fact('2009-01-08','An international arrest warrant was issued.','official',[ev(s,note='Cites ref [1] of the article.')]),
  fact('2009-12-03','Accused of acting as the clan\'s intermediary in financial transactions with Nicola Cosentino.','official',[ev(s,note='Cites ref [5] (La Repubblica Napoli). An accusation, not a verdict.')]),
  fact('2010-04-14','Arrested in Lusciano.','corroborated',[ev(s,note='Cites ref [4] of the article.')],event='arrest-panaro')],
 ['Birth date, the 1999 arrest and the 1991 Scalzone murder charge rest on uncited or block-level citations'])
hr('boss','nicola-panaro','casalesi','corroborated',[ev(s,note='Cites ref [2] of the article.')],'2008','2010-04-14',role='Considered the effective leader',rank='regent',sa=True)

s='wp-seb-pelle'
promote('sebastiano-pelle','San Luca cocaine broker; nephew of the capo crimine',['ndrangheta','pelle-vottari-ndrina'],
 'Nephew of Antonio Pelle, patriarch of the San Luca locale and titular capo crimine. Wanted from 1995 for drug and weapons trafficking, he managed the San Luca clans\' cocaine trade abroad and, according to investigators, returned to San Luca to take over after his uncle died in November 2009. He was arrested in Reggio Calabria in November 2011.',
 [fact('2006','Investigations to extradite him were extended internationally.','official',[ev(s,note='Cites refs [2] and [4] of the article.')]),
  fact(None,'Managed the cocaine trade abroad for the San Luca clans.','corroborated',[ev(s,note='Cites ref [1] of the article.')]),
  fact('2009-11','According to investigators, returned to San Luca to take over when his uncle Antonio died.','official',[ev(s,note='Cites ref [1] of the article.')]),
  fact('2011-11-09','Arrested in Reggio Calabria.','corroborated',[ev(s,note='Cites ref [1] of the article.')],event='arrest-sebastiano-pelle'),
  fact(None,'The article reports a 14-year prison term (no footnote; judgment not consulted).','corroborated',[ev(s,note=NF)])],
 ['Birth date and the 1995 warrant have no footnote'])
hr('member','sebastiano-pelle','pelle-vottari-ndrina','corroborated',[ev(s,note='Cites ref [1] of the article.')],role='Cocaine broker; said to have taken over after 2009',rank='member')
rel(ds,F,'relative','antonio-pelle','sebastiano-pelle','corroborated',[ev(s,note='Cites ref [1] of the article.')],notes='Uncle and nephew.')

s='wp-g-barbaro'
promote('giuseppe-barbaro','Platì boss, "\'u Sparitu"; fourteen years on the run',['ndrangheta','barbaro-ndrina'],
 'Son of Francesco Barbaro of Platì, nicknamed "\'u Sparitu" (the Disappeared). On the run from 1987 and listed among Italy\'s 30 most wanted from 1992 for murder, kidnapping and mafia association, he gradually took over the \'ndrina from his ageing father. He is described as a key figure in the ransom talks for Alessandra Sgarella (1997–98). He was arrested with his wife in an underground bunker in Platì in December 2001.',
 [fact('1989-01-05','His father Francesco was arrested; he died in prison in 2018 aged 91.','corroborated',[ev(s,note='Cites ref [3] of the article.')]),
  fact('1992','Listed among the 30 most wanted fugitives in Italy, wanted for murder, kidnapping and mafia association.','official',[ev(s,note='Cites ref [9] of the article (dead link).')]),
  fact('1997-12-11','Described as a key figure in the negotiations over the kidnapping of Alessandra Sgarella, released after 266 days.','corroborated',[ev(s,note='Cites ref [6] of the article.')],event='kidnapping-sgarella'),
  fact('2001-12-10','Arrested with his wife in an underground bunker in Platì.','corroborated',[ev(s,note='Cites ref [2] of the article.')],event='arrest-giuseppe-barbaro')],
 ['Birth date and his description as a boss have no footnote','The start of his time on the run (1987) has no footnote of its own'],aliases=[{'name':"'u Sparitu",'evidence':[ev(s)]}])
hr('boss','giuseppe-barbaro','barbaro-ndrina','corroborated',[ev(s,note='Cites refs [4] and [10] of the article.')],end='2001-12-10',role='Took over gradually from his father while on the run',rank='boss')
hr('boss','francesco-barbaro','barbaro-ndrina','corroborated',[ev(s,note=NF)],end='1989-01-05',role='One of the leaders of the \'ndrina',rank='boss')
rel(ds,F,'parent','francesco-barbaro','giuseppe-barbaro','corroborated',[ev(s,note=NF)])
rel(ds,S,'succeeded','francesco-barbaro','giuseppe-barbaro','corroborated',[ev(s,note='Cites ref [4] of the article.')])
for i in ['francesco-barbaro']:
    if 'barbaro-ndrina' not in P[i]['orgs']: P[i]['orgs'].append('barbaro-ndrina')

s='wp-rocco-morabito-1960'
promote('rocco-morabito-1960','Africo \'ndrina leader, son of "Tiradrittu"',['ndrangheta','morabito-ndrina'],
 'Son of Giuseppe Morabito ("Tiradrittu"), head of the Morabito \'ndrina of Africo, whom he succeeded after his father\'s arrest in February 2004. Seen as a peacemaker and broker with ties in Lombardy, he was recorded in the March 2010 bugging of Giuseppe Pelle\'s home and was arrested in Melito di Porto Salvo on 26 April 2010 while visiting his sister.',
 [fact('2004-02','Succeeded his father as head of the clan after his father\'s arrest.','corroborated',[ev(s,note=NF)]),
  fact('2010-03','Police bugged the home of Giuseppe Pelle in San Luca; hundreds of meetings were recorded within about a month.','corroborated',[ev(s,note='Cites ref [2] of the article (La Repubblica, 30 September 2011).')]),
  fact('2010-04-26','Arrested in Melito di Porto Salvo while visiting his sister.','corroborated',[ev(s,note='Cites refs [5] and [6] of the article.')])],
 ['Birth date, family relationship and succession have no footnote','No sentences are given'])
hr('boss','rocco-morabito-1960','morabito-ndrina','corroborated',[ev(s,note=NF)],'2004-02','2010-04-26',role='Head of the clan',rank='boss')
hr('boss','giuseppe-morabito','morabito-ndrina','corroborated',[ev(s,note=NF)],end='2004-02',role='Head of the clan ("Tiradrittu")',rank='boss')
rel(ds,F,'parent','giuseppe-morabito','rocco-morabito-1960','corroborated',[ev(s,note=NF)])
rel(ds,S,'succeeded','giuseppe-morabito','rocco-morabito-1960','corroborated',[ev(s,note=NF)],'2004-02')
rel(ds,A,'associate','rocco-morabito-1960','giuseppe-pelle','corroborated',[ev(s,note='Cites refs [2] and [3] of the article.')],notes='Both described as having succeeded their fathers at the head of Ionic-side clans.')
if 'morabito-ndrina' not in P['giuseppe-morabito']['orgs']: P['giuseppe-morabito']['orgs'].append('morabito-ndrina')
ds.save(); print('ok')
