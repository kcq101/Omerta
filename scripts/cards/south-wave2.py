# Sacra Corona Unita and four more 'ndrine (Pesce, Bellocco, Commisso, Mancuso).
import sys,json; sys.path.insert(0,'/home/user/omerta/scripts/cards')
from lib import *
exec(open('/home/user/omerta/scripts/cards/_common.py').read())
def L(id,name,lon,lat,region):
    if not any(x['id']==id for x in ds.d['locations']): ds.d['locations'].append({'id':id,'name':name,'coords':[lon,lat],'region':region,'kind':'town','coordsNote':'Approximate centre point for display; not a historical boundary.'})
L('mesagne','Mesagne',17.8092,40.5578,'apulia'); L('trani','Trani',16.4097,41.2772,'apulia')
def O(id,name,native,kind,parent,region,seat,summary,evs):
    ds.upsert('organizations',{'id':id,'name':name,'nativeName':native,'kind':kind,'parent':parent,'region':region,'seat':seat,'summary':summary,'evidence':evs,'research':'in-progress'})
def person(id,name,role,orgs,summary,facts,born=None,died=None,gaps=None,category='mafia',aliases=None):
    if id not in P:
        p={'id':id,'name':name,'category':category,'image':None,'born':born,'died':died,'aliases':aliases or [],'facts':[]}; ds.d['people'].append(p); P[id]=p
    p=P[id]; p.update(name=name,role=role,orgs=orgs,summary=summary,facts=facts,research={'status':'tertiary-index','gaps':(gaps or [])+([] if p.get('born') else ['Birth date and place not yet taken from a source'])})
    if aliases: p['aliases']=aliases
for sid,t,pg in [('wp-scu','Sacra Corona Unita','Sacra_Corona_Unita'),('wp-pesce',"Pesce 'ndrina",'Pesce_%27ndrina'),('wp-commisso',"Commisso 'ndrina",'Commisso_%27ndrina'),('wp-mancuso',"Mancuso 'ndrina",'Mancuso_%27ndrina')]: src(sid,t,pg,'en')

# ---------- Sacra Corona Unita
s='wp-scu'
c=[x for x in ds.d['organizations'] if x['id']=='sacra-corona-unita'][0]
c.update(summary='Apulian organisation founded in prison in the early 1980s by Giuseppe "Pino" Rogoli of Mesagne, to counter Raffaele Cutolo\'s NCO in Apulia and its prisons. Its rituals and ranks were modelled on the \'Ndrangheta, whose Bellocco capobastone sanctioned Rogoli as its head; its charter is dated 1 May 1983. Never a single cohesive body, it split into rival groups and, after defections and mass arrests in the early 2000s, ceased to exist as one organisation.',
 evidence=[ev(s,note='Cites Massari (2014), pp. 101–116; ROS Carabinieri report (1993), pp. 51–56; Paoli, Oxford Handbook of Organized Crime (2014).')],research='in-progress',structure='societies')
event(ds,'founding-scu','Founding of the Sacra Corona Unita','1983-05-01','trani','organizational',
 'The charter of the Sacra Corona Unita, seized in 1984 in the cell of its founder Giuseppe Rogoli, is dated 1 May 1983. One account says Rogoli laid its foundations on Christmas night 1981 in Trani prison, with the blessing of the \'Ndrangheta boss Umberto Bellocco.',
 'corroborated',[ev(s,note='Cites the ROS Carabinieri report (1993), pp. 51–56; La Gazzetta del Mezzogiorno, 9 July 2018.')],
 [part('giuseppe-rogoli','founder','corroborated'),part('umberto-bellocco','sanctioned Rogoli as head','corroborated')],['sacra-corona-unita','ndrangheta'])
person('giuseppe-rogoli','Giuseppe Rogoli','Founder and supreme head of the Sacra Corona Unita ("Pino")',['sacra-corona-unita','ndrangheta'],
 'Tiler from Mesagne who founded the Sacra Corona Unita while in prison for a 1980 bank robbery and murder in Giovinazzo. Affiliated to the \'Ndrangheta in prison, he was sanctioned as supreme head by the Bellocco capobastone Umberto Bellocco.',
 [fact('1981-12-25','Laid the foundations of the Sacra Corona Unita in Trani prison, according to one account.','corroborated',[ev(s,note='Cites La Gazzetta del Mezzogiorno, 9 July 2018.')]),
  fact('1983-05-01','Date of the SCU charter later seized in his cell.','official',[ev(s,note='Cites the ROS Carabinieri report (1993), pp. 51–56.')],event='founding-scu')])
