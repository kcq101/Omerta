# Camorra and 'Ndrangheta, first pass: structure, clans, leaders and key events, from the Wikipedia articles on each clan.
import sys,json; sys.path.insert(0,'/home/user/omerta/scripts/cards')
from lib import *
exec(open('/home/user/omerta/scripts/cards/_common.py').read())
def L(id,name,lon,lat,region,kind='town',within=None):
    o={'id':id,'name':name,'coords':[lon,lat],'region':region,'kind':kind,'coordsNote':'Approximate centre point for display; not a historical boundary.'}
    if within: o['within']=within
    if not any(x['id']==id for x in ds.d['locations']): ds.d['locations'].append(o)
for a in [('casal-di-principe','Casal di Principe',14.1306,41.0089,'campania'),('ottaviano','Ottaviano',14.4808,40.8506,'campania'),('secondigliano','Secondigliano',14.2603,40.8986,'campania','district','naples'),
          ('scampia','Scampia',14.2392,40.9050,'campania','district','naples'),('castel-volturno','Castel Volturno',13.9417,41.0331,'campania'),('giugliano','Giugliano in Campania',14.1953,40.9283,'campania'),
          ('archi','Archi',15.6603,38.1361,'calabria','district','reggio-calabria'),('gioia-tauro','Gioia Tauro',15.8986,38.4247,'calabria'),('san-luca','San Luca',16.0669,38.1469,'calabria'),
          ('rosarno','Rosarno',15.9789,38.4878,'calabria'),('polsi','Sanctuary of Polsi',16.0444,38.1500,'calabria','landmark'),('locri','Locri',16.2614,38.2392,'calabria'),('siderno','Siderno',16.3011,38.2794,'calabria'),
          ('duisburg','Duisburg',6.7623,51.4344,'international','city')]: L(*a)
def O(id,name,native,kind,parent,region,seat,summary,evs):
    ds.upsert('organizations',{'id':id,'name':name,'nativeName':native,'kind':kind,'parent':parent,'region':region,'seat':seat,'summary':summary,'evidence':evs,'research':'in-progress'})
def person(id,name,role,orgs,summary,born=None,died=None,aliases=None,facts=None,gaps=None,category='mafia',conflicts=None):
    if id in P: p=P[id]
    else:
        p={'id':id,'name':name,'category':category,'image':None,'born':born,'died':died,'aliases':[],'facts':[]}; ds.d['people'].append(p); P[id]=p
    p.update(name=name,role=role,orgs=orgs,summary=summary,facts=facts or [],research={'status':'tertiary-index','gaps':(gaps or []) + ([] if (born or p.get('born')) else ['Birth date and place not yet taken from a source'])})
    if born and not p.get('born'): p['born']=born
    if died and not p.get('died'): p['died']=died
    if aliases: p['aliases']=aliases
    if conflicts: p['conflicts']=conflicts
for sid,t,pg in [('wp-camorra','Camorra','Camorra'),('wp-ndrangheta',"'Ndrangheta",'%27Ndrangheta'),('wp-casalesi','Casalesi clan','Casalesi_clan'),('wp-cutolo','Raffaele Cutolo','Raffaele_Cutolo'),
  ('wp-secondigliano-alliance','Secondigliano Alliance','Secondigliano_Alliance'),('wp-di-lauro-clan','Di Lauro clan','Di_Lauro_clan'),('wp-de-stefano',"De Stefano 'ndrina",'De_Stefano_%27ndrina'),
  ('wp-piromalli',"Piromalli 'ndrina",'Piromalli_%27ndrina'),('wp-oppedisano','Domenico Oppedisano','Domenico_Oppedisano'),('wp-duisburg','Duisburg massacre','Duisburg_massacre')]: src(sid,t,pg,'en')

# ---------- the two organisations
c=[x for x in ds.d['organizations'] if x['id']=='camorra'][0]
c.update(summary='The Camorra of Naples and Campania is a loose confederation of independent clans, each led by its own boss and bound by kinship, with no central leadership. Its "horizontal" structure makes it prone to feuds but resilient to arrests. Raffaele Cutolo\'s attempt to unify it in the 1970s as the Nuova Camorra Organizzata failed against the Nuova Famiglia; today the Secondigliano Alliance, the Mazzarella and the Casalesi are among the strongest groups.',
 evidence=[ev('wp-camorra',note='Cites notes 35, 41, 58 of the article for the clan structure.')],research='in-progress',structure='decentralised-clans')
n=[x for x in ds.d['organizations'] if x['id']=='ndrangheta'][0]
n.update(summary='The \'Ndrangheta of Calabria is built on kinship. Its basic unit is the \'ndrina, a family that controls a town or district, grouped into locali. Since 1991 a superior body, La Provincia (the Crimine), has sat above three mandamenti: the Ionian coast, the Tyrrhenian plain of Gioia Tauro, and Reggio Calabria. Its head, the capo crimine, is elected for a limited term at the annual meeting near the sanctuary of Polsi; his power over the families is limited. Operation Crimine in July 2010 showed the structure to be more hierarchical than previously thought.',
 evidence=[ev('wp-ndrangheta',note='No author or page given for the structure section.')],research='in-progress',structure='kinship-locali')
O('ndrangheta-provincia','La Provincia (the Crimine)','La Provincia / Il Crimine','body','ndrangheta','calabria','polsi',
 'The superior body of the \'Ndrangheta, set up in 1991 after the Second \'Ndrangheta War, above the three mandamenti. Its head, the capo crimine, is elected for a limited term at the meeting of locale bosses held near the sanctuary of Polsi since at least the 1950s. Pentiti have said the post rotated between the Piromalli and Nirta families from the mid-1970s.',
 [ev('wp-ndrangheta'),ev('wp-piromalli',note='Cites Paoli, Mafia Brotherhoods (2003), p. 60.')])