P['giuseppe-rogoli']['born']['place']='mesagne'
hr('founder','giuseppe-rogoli','sacra-corona-unita','corroborated',[ev(s,note='Cites the ROS Carabinieri report (1993), pp. 51–56.')],'1983-05-01',role='Founder and supreme head',rank='head')
rel(ds,A,'mentor','umberto-bellocco','giuseppe-rogoli','corroborated',[ev(s,note='Cites La Gazzetta del Mezzogiorno, 9 July 2018.')],'1981',notes='Bellocco affiliated Rogoli to the \'Ndrangheta in prison and sanctioned him as head of the SCU.')

# ---------- Pesce and Bellocco
s='wp-pesce'
O('pesce-ndrina',"Pesce 'ndrina","'Ndrina Pesce",'family','ndrangheta','calabria','rosarno',
 'Family of Rosarno on the Gioia Tauro plain, founded in the 1950s, with a presence in Milan. Allied with the Bellocco, it controlled public contracts at the Gioia Tauro container terminal. The cooperation of Giuseppina Pesce led to Operation All Inside in 2010 and the conviction of its leaders in 2011.',
 [ev(s,note='Cites Gazzetta del Sud, 24 November 2010; Lloyd\'s List, 21 February 2008; Gazzetta del Sud, 21 September 2011.')])
O('bellocco-ndrina',"Bellocco 'ndrina","'Ndrina Bellocco",'family','ndrangheta','calabria','rosarno',
 'Family of Rosarno, allied with the Pesce, with whom it controlled public contracts at the Gioia Tauro container terminal. Its capobastone Umberto Bellocco sanctioned the founding of the Sacra Corona Unita.',
 [ev(s,note='Cites Lloyd\'s List, 21 February 2008.'),ev('wp-scu',note='Cites La Gazzetta del Mezzogiorno, 9 July 2018.')])
person('giuseppe-pesce-1923','Giuseppe Pesce (1923)','Historic boss of the Pesce \'ndrina',['ndrangheta','pesce-ndrina'],
 'Historic boss who moved the Pesce family from serving the big landowners of Rosarno to an entrepreneurial model.',
 [fact('1992','Died; his cousin Antonino and brother Salvatore took over.','corroborated',[ev(s,note='Cites Gazzetta del Sud, 24 November 2010.')])],died=life('1992',None,[ev(s,note='Cites Gazzetta del Sud, 24 November 2010.')]))
person('antonino-pesce','Antonino Pesce','Head of the Pesce \'ndrina after 1992',['ndrangheta','pesce-ndrina'],
 'Cousin of Giuseppe Pesce who led the family after 1992 and was arrested in February 1993; father of Francesco Pesce.',
 [fact('1993-02','Arrested.','corroborated',[ev(s,note='Cites Gazzetta del Sud, 24 November 2010.')])])
person('salvatore-pesce','Salvatore Pesce','Co-head of the Pesce \'ndrina after 1992',['ndrangheta','pesce-ndrina'],
 'Brother of Giuseppe Pesce who co-led the family after 1992; arrested for international drug trafficking in 2005. Father of the cooperating witness Giuseppina Pesce.',
 [fact('2005-11-30','Arrested on international drug-trafficking charges.','corroborated',[ev(s,note='Cites La Repubblica, 30 November 2005.')])])
person('francesco-pesce','Francesco Pesce','Head of the Pesce \'ndrina ("Cicciu testuni")',['ndrangheta','pesce-ndrina'],
 'Son of Antonino Pesce who took command after the arrests of his father and Salvatore Pesce. Arrested near Gioia Tauro port in August 2011 and sentenced to 20 years in the All Inside trial.',
 [fact('2011-08-09','Arrested near the port of Gioia Tauro.','corroborated',[ev(s,note='Cites La Repubblica, 9 August 2011.')]),
  fact('2011-09-20','Sentenced to 20 years at the All Inside trial.','judicial',[ev(s,note='Cites Gazzetta del Sud, 21 September 2011.')],finding='20 years\' imprisonment (first instance).',event='all-inside-verdict')],
 aliases=[{'name':'Cicciu testuni','evidence':[ev(s)]}])
person('giuseppina-pesce','Giuseppina Pesce','Cooperating witness; daughter of Salvatore Pesce',['ndrangheta','pesce-ndrina'],
 'Daughter of Salvatore Pesce who became a cooperating witness. Her statements underpinned Operation All Inside and were central at the trial; she then entered witness protection with her children.',
 [fact('2011-09-20','Her testimony was an important element at the All Inside trial.','corroborated',[ev(s,note='Cites Gazzetta del Sud, 21 September 2011; The Daily Telegraph, 21 April 2011.')],event='all-inside-verdict')],category='cooperator')
promote('vincenzo-pesce','Pesce \'ndrina; power behind the 2009 capo crimine ("u pacciu")',['ndrangheta','pesce-ndrina'],
 'Rosarno figure of the Pesce \'ndrina. Police say he was the power behind Domenico Oppedisano\'s election as capo crimine in 2009, having threatened to take about 30 locali into a separate organisation if Giuseppe Pelle got the post. Sentenced to 20 years in the All Inside trial in 2011.',
 [fact('2009','Threatened to form a breakaway organisation of about 30 locali if Giuseppe Pelle became capo crimine, helping make Domenico Oppedisano capo crimine.','corroborated',[ev(s,note='Cites Gazzetta del Sud, 9 March 2011; Corriere della Sera, 8 March 2012.'),ev('wp-oppedisano',note='Cites Gazzetta del Sud, 21 September 2011.')]),
  fact('2011-09-20','Sentenced to 20 years at the All Inside trial.','judicial',[ev(s,note='Cites Gazzetta del Sud, 21 September 2011.')],finding='20 years\' imprisonment (first instance).',event='all-inside-verdict')],[])
event(ds,'operation-all-inside','Operation All Inside','2010-04-28','rosarno','arrest',
 'Police arrested 30 people for Mafia association in an operation against the Pesce \'ndrina of Rosarno, built on the cooperation of Giuseppina Pesce. About €190 million in clan assets were seized in April 2011.',
 'corroborated',[ev(s,note='Cites The Guardian, 29 April 2010; The Daily Telegraph, 21 April 2011.')],[part('giuseppina-pesce','cooperating witness','corroborated')],['ndrangheta','pesce-ndrina'])
event(ds,'all-inside-verdict','All Inside trial verdict','2011-09-20','rosarno','verdict',
 'Eleven members of the Pesce \'ndrina were convicted; Vincenzo and Francesco Pesce each received 20 years.',
 'judicial',[ev(s,note='Cites Gazzetta del Sud, 21 September 2011.')],[part('vincenzo-pesce','sentenced to 20 years','judicial'),part('francesco-pesce','sentenced to 20 years','judicial'),part('giuseppina-pesce','witness','corroborated')],['ndrangheta','pesce-ndrina'],
 finding='Eleven convictions; 20 years each for Vincenzo and Francesco Pesce (first instance; court not named in the source).',notes='Location shown is the family\'s home town; the court is not named in the source.')