# ---------- Camorra clans and factions
O('nco','Nuova Camorra Organizzata','Nuova Camorra Organizzata','faction','camorra','campania','ottaviano',
 'Founded by Raffaele Cutolo in Ottaviano on 24 October 1970 in an attempt to unify the Camorra under one hierarchy. Cutolo ran it from prison with his sister Rosetta; its war with the Nuova Famiglia in 1980–83 left several hundred dead, and about 1,000 of its members were arrested in June 1983.',
 [ev('wp-cutolo',note='Cites Behan, The Camorra (1996), pp. 52–53, 58; Haycraft (1987), p. 207.')])
O('nuova-famiglia','Nuova Famiglia','Nuova Famiglia','faction','camorra','campania','naples',
 'Confederation of Camorra clans formed in 1979 to oppose Cutolo\'s NCO, including Carmine Alfieri, Pasquale Galasso, Mario Fabbrocino, the Nuvoletta of Marano, Antonio Bardellino of Casal di Principe and Michele Zaza.',
 [ev('wp-cutolo',note='Cites Behan (1996), p. 58; Haycraft (1987), p. 207.')])
O('casalesi','Casalesi clan','Clan dei Casalesi','family','camorra','campania','casal-di-principe',
 'Confederation of clans from Casal di Principe, in Caserta province, formed by Antonio Bardellino in the 1970s. After Bardellino was killed in 1988, Francesco Schiavone took over, with Francesco Bidognetti; Antonio Iovine and Michele Zagaria later ruled jointly. The Spartacus trial ended in June 2008 with 36 convictions, 16 of them life sentences.',
 [ev('wp-casalesi',note='Cites Saviano, Gomorrah; The Telegraph and Corriere del Mezzogiorno, 20 June 2008.')])
O('secondigliano-alliance','Secondigliano Alliance','Alleanza di Secondigliano','faction','camorra','campania','secondigliano',
 'Alliance of the Licciardi, Contini and Mallardo clans formed in north Naples around the turn of the 1990s. After its founders died or were jailed, Maria Licciardi led it until her arrest in 2001. Prosecutors named it in 2023 as one of the two most powerful Camorra groups.',
 [ev('wp-secondigliano-alliance',note='Cites Behan, See Naples and Die (2002); Fiandaca (2007), p. 15.'),ev('wp-camorra',note='Cites note 5 (prosecutor Giovanni Melillo, 2023).')])
O('di-lauro-clan','Di Lauro clan','Clan Di Lauro','family','camorra','campania','secondigliano',
 'Founded in Secondigliano in 1982 by Paolo Di Lauro. At its peak it made Secondigliano Europe\'s largest open-air drug market. When Paolo went on the run in 2002 his sons Cosimo and Vincenzo took over; former allies broke away as the Scissionisti and the Scampia feud of 2004–05 followed.',
 [ev('wp-di-lauro-clan',note='Cites El País, 10 March 2019; International Herald Tribune, 17 September 2005.')])

# ---------- 'Ndrangheta clans
O('de-stefano-ndrina',"De Stefano 'ndrina","'Ndrina De Stefano",'family','ndrangheta','calabria','archi',
 'Family from the Archi district of Reggio Calabria, also called De Stefano-Tegano. The De Stefano brothers rose in the First \'Ndrangheta War (1974–76); Giorgio was killed in 1977 and Paolo in 1985, which opened the Second War. Orazio De Stefano and his cousin Giorgio then led it, followed by Paolo\'s son Giuseppe.',
 [ev('wp-de-stefano',note='Cites Paoli, Mafia Brotherhoods, pp. 50–51; La Repubblica, 15 October 1985.')])
O('piromalli-ndrina',"Piromalli 'ndrina","'Ndrina Piromalli",'family','ndrangheta','calabria','gioia-tauro',
 'Family of Gioia Tauro on the Tyrrhenian coast. Girolamo "Mommo" Piromalli led its rise and shared power with Antonio Macrì and Domenico Tripodo until the First \'Ndrangheta War; his brother Giuseppe succeeded him in 1979. It imposed kickbacks on the Gioia Tauro container port from the mid-1990s. The Molè family was its "military arm".',
 [ev('wp-piromalli',note='Cites Paoli, Mafia Brotherhoods (2003), pp. 49, 60, 218; ANSA, 1 February 2008.')])

# ---------- events
event(ds,'founding-nco','Founding of the Nuova Camorra Organizzata','1970-10-24','ottaviano','organizational',
 'Raffaele Cutolo founded the NCO in his home town of Ottaviano on the feast of his patron saint, aiming to bind the Camorra into a single hierarchy.','corroborated',[ev('wp-cutolo',note='Cites Behan (1996), pp. 52–53.')],[part('raffaele-cutolo','founder','corroborated')],['camorra','nco'])
event(ds,'nco-nf-war','War between the NCO and the Nuova Famiglia','1980','naples','war',
 'Conflict around Naples between Cutolo\'s NCO and the Nuova Famiglia, which left several hundred dead. It turned against Cutolo after his military chief Vincenzo Casillo was killed in January 1983; about 1,000 NCO members were arrested on 16–19 June 1983.',
 'corroborated',[ev('wp-cutolo',note='Cites Behan (1996), pp. 58, 107–09; Haycraft (1987), p. 207.')],
 [part('raffaele-cutolo','leader of the NCO','corroborated'),part('carmine-alfieri','Nuova Famiglia leader','corroborated'),part('antonio-bardellino','Nuova Famiglia leader','corroborated')],['camorra','nco','nuova-famiglia'],endDate='1983')
event(ds,'spartacus-verdict','Spartacus trial verdict','2008-06-19','casal-di-principe','verdict',
 'After about ten years, the Spartacus trial of 36 members of the Casalesi clan ended with all defendants found guilty and 16 life sentences, including Francesco Schiavone, Francesco Bidognetti, Antonio Iovine and Michele Zagaria.',
 'judicial',[ev('wp-casalesi',note='Cites The Telegraph and Corriere del Mezzogiorno, 20 June 2008.')],
 [part('francesco-schiavone','sentenced to life','judicial'),part('francesco-bidognetti','sentenced to life','judicial'),part('antonio-iovine','sentenced to life','judicial'),part('michele-zagaria','sentenced to life','judicial')],['camorra','casalesi'],
 finding='All 36 defendants convicted; 16 life sentences. The court is not named in the source.',notes='The courtroom was in Santa Maria Capua Vetere according to other reports; not yet verified here.')
event(ds,'castel-volturno-massacre','Castel Volturno massacre','2008-09-18','castel-volturno','massacre',
 'Six African immigrants were shot dead in Castel Volturno. A riot followed the next day and 500 soldiers were sent to the area; three wanted men were arrested on 30 September with AK-47s.',
 'corroborated',[ev('wp-casalesi',note='Cites BBC News, 19 and 23 September 2008.'),ev('wp-camorra',note='Cites note 66.')],[],['camorra','casalesi'])
event(ds,'scampia-feud','Scampia feud','2004','scampia','war',
 'Former allies of the Di Lauro clan broke away as the Scissionisti di Secondigliano, led by Raffaele Amato, and fought the Di Lauros for control of the drug market in Scampia and Secondigliano. The feud of 2004–05 caused more than 100 killings.',
 'corroborated',[ev('wp-camorra',note='Cites note 45.'),ev('wp-di-lauro-clan',note='Cites International Herald Tribune, 17 September 2005.')],
 [part('cosimo-di-lauro','led the Di Lauro side','corroborated'),part('paolo-di-lauro','clan founder, on the run','corroborated')],['camorra','di-lauro-clan'],endDate='2005')
event(ds,'first-ndrangheta-war','First \'Ndrangheta War','1974-11','reggio-calabria','war',
 'Began with an attack on the De Stefano brothers at the Roof Garden bar in Reggio Calabria in November 1974, ordered by Domenico Tripodo. It ended with the deaths of Tripodo, killed in Poggioreale prison in 1976, and Antonio Macrì, leaving the De Stefano and Piromalli families dominant. About 233 people died.',
 'corroborated',[ev('wp-de-stefano',note='Cites Palmieri, \'Ndrangheta (2005); ANSA, 24 February 2004.'),ev('wp-ndrangheta'),ev('wp-piromalli',note='Cites Dickie, Mafia Republic (2013).')],
 [part('giorgio-de-stefano-1977','wounded in the opening attack','corroborated'),part('paolo-de-stefano','De Stefano leader','corroborated'),part('domenico-tripodo','opposing leader; killed','corroborated')],['ndrangheta','de-stefano-ndrina','piromalli-ndrina'],endDate='1977')
event(ds,'second-ndrangheta-war','Second \'Ndrangheta War','1985-10-13','reggio-calabria','war',
 'Six-year war in Reggio Calabria between the De Stefano, Tegano, Libri and Latella families and the Condello, Imerti, Serraino and Rosmini families, set off after a failed attack on Antonio Imerti and the murder of Paolo De Stefano. Sources put the dead at more than 600. It ended in 1991 with a "pax mafiosa" and the creation of La Provincia.',
 'corroborated',[ev('wp-de-stefano',note='Cites The Observer, 24 February 2008; La Repubblica, 19 February 2008; Antimafia Commission report, 30 July 2003.'),ev('wp-ndrangheta')],
 [part('paolo-de-stefano','killed at the outset','corroborated')],['ndrangheta','de-stefano-ndrina','ndrangheta-provincia'],endDate='1991')
event(ds,'murder-paolo-de-stefano','Murder of Paolo De Stefano','1985-10-13','reggio-calabria','murder',
 'Paolo De Stefano, head of the Archi family, was shot dead two days after a failed car-bomb attack on Antonio Imerti, opening the Second \'Ndrangheta War.',
 'corroborated',[ev('wp-de-stefano',note='Cites La Repubblica, 15 October 1985.')],[part('paolo-de-stefano','victim','corroborated')],['ndrangheta','de-stefano-ndrina'])
event(ds,'duisburg-massacre','Duisburg massacre','2007-08-15','duisburg','massacre',
 'Six men aged 16 to 38 were shot dead in their cars outside a pizzeria in Duisburg, Germany, in the San Luca feud between the Nirta-Strangio and Pelle-Vottari families. The feud began at the 1991 carnival in San Luca; on Christmas Day 2006 Maria Strangio, wife of Nirta-Strangio boss Giovanni Luca Nirta, was killed in an attack on their home.',
 'corroborated',[ev('wp-duisburg',note='Cites The Times and Der Spiegel, 15 August 2007; BBC News, 16 August 2007; La Repubblica, 29 February 2012.')],
 [part('giovanni-strangio','convicted gunman','judicial','Life sentence, Locri, 12 July 2011.')],['ndrangheta'],
 finding='12 July 2011, Criminal Court of Locri: life sentences for Giovanni Strangio, Gianluca, Francesco and Giuseppe Nirta, Francesco Pelle, Sebastiano Romeo, Francesco and Sebastiano Vottari; three others 9–12 years; three acquitted.')