hr('boss','giuseppe-pesce-1923','pesce-ndrina','corroborated',[ev(s,note='Cites Gazzetta del Sud, 24 November 2010.')],end='1992',role='Historic boss',rank='boss')
hr('boss','antonino-pesce','pesce-ndrina','corroborated',[ev(s,note='Cites Gazzetta del Sud, 24 November 2010.')],'1992','1993-02',role='Head after 1992',rank='boss')
hr('boss','salvatore-pesce','pesce-ndrina','corroborated',[ev(s,note='Cites Gazzetta del Sud, 24 November 2010.')],'1992','2005-11-30',role='Co-head after 1992',rank='boss')
hr('boss','francesco-pesce','pesce-ndrina','corroborated',[ev(s,note='Cites La Repubblica, 9 August 2011.')],end='2011-08-09',role='Head after his father\'s and uncle\'s arrests',rank='regent')
hr('member','vincenzo-pesce','pesce-ndrina','corroborated',[ev(s)],role='Member',rank='member')
hr('member','giuseppina-pesce','pesce-ndrina','corroborated',[ev(s)],role='Daughter of Salvatore; cooperating witness',rank='member')
rel(ds,F,'parent','antonino-pesce','francesco-pesce','corroborated',[ev(s)])
rel(ds,F,'parent','salvatore-pesce','giuseppina-pesce','corroborated',[ev(s)])
rel(ds,F,'sibling','giuseppe-pesce-1923','salvatore-pesce','corroborated',[ev(s)])
rel(ds,F,'cousin','giuseppe-pesce-1923','antonino-pesce','corroborated',[ev(s)])
rel(ds,A,'betrayal','giuseppina-pesce','francesco-pesce','corroborated',[ev(s,note='Cites The Daily Telegraph, 21 April 2011.')],'2010',notes='Her cooperation led to Operation All Inside.')
rel(ds,A,'ally','vincenzo-pesce','domenico-oppedisano','corroborated',[ev('wp-oppedisano',note='Cites Gazzetta del Sud, 21 September 2011.')],'2009',notes='Police say he was the power behind Oppedisano.')
for pid in ['umberto-bellocco','gregorio-bellocco','giuseppe-bellocco']:
    hr('boss',pid,'bellocco-ndrina','corroborated',[ev(next(x['id'] for x in ds.d['sources'] if x['id']==f'wpit-{pid}'))],role='Capobastone' if pid!='umberto-bellocco' else 'Head until the 1990s',rank='boss')

# ---------- Commisso
s='wp-commisso'
O('commisso-ndrina',"Commisso 'ndrina","'Ndrina Commisso",'family','ndrangheta','calabria','siderno',
 'Family of Siderno in the Locride, with a branch in the Toronto area known as the Siderno Group. It took over the Siderno locale after Antonio Macrì was killed in 1975 and won a feud with the Costa family (1987–91) that left 28 Costa and 8 Commisso dead.',
 [ev(s,note='Cites National Post, 30 July 2005; Edwards & Auger (2012).')])
person('cosimo-commisso','Cosimo Commisso','Head of the Siderno locale ("Quagghia")',['ndrangheta','commisso-ndrina'],
 'Took command of the Siderno locale shortly after Antonio Macrì\'s killing in 1975. Convicted in Canada in 1982, he was later sentenced to life in Italy for murders during the Costa feud, but was acquitted on review in 2019, a ruling made final by the Court of Cassation in 2020.',
 [fact('1982','Sentenced in Canada to 21 years in a case built on the informant Cecil Kirby.','judicial',[ev(s,note='Cites Schneider (2009), p. 329; Edwards & Auger (2012), p. 121.')],finding='21 years (Canada).'),
  fact('1993','Arrested over five murders and three attempted murders committed in 1989–91 during the Costa feud.','corroborated',[ev(s,note='Cites Toronto Sun, 31 January 2020.')]),
  fact('1998','Sentenced to life.','judicial',[ev(s,note='Cites Toronto Sun, 31 January 2020.')],finding='Life imprisonment (later overturned).'),
  fact('2019-01-09','The Naples Court of Appeal acquitted him on review and ordered his release.','judicial',[ev(s,note='Cites La Riviera Online, 11 January 2019.')],finding='Acquitted on review, Naples Court of Appeal.'),
  fact('2020-01-30','The Court of Cassation made his acquittal for the murders final.','judicial',[ev(s,note='Cites Gazzetta del Sud, 30 January 2020.')],finding='Acquittal made final by the Court of Cassation.')],aliases=[{'name':'Quagghia','evidence':[ev(s)]}])
hr('boss','cosimo-commisso','commisso-ndrina','corroborated',[ev(s,note='Cites National Post, 30 July 2005.')],'1975','1993',role='Head of the Siderno locale',rank='boss',sa=True)
hr('boss','antonio-commisso','commisso-ndrina','corroborated',[ev(s,note='Cites National Post, 30 July 2005.')],'1991',role='Acting boss',rank='regent',sa=True)
hr('boss','antonio-macri','commisso-ndrina','corroborated',[ev(s,note=NF)],end='1975-01-20',role='Undisputed Siderno boss before the Commisso',rank='boss')
P['antonio-commisso']['facts']=[fact('2004-04-15','Definitively convicted of Mafia association and arms trafficking; sentenced to 7 years and 10 months.','judicial',[ev(s,note='Cites National Post, 30 July 2005.')],finding='7 years 10 months, final.'),
  fact('2005-06-28','Arrested in Woodbridge, Ontario, on an extradition warrant.','corroborated',[ev(s,note='Cites La Repubblica and ANSA, 28 June 2005.')])]