event(ds,'operation-crimine','Operation Crimine','2010-07-13','reggio-calabria','arrest',
 'Two-year investigation ending in about 300 arrests in Calabria and Lombardy, including the capo crimine Domenico Oppedisano, aged 80. It showed the \'Ndrangheta to be more hierarchical than previously believed.',
 'corroborated',[ev('wp-oppedisano',note='Cites Corriere della Sera, 14 July 2010; The Guardian, 13 July 2010.'),ev('wp-ndrangheta')],
 [part('domenico-oppedisano','arrested','corroborated')],['ndrangheta','ndrangheta-provincia'],approx=True)

# ---------- people: Camorra
s='wp-cutolo'
person('raffaele-cutolo','Raffaele Cutolo','Founder and head of the Nuova Camorra Organizzata ("\'o Professore")',['camorra','nco'],
 'Founder of the Nuova Camorra Organizzata, which he ran from prison for most of his life, with his sister Rosetta handling day-to-day business. His bid to unite the Camorra under one hierarchy led to a war with the Nuova Famiglia that left hundreds dead and ended in his defeat in 1983. He was serving four life terms when he died in prison in Parma in 2021.',
 born=life('1941-11-04','ottaviano',[ev(s,note=NF)]),died=life('2021-02-17',None,[ev(s,note='Cites Gazzetta del Sud, 17 February 2021.')],'Died in the prison ward of the Maggiore Hospital, Parma.'),
 aliases=[{'name':"'o Professore",'evidence':[ev(s)]}],
 facts=[fact('1963-02-24','Committed his first murder; sentenced to life, reduced to 24 years on appeal.','judicial',[ev(s,note='Cites Jacquemet (1996), pp. 28–30; Dickie, Mafia Republic (2013), pp. 216–217.')],finding='Life imprisonment, reduced on appeal to 24 years (court not named).'),
  fact('1970-10-24','Founded the Nuova Camorra Organizzata in Ottaviano.','corroborated',[ev(s,note='Cites Behan (1996), pp. 52–53.')],event='founding-nco'),
  fact('1978-02','Escaped from a psychiatric prison.','corroborated',[ev(s,note='Cites Haycraft (1987), p. 214.')]),
  fact('1979-05-15','Arrested at Albanella and returned to Poggioreale.','corroborated',[ev(s,note='Cites Haycraft (1987), p. 214.')]),
  fact('1981','Allegedly involved in securing the release of politician Ciro Cirillo, kidnapped by the Red Brigades.','alleged',[ev(s,note='Cites Haycraft (1987), p. 214; La Repubblica, 12 April 2001.')]),
  fact('1983-06','About 1,000 NCO members were arrested on 16–19 June.','corroborated',[ev(s,note='Cites Behan (1996), p. 58.')],event='nco-nf-war'),
  fact('2021-02-17','Died in prison custody in Parma, aged 79.','corroborated',[ev(s,note='Cites Gazzetta del Sud, 17 February 2021.')])],
 gaps=['His four life sentences are listed in the infobox without courts or dates'])
hr('head','raffaele-cutolo','nco','corroborated',[ev(s,note='Cites Behan (1996), pp. 52–53.')],'1970-10-24','2021-02-17',role='Founder and head',rank='boss')
person('rosetta-cutolo','Rosetta Cutolo','Sister of Raffaele Cutolo; ran the NCO\'s day-to-day business',['camorra','nco'],
 'Raffaele Cutolo\'s sister, who raised him and ran the NCO\'s daily operations from its headquarters in the Medici castle at Ottaviano while he was in prison. She surrendered in 1993 and was charged with Mafia association.',
 aliases=[{'name':"Occh'egghiaccio",'evidence':[ev(s)]}],
 facts=[fact('1993','Surrendered and was charged with Mafia association.','corroborated',[ev(s,note='Cites The Daily Telegraph, 25 June 2000.')])])
hr('deputy','rosetta-cutolo','nco','corroborated',[ev(s,note='Cites Haycraft (1987), p. 200; The Guardian, 16 February 2004.')],role='Ran day-to-day operations',rank='underboss')
rel(ds,F,'sibling','raffaele-cutolo','rosetta-cutolo','corroborated',[ev(s)])
person('vincenzo-casillo','Vincenzo Casillo','Military chief of the NCO ("\'o Nirone")',['camorra','nco'],
 'Member of Cutolo\'s original core group and the NCO\'s main military chief. His killing by allies of Carmine Alfieri in January 1983 marked the start of Cutolo\'s decline.',
 died=life('1983-01',None,[ev(s,note='Cites Behan (1996), pp. 107–09.')]),
 facts=[fact('1983-01','Killed by allies of Carmine Alfieri.','corroborated',[ev(s,note='Cites Behan (1996), pp. 107–09.')],event='nco-nf-war')])
hr('member','vincenzo-casillo','nco','corroborated',[ev(s)],end='1983-01',role='Main military chief',rank='capodecina')
person('pasquale-barra','Pasquale Barra','NCO lieutenant; later a cooperating witness ("\'o Nimale")',['camorra','nco'],
 'Member of Cutolo\'s original core group and an NCO lieutenant who later became a cooperating witness.',category='cooperator',
 facts=[])
hr('member','pasquale-barra','nco','corroborated',[ev(s,note='Cites Behan (1996), p. 55.')],role='Lieutenant',rank='capodecina')
person('carmine-alfieri','Carmine Alfieri','Leader of the Nuova Famiglia, Saviano',['camorra','nuova-famiglia'],
 'Camorra boss from Saviano and Cutolo\'s main rival, a leader of the Nuova Famiglia formed in 1979.',
 facts=[])
hr('boss','carmine-alfieri','nuova-famiglia','corroborated',[ev(s,note='Cites Behan (1996), p. 58; Haycraft (1987), p. 207.')],'1979',role='Leader (Saviano)',rank='boss')
person('antonio-bardellino','Antonio Bardellino','Founder of the Casalesi clan; Nuova Famiglia leader',['camorra','casalesi','nuova-famiglia'],
 'Patriarch of Casal di Principe who formed the Casalesi clan in the 1970s and was a leader of the Nuova Famiglia against Cutolo. He was killed in Brazil in 1988 by his right-hand man, Mario Iovine.',
 died=life('1988',None,[ev('wp-casalesi',note='Cites Saviano, Gomorrah.')],'Killed in Brazil.'),
 facts=[fact('1988','Killed in Brazil by his right-hand man Mario Iovine.','corroborated',[ev('wp-casalesi',note='Cites Saviano, Gomorrah.')])])
hr('founder','antonio-bardellino','casalesi','corroborated',[ev('wp-casalesi',note=NF)],'1975',end='1988',role='Founder and boss',rank='boss',sa=True)
hr('member','antonio-bardellino','nuova-famiglia','corroborated',[ev(s,note='Cites Behan (1996), p. 58.')],'1979',role='Leader (Casal di Principe)',rank='boss')
s='wp-casalesi'
person('mario-iovine','Mario Iovine','Bardellino\'s right-hand man, Casalesi clan',['camorra','casalesi'],
 'Antonio Bardellino\'s right-hand man, who killed him in 1988 and was himself later shot dead in a telephone box in Portugal.',
 facts=[fact('1988','Killed Antonio Bardellino in Brazil.','corroborated',[ev(s,note='Cites Saviano, Gomorrah.')])],gaps=['Date of his own death not given'])
hr('deputy','mario-iovine','casalesi','corroborated',[ev(s,note='Cites Saviano, Gomorrah.')],end='1988',role='Right-hand man to Bardellino',rank='underboss')
rel(ds,A,'betrayal','mario-iovine','antonio-bardellino','corroborated',[ev(s,note='Cites Saviano, Gomorrah.')],'1988',notes='Iovine killed Bardellino.')
SP=[ev(s,note='Cites The Telegraph and Corriere del Mezzogiorno, 20 June 2008.')]
person('francesco-schiavone','Francesco Schiavone','Boss of the Casalesi clan ("Sandokan")',['camorra','casalesi'],
 'Took over the Casalesi clan after Bardellino\'s death in 1988, with Francesco Bidognetti heading its military operations. He was arrested in 1998 and sentenced to life in the Spartacus trial in 2008.',
 facts=[fact('1998','Arrested.','corroborated',[ev('wp-camorra',note='Cites note 62.')]),
  fact('2008-06-19','Sentenced to life at the end of the Spartacus trial.','judicial',SP,finding='Life imprisonment (Spartacus trial).',event='spartacus-verdict')])
hr('boss','francesco-schiavone','casalesi','corroborated',[ev(s,note='Cites Saviano, Gomorrah.')],'1988','1998',role='Boss after Bardellino',rank='boss')
rel(ds,S,'succeeded','antonio-bardellino','francesco-schiavone','corroborated',[ev(s,note='Cites Saviano, Gomorrah.')],'1988')
person('francesco-bidognetti','Francesco Bidognetti','Co-head of Casalesi military operations',['camorra','casalesi'],
 'Headed the Casalesi clan\'s military operations with Francesco Schiavone. Sentenced to life in the Spartacus trial.',
 facts=[fact('2008-06-19','Sentenced to life at the end of the Spartacus trial.','judicial',SP,finding='Life imprisonment (Spartacus trial).',event='spartacus-verdict')])
hr('deputy','francesco-bidognetti','casalesi','corroborated',[ev(s,note='Cites Saviano, Gomorrah.')],'1988',role='Co-head of military operations',rank='underboss')
person('antonio-iovine','Antonio Iovine','Joint head of the Casalesi clan',['camorra','casalesi'],
 'Ruled the Casalesi clan jointly with Michele Zagaria. Sentenced to life in the Spartacus trial in his absence, he was arrested on 17 November 2010.',
 facts=[fact('2008-06-19','Sentenced to life at the end of the Spartacus trial.','judicial',SP,finding='Life imprisonment (Spartacus trial).',event='spartacus-verdict'),
  fact('2010-11-17','Arrested.','corroborated',[ev(s,note='Cites BBC News, 17 November 2010.')])])
hr('boss','antonio-iovine','casalesi','corroborated',[ev(s,note='Cites BBC News, 17 November 2010.')],end='2010-11-17',role='Joint head with Zagaria',rank='boss')
person('michele-zagaria','Michele Zagaria','Joint head, then sole head, of the Casalesi clan',['camorra','casalesi'],
 'Ruled the Casalesi clan jointly with Antonio Iovine, then alone after Iovine\'s arrest. Sentenced to life in the Spartacus trial, he was found in a bunker in his home province on 7 December 2011 after 16 years on the run.',
 facts=[fact('2008-06-19','Sentenced to life at the end of the Spartacus trial.','judicial',SP,finding='Life imprisonment (Spartacus trial).',event='spartacus-verdict'),
  fact('2011-12-07','Arrested in a bunker after 16 years on the run.','corroborated',[ev(s,note='Cites BBC News, 7 December 2011.'),ev('wp-camorra',note='Cites note 64.')])])