P['antonio-commisso']['research']={'status':'tertiary-index','gaps':[]}
rel(ds,F,'cousin','cosimo-commisso','antonio-commisso','corroborated',[ev(s)])
rel(ds,S,'succeeded','antonio-macri','cosimo-commisso','corroborated',[ev(s,note='Cites National Post, 30 July 2005.')],'1975',notes='Macrì\'s nephew Vincenzo briefly succeeded him first.')
event(ds,'commisso-costa-feud','Commisso–Costa feud','1987-01','siderno','war',
 'The Costa \'ndrina challenged the Commisso for control of Siderno. The feud began with the murder of Luciano Costa in January 1987 and ended in 1991 with the Commisso victorious; official tallies count 28 Costa and 8 Commisso dead.',
 'corroborated',[ev(s,note='Cites National Post, 30 July 2005; Ourwindsor.ca, 18 February 2016.')],[part('cosimo-commisso','head of the winning side','corroborated')],['ndrangheta','commisso-ndrina'],endDate='1991')

# ---------- Mancuso
s='wp-mancuso'
O('mancuso-ndrina',"Mancuso 'ndrina","'Ndrina Mancuso",'family','ndrangheta','calabria','limbadi',
 'Family of Limbadi and Nicotera in Vibo Valentia province, split into several branches. Investigations from 2014 identified Luigi Mancuso as the leading figure of the Tyrrhenian mandamento; he was rearrested in Operation Rinascita-Scott in December 2019. Nicotera\'s council was dissolved in 2010 over the clan\'s influence.',
 [ev(s,note='Cites the DIA report, 2nd half 2010, p. 188; Corriere della Calabria, 21 December 2019; La Repubblica, 19 December 2019.')])
promote('luigi-mancuso','Head of the Limbadi locale and the Mancuso \'ndrina ("U Signurino")',['ndrangheta','mancuso-ndrina'],
 'Considered the top figure of the Limbadi locale and, according to investigations from 2014, of the Tyrrhenian mandamento. Arrested in 1993 and released early in 2012, he spent the following years reuniting his family and acting as a peacemaker in Vibo Valentia, before his rearrest in Operation Rinascita-Scott in December 2019.',
 [fact('1993-06','Arrested.','corroborated',[ev(s,note='Cites Quotidiano del Sud, 21 July 2012.')]),
  fact('2012-07','Released eleven years early.','corroborated',[ev(s,note='Cites Quotidiano del Sud, 21 July 2012.')]),
  fact('2019-12-19','Rearrested in Operation Rinascita-Scott.','corroborated',[ev(s,note='Cites La Repubblica, 19 December 2019.')],event='rinascita-scott')],[])
event(ds,'rinascita-scott','Operation Rinascita-Scott','2019-12-19','vibo-valentia','arrest',
 'Mass operation against the \'Ndrangheta of Vibo Valentia province. Luigi Mancuso was rearrested; investigators found he had been reuniting the Mancuso family and acting as a peacemaker in the area since 2012.',
 'corroborated',[ev(s,note='Cites La Repubblica, 19 December 2019.')],[part('luigi-mancuso','arrested','corroborated')],['ndrangheta','mancuso-ndrina'])
hr('boss','luigi-mancuso','mancuso-ndrina','corroborated',[ev(s,note='Cites Corriere della Calabria, 21 December 2019.')],role='Head of the Limbadi locale',rank='boss')
person('pantaleone-mancuso-scarpuni','Pantaleone Mancuso ("Scarpuni")','Mancuso \'ndrina; life sentence upheld 2020',['ndrangheta','mancuso-ndrina'],
 'Member of the Mancuso family, son of "Don Turi", who led its armed wing. Held under 41-bis; the Court of Cassation upheld his life sentence in October 2020.',
 [fact('2020-10','The Court of Cassation upheld his life sentence.','judicial',[ev(s,note='Cites Il Vibonese, 31 October 2020.')],finding='Life imprisonment, upheld by the Court of Cassation.')])
hr('member','pantaleone-mancuso-scarpuni','mancuso-ndrina','corroborated',[ev(s)],role='Armed wing',rank='capodecina')
ds.save(); print('ok')