hr('boss','michele-zagaria','casalesi','corroborated',[ev(s,note='Cites BBC News, 7 December 2011.')],end='2011-12-07',role='Joint head; sole head from November 2010',rank='boss')
s='wp-secondigliano-alliance'
person('gennaro-licciardi','Gennaro Licciardi','Founder of the Licciardi clan and the Secondigliano Alliance',['camorra','secondigliano-alliance'],
 'Built the Licciardi clan in Secondigliano and started the alliance with the Contini and Mallardo clans.',
 facts=[])
hr('founder','gennaro-licciardi','secondigliano-alliance','corroborated',[ev(s,note='Cites Behan, See Naples and Die (2002).')],role='Founder',rank='boss')
person('maria-licciardi','Maria Licciardi','Head of the Secondigliano Alliance until 2001',['camorra','secondigliano-alliance'],
 'Sister of Gennaro Licciardi. After the alliance\'s founders died or were jailed she took charge, and the group became more organised and secretive under her. Arrested in 2001.',
 facts=[fact('2001','Arrested.','corroborated',[ev(s,note='Cites Behan (2002); The Telegraph, 19 June 2001.')]),
  fact('2019-06','Reportedly escaped arrest in an operation against the alliance that led to more than 120 arrests.','corroborated',[ev(s,note='Cites Fanpage.it, 26 June 2019.')])])
hr('boss','maria-licciardi','secondigliano-alliance','corroborated',[ev(s,note='Cites Fiandaca, Women and the Mafia (2007), p. 15.')],end='2001',role='Head after the founders',rank='regent')
rel(ds,F,'sibling','gennaro-licciardi','maria-licciardi','corroborated',[ev(s)])
person('edoardo-contini','Edoardo Contini','Co-founder of the Secondigliano Alliance (Contini clan)',['camorra','secondigliano-alliance'],
 'Head of the Contini clan and a co-founder of the alliance; he co-led it after 2001.',facts=[])
hr('founder','edoardo-contini','secondigliano-alliance','corroborated',[ev(s,note=NF)],role='Co-founder; co-leader after 2001',rank='boss')
person('francesco-mallardo','Francesco Mallardo','Co-founder of the Secondigliano Alliance (Mallardo clan)',['camorra','secondigliano-alliance'],
 'Head of the Mallardo clan of Giugliano and a co-founder of the alliance. He was serving a 30-year sentence when he died in 2025.',
 died=life('2025-05-29',None,[ev(s,note='Cites NapoliToday, retrieved 2 July 2025.')]),aliases=[{'name':"Ciccio 'e Carlantonio",'evidence':[ev(s)]}],
 facts=[fact('2025-05-29','Died while serving a 30-year sentence, after transfer to a rehabilitation facility for health reasons.','corroborated',[ev(s,note='Cites NapoliToday, retrieved 2 July 2025.')])])
hr('founder','francesco-mallardo','secondigliano-alliance','corroborated',[ev(s,note=NF)],role='Co-founder',rank='boss')
s='wp-di-lauro-clan'
person('paolo-di-lauro','Paolo Di Lauro','Founder of the Di Lauro clan ("Ciruzzo \'o milionario")',['camorra','di-lauro-clan'],
 'Founded the Di Lauro clan in Secondigliano in 1982 and built the largest open-air drug market in Europe. He went on the run in 2002, leaving his sons in charge; former allies then broke away and fought the Scampia feud.',
 aliases=[{'name':'Ciruzzo il milionario','evidence':[ev(s)]}],
 facts=[fact('1982','Founded the Di Lauro clan in Secondigliano.','corroborated',[ev(s,note=NF)]),
  fact('2002','Became a fugitive.','corroborated',[ev(s,note=NF)])],gaps=['His 2005 arrest is not in the clan article; to be taken from his own article'])
hr('founder','paolo-di-lauro','di-lauro-clan','corroborated',[ev(s,note=NF)],'1982',role='Founder and boss',rank='boss')
person('cosimo-di-lauro','Cosimo Di Lauro','Co-leader of the Di Lauro clan',['camorra','di-lauro-clan'],
 'Son of Paolo Di Lauro who co-led the clan with his brother Vincenzo after their father went on the run, during the Scampia feud. Arrested in 2005 and sentenced to life for the murder of Mariano Nocera, he died in prison in 2022.',
 died=life('2022-06',None,[ev(s,note='Cites Internapoli, 14 June 2022.')],'Died in prison.'),
 facts=[fact('2005','Arrested; later sentenced to life for the murder of Mariano Nocera.','judicial',[ev(s,note='Cites Napoli Fanpage, 6 May 2019.')],finding='Life imprisonment (Nocera murder; court and date not given).'),
  fact('2022-06','Died in prison.','corroborated',[ev(s,note='Cites Internapoli, 14 June 2022.')])])
hr('boss','cosimo-di-lauro','di-lauro-clan','corroborated',[ev(s,note=NF)],'2002','2005',role='Co-leader with his brother Vincenzo',rank='regent')
person('marco-di-lauro','Marco Di Lauro','Son of Paolo Di Lauro; fugitive until 2019',['camorra','di-lauro-clan'],
 'Son of Paolo Di Lauro, arrested in Naples on 2 March 2019 and sentenced to life for the murder of an innocent man.',
 facts=[fact('2019-03-02','Arrested in Naples.','corroborated',[ev(s,note='Cites The Citizen.')]),
  fact('2019-11','Sentenced to life for the murder of an innocent man.','judicial',[ev(s,note='Cites La Repubblica, 11 November 2019.')],finding='Life imprisonment (court not named).')])
hr('member','marco-di-lauro','di-lauro-clan','corroborated',[ev(s)],role='Son of the founder',rank='member')
for k in ['cosimo-di-lauro','marco-di-lauro']: rel(ds,F,'parent','paolo-di-lauro',k,'corroborated',[ev(s)])

# ---------- people: 'Ndrangheta
s='wp-de-stefano'
person('domenico-tripodo','Domenico Tripodo','Reggio Calabria boss; member of the 1960s triumvirate ("Mico")',['ndrangheta'],
 'Reggio Calabria boss who, with Girolamo Piromalli and Antonio Macrì, shared power in the \'Ndrangheta from the early 1960s. The De Stefano brothers rose from his clan; he ordered the November 1974 attack on them that opened the First \'Ndrangheta War, was arrested in February 1975 and was killed in Poggioreale prison with the help of Raffaele Cutolo.',
 facts=[fact('1974-11','Ordered the attack on the De Stefano brothers at the Roof Garden bar.','corroborated',[ev(s,note='Cites ANSA, 24 February 2004.')],event='first-ndrangheta-war'),
  fact('1975-02','Arrested.','corroborated',[ev(s,note="Cites Palmieri, 'Ndrangheta (2005).")]),
  fact('1976','Killed in Poggioreale prison, Naples, with the help of Raffaele Cutolo.','corroborated',[ev(s,note="Cites Palmieri, 'Ndrangheta (2005).")],approx=True)],
 gaps=['Dates of birth and death to be taken from his own article'])
person('paolo-de-stefano','Paolo De Stefano','Head of the De Stefano \'ndrina',['ndrangheta','de-stefano-ndrina'],
 'Led the Archi family of Reggio Calabria after his brother Giorgio was killed in 1977. His murder on 13 October 1985, after a failed attack on Antonio Imerti, opened the Second \'Ndrangheta War.',
 died=life('1985-10-13','reggio-calabria',[ev(s,note='Cites La Repubblica, 15 October 1985.')]),
 facts=[fact('1985-10-13','Shot dead in Reggio Calabria.','corroborated',[ev(s,note='Cites La Repubblica, 15 October 1985.')],event='murder-paolo-de-stefano')])
hr('boss','paolo-de-stefano','de-stefano-ndrina','corroborated',[ev(s,note=NF)],'1977-11','1985-10-13',role='Capobastone',rank='boss')
person('giorgio-de-stefano-1977','Giorgio De Stefano (d. 1977)','Eldest De Stefano brother; early boss',['ndrangheta','de-stefano-ndrina'],
 'Eldest of the De Stefano brothers, wounded in the Roof Garden bar attack of November 1974 that opened the First \'Ndrangheta War, and killed on 7 November 1977.',
 died=life('1977-11-07',None,[ev(s,note=NF)]),
 facts=[fact('1974-11','Wounded in the Roof Garden bar attack ordered by Domenico Tripodo.','corroborated',[ev(s,note='Cites ANSA, 24 February 2004.')],event='first-ndrangheta-war'),
  fact('1977-11-07','Killed by a hit squad led, according to the article, by Giuseppe "Peppe" Piromalli.','corroborated',[ev(s,note=NF),ev('wp-piromalli',note='Cites Dickie, Mafia Republic (2013), pp. 190–194.')])])
hr('boss','giorgio-de-stefano-1977','de-stefano-ndrina','corroborated',[ev(s,note=NF)],end='1977-11-07',role='Early boss',rank='boss')
rel(ds,F,'sibling','giorgio-de-stefano-1977','paolo-de-stefano','corroborated',[ev(s)])
rel(ds,S,'succeeded','giorgio-de-stefano-1977','paolo-de-stefano','corroborated',[ev(s,note=NF)],'1977-11')
if 'orazio-de-stefano' in P:
    hr('boss','orazio-de-stefano','de-stefano-ndrina','corroborated',[ev(s,note=NF)],'1985-10','2004-02-22',role='Joint head with his cousin Giorgio, after Paolo\'s death',rank='boss')
    rel(ds,F,'sibling','paolo-de-stefano','orazio-de-stefano','corroborated',[ev(s)])
    rel(ds,S,'succeeded','paolo-de-stefano','orazio-de-stefano','corroborated',[ev(s,note=NF)],'1985-10')
if 'giuseppe-de-stefano' in P:
    hr('boss','giuseppe-de-stefano','de-stefano-ndrina','corroborated',[ev(s,note='Cites La Repubblica, 10 December 2008.')],'2004','2008-12',role='Boss after Orazio\'s arrest',rank='boss')
    rel(ds,F,'parent','paolo-de-stefano','giuseppe-de-stefano','corroborated',[ev(s)])
if 'domenico-tripodo' in P:
    rel(ds,A,'rival','domenico-tripodo','paolo-de-stefano','corroborated',[ev(s)],'1974-11','1976')
if 'giovanni-tegano' in P:
    rel(ds,A,'ally','giovanni-tegano','paolo-de-stefano','corroborated',[ev(s)],notes='The family is also called De Stefano-Tegano.')
s='wp-piromalli'
person('girolamo-piromalli','Girolamo Piromalli','Head of the Piromalli \'ndrina ("Mommo")',['ndrangheta','piromalli-ndrina'],
 'Led the rise of the Piromalli family of Gioia Tauro and, from the early 1960s until the First \'Ndrangheta War, shared power in the \'Ndrangheta with Antonio Macrì and Domenico Tripodo. He died of natural causes in 1979.',
 died=life('1979',None,[ev(s,note='Cites Paoli, Mafia Brotherhoods (2003), p. 49.')],'Died of natural causes.'),aliases=[{'name':'Mommo','evidence':[ev(s)]}],
 facts=[fact('1962','Formed a triumvirate with Antonio Macrì and Domenico Tripodo.','corroborated',[ev(s,note='Cites Paoli (2003), p. 60.')],approx=True),
  fact('1979','Died of natural causes.','corroborated',[ev(s,note='Cites Paoli (2003), p. 49.')])])
hr('boss','girolamo-piromalli','piromalli-ndrina','corroborated',[ev(s,note='Cites Paoli (2003), p. 49.')],end='1979',role='Capobastone',rank='boss')
person('giuseppe-piromalli-1921','Giuseppe Piromalli (1921)','Head of the Piromalli \'ndrina ("Peppe")',['ndrangheta','piromalli-ndrina'],
 'Brother of Girolamo, whom he succeeded in 1979. Captured on 24 February 1984, he died in 2005 aged 83. The De Stefano article says he led the hit squad that killed Giorgio De Stefano in 1977.',
 died=life('2005-02-19',None,[ev(s,note='Cites Paoli (2003), p. 49.')]),
 facts=[fact('1979','Succeeded his brother Girolamo at the head of the family.','corroborated',[ev(s,note='Cites Paoli (2003), p. 49.')]),
  fact('1984-02-24','Captured.','corroborated',[ev(s,note=NF)])])
hr('boss','giuseppe-piromalli-1921','piromalli-ndrina','corroborated',[ev(s,note='Cites Paoli (2003), p. 49.')],'1979','2005-02-19',role='Capobastone',rank='boss')
rel(ds,S,'succeeded','girolamo-piromalli','giuseppe-piromalli-1921','corroborated',[ev(s,note='Cites Paoli (2003), p. 49.')],'1979')
rel(ds,F,'sibling','girolamo-piromalli','giuseppe-piromalli-1921','corroborated',[ev(s)])
rel(ds,A,'rival','giuseppe-piromalli-1921','giorgio-de-stefano-1977','corroborated',[ev('wp-de-stefano',note=NF)],end='1977-11-07',notes='Said to have led the squad that killed Giorgio De Stefano.')
if 'domenico-tripodo' in P:
    rel(ds,A,'ally','girolamo-piromalli','domenico-tripodo','corroborated',[ev(s,note='Cites Paoli (2003), p. 60.')],'1962','1974',sa=True,notes='Triumvirate with Antonio Macrì.')
s='wp-oppedisano'
person('domenico-oppedisano','Domenico Oppedisano','Capo crimine of the \'Ndrangheta (2009–10)',['ndrangheta','ndrangheta-provincia'],
 'Elderly Rosarno figure, little known to police, who was chosen as capo crimine in 2009, reportedly with the backing of Vincenzo Pesce. Arrested in Operation Crimine in July 2010 at the age of 80, he was sentenced to 10 years in 2012.',
 born=life('1930-12-05','rosarno',[ev(s,note=NF)]),
 facts=[fact('2009-08','Chosen as capo crimine at a wedding attended by about 2,000 people, and took office at a banquet at the sanctuary of Polsi.','corroborated',[ev(s,note='Cites Corriere della Sera, 8 March 2012; The Guardian, 13 July 2010; La Stampa, 14 July 2010.')]),
  fact('2010-07','Arrested in Operation Crimine.','corroborated',[ev(s,note='Cites Corriere della Sera, 14 July 2010.')],event='operation-crimine'),
  fact('2012-03-08','Sentenced to 10 years in Reggio Calabria; the prosecution had sought 20.','judicial',[ev(s,note='Cites Corriere della Sera, 8 March 2012; The Independent, 9 March 2012.')],finding='10 years\' imprisonment, Reggio Calabria.')])
hr('head','domenico-oppedisano','ndrangheta-provincia','corroborated',[ev(s,note='Cites Corriere della Sera, 8 March 2012.')],'2009-08','2010-07',role='Capo crimine',rank='head')
person('antonio-pelle','Antonio Pelle','Capo crimine before Oppedisano ("Gambazza")',['ndrangheta','ndrangheta-provincia'],
 'San Luca figure described as the capo crimine before Domenico Oppedisano; he died of natural causes a few months after the 2009 wedding at which his successor was chosen.',
 aliases=[{'name':'Gambazza','evidence':[ev(s)]}],facts=[],gaps=['Dates not given in the source'])
hr('head','antonio-pelle','ndrangheta-provincia','corroborated',[ev(s,note='Paragraph cites Corriere della Sera, 8 March 2012.')],end='2009',role='Capo crimine',rank='head')
rel(ds,S,'succeeded','antonio-pelle','domenico-oppedisano','corroborated',[ev(s,note='Cites Corriere della Sera, 8 March 2012.')],'2009')
s='wp-duisburg'
person('giovanni-strangio','Giovanni Strangio','Nirta-Strangio gunman, Duisburg massacre',['ndrangheta'],
 'Member of the Nirta-Strangio family of San Luca, arrested near Amsterdam in March 2009 and sentenced to life in 2011 for the Duisburg massacre.',
 facts=[fact('2009-03-12','Arrested by Dutch police in Diemen, near Amsterdam.','corroborated',[ev(s,note='Cites Spiegel Online and The Guardian, 13 March 2009.')]),
  fact('2011-07-12','Sentenced to life by the Criminal Court of Locri for the Duisburg massacre.','judicial',[ev(s,note='Cites La Repubblica, Associated Press and Der Spiegel, 12 July 2011.')],finding='Life imprisonment, Locri, 12 July 2011.',event='duisburg-massacre')])
ds.save(); print('ok')
