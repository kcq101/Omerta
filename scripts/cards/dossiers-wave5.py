import sys,json; sys.path.insert(0,'/home/user/omerta/scripts/cards')
from lib import *
ds=DS()
P={p['id']:p for p in ds.d['people']}
H,A,F,S='hierarchy','association','family','succession'
NF='No footnote in the article.'
def src(sid,t,pg,lg='en'): wp(ds,sid,t,f'https://{lg}.wikipedia.org/wiki/{pg}',lg)
for sid,t,pg,lg in [('wp-giuseppe-calderone','Giuseppe Calderone','Giuseppe_Calderone','en'),('wp-antonino-calderone','Antonino Calderone','Antonino_Calderone','en'),
 ('wp-mangano','Vittorio Mangano','Vittorio_Mangano','en'),('wp-cascio-ferro','Vito Cascio Ferro','Vito_Cascio_Ferro','en'),('wp-angelo-la-barbera','Angelo La Barbera','Angelo_La_Barbera','en'),
 ('wp-giovanni-bontade','Giovanni Bontade','Giovanni_Bontade','en'),('wp-di-pisa','Calcedonio Di Pisa','Calcedonio_Di_Pisa','en'),('wp-agate','Mariano Agate','Mariano_Agate','en'),
 ('wp-biondino','Salvatore Biondino','Salvatore_Biondino','it'),('wp-procopio-di-maggio','Procopio Di Maggio','Procopio_Di_Maggio','it')]: src(sid,t,pg,lg)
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

# ---------- new orgs and events
org(ds,'palermo-centro-family','Palermo Centro family','Famiglia di Palermo Centro','palermo',
 'Family of central Palermo led in the 1950s and early 1960s by the brothers Salvatore and Angelo La Barbera, who grew rich in the building boom under mayor Salvo Lima. It was broken up after the First Mafia War.',
 [ev('wp-angelo-la-barbera',note='Cites Servadio, Mafioso (1976), pp. 182–84; Schneider & Schneider (2003), p. 62.')])
org(ds,'mazara-family','Mazara del Vallo family','Famiglia di Mazara del Vallo','mazara-del-vallo',
 'Family of the port town of Mazara del Vallo, in Trapani province. Mariano Agate led it from the 1970s and headed the wider Mazara mandamento, which included Marsala, Salemi and Vita; he was a key ally of the Corleonesi.',
 [ev('wp-agate',note=NF)])
event(ds,'murder-di-pisa','Murder of Calcedonio Di Pisa','1962-12-26','palermo','murder',
 'Calcedonio Di Pisa, head of the Noce family and a member of the first Commission, was shot dead in Piazza Principe di Camporeale while walking to a tobacco kiosk. He had been suspected of cheating on a heroin shipment co-financed by the La Barbera brothers. The killing set off the First Mafia War; Tommaso Buscetta later said Michele Cavataio was responsible.',
 'corroborated',[ev('wp-di-pisa',note='Cites Lewis, The Honoured Society, pp. 217–219; Shawcross & Young, Men of Honour (1987), p. 62; Dickie, Cosa Nostra (2004), p. 311.')],
 [part('calcedonio-di-pisa','victim','corroborated'),part('michele-cavataio','killer, per Buscetta','testimony','Cites Lupo (2009); Stille (1995), p. 103; Dickie (2004), p. 315.')],['cosa-nostra','noce-family'])
event(ds,'first-mafia-war','First Mafia War','1962-12-26','palermo','war',
 'Conflict between Palermo families, set off by the murder of Calcedonio Di Pisa, that pitted the La Barbera brothers against the Greco cousins. Salvatore La Barbera disappeared in January 1963 and Angelo La Barbera was shot in Milan in May. It ended after the Ciaculli car bomb of 30 June 1963, which led to the Commission being dissolved and to mass arrests.',
 'corroborated',[ev('wp-angelo-la-barbera',note='Cites The New York Times, 17 November 1967; Servadio, Mafioso (1976), p. 181.'),ev('wp-di-pisa',note='Cites Lupo (2009), pp. 228–29.')],
 [part('angelo-la-barbera','leader of one faction','corroborated'),part('salvatore-la-barbera','leader of one faction; disappeared','corroborated'),part('salvatore-greco-ciaschiteddu','leader of the opposing faction','corroborated'),part('michele-cavataio','killed Di Pisa, per Buscetta','testimony'),part('calcedonio-di-pisa','first victim','corroborated')],
 ['cosa-nostra','palermo-centro-family','ciaculli-greco','commission'],endDate='1963-06-30')
event(ds,'murder-giovanni-bontate','Murder of Giovanni Bontate and Francesca Citarda','1988-09-28','palermo','murder',
 'Giovanni Bontate, brother of the late Stefano Bontade, was shot dead at home in Palermo together with his wife, Francesca Citarda, who the source says had no part in the Mafia. The killing came while he was on house arrest during the Maxi Trial appeal.',
 'corroborated',[ev('wp-giovanni-bontade',note='Cites UPI, "Gunmen kill Mafia figure and his wife", 28 September 1988.')],
 [part('giovanni-bontate','victim','corroborated'),part('pietro-aglieri','killer, per the article','alleged','No footnote in the article.')],['cosa-nostra','santa-maria-di-gesu'])
event(ds,'murder-angelo-la-barbera','Murder of Angelo La Barbera','1975-10-28',None,'murder',
 'Angelo La Barbera was stabbed to death by three fellow inmates in Perugia prison. Newspapers of the time said the killing was probably ordered by the Greco cousins.',
 'corroborated',[ev('wp-angelo-la-barbera',note='Cites La Stampa, 29 October 1975.')],[part('angelo-la-barbera','victim','corroborated')],['cosa-nostra'])

# ---------- Giuseppe Calderone
s='wp-giuseppe-calderone'
promote('giuseppe-calderone','Boss of the Catania family; founder of the regional Commission',['cosa-nostra','catania-family'],
 'Grandson of Antonio Saitta, who by his brother Antonino\'s account founded the first Mafia family in Catania. Consigliere under Orazio Nicotra in the early 1960s and boss by the mid-1960s, he worked to build ties between the Sicilian provinces and pushed for the interprovincial Commission formed in 1975. Killed in September 1978 as the Corleonesi rose; Nitto Santapaola, his underboss, took over the family.',
 [fact('1962','Already a man of honour and consigliere of the Catania family under its head, Orazio Nicotra.','corroborated',[ev(s,note='Cites Distefano, Live Sicilia, 28 November 2021.')],approx=True),
  fact('1965','Became head of the Catania family.','corroborated',[ev(s,note='Cites Distefano, Live Sicilia, 28 November 2021.')],approx=True),
  fact('1970-06-17','Stopped by police in Milan in a car with Tommaso Buscetta, Salvatore Greco, Gerlando Alberti and Gaetano Badalamenti; none were arrested.','corroborated',[ev(s,note='Cites Servadio, Mafioso (1976), p. 232.')]),
  fact('1975-02','The interprovincial (regional) Commission was formed at his instigation, and he became its first "secretary".','corroborated',[ev(s,note=NF)]),
  fact('1978-04-08','Sent Salvatore Pillera to help Giuseppe Di Cristina kill Francesco Madonia of Vallelunga.','corroborated',[ev(s,note='Cites Stille, Excellent Cadavers (1995), pp. 107–08.')]),
  fact('1978-09','Killed, on the orders of Salvatore Riina according to the article.','corroborated',[ev(s,note='Cites Stille (1995), pp. 107–08 for the paragraph; the date and the order have no separate footnote.')])],
 ['The Francesco Madonia killed in 1978 is the Vallelunga boss, not the Resuttana boss of the same name; he has no record here yet'],
 conflicts=['Date of death: the English article and Wikidata give 8 September 1978; the Italian article gives 13 September 1978.'],aliases=[{'name':'Pippo','evidence':[ev('wpit-giuseppe-calderone')]}])
r=[x for x in ds.d['relationships'] if x['id']=='boss--giuseppe-calderone--catania-family'][0]
r['start']={'date':'1965','approx':True}; r['evidence']=[ev(s,note='Cites Distefano, Live Sicilia, 28 November 2021.')]+r['evidence']
hr('consigliere','giuseppe-calderone','catania-family','corroborated',[ev(s,note='Cites Distefano, Live Sicilia, 28 November 2021.')],'1962','1965',role='Consigliere under Orazio Nicotra',rank='consigliere',sa=True,ea=True)
hr('deputy','benedetto-santapaola','catania-family','corroborated',[ev(s,note=NF)],end='1978-09',role='Underboss under Giuseppe Calderone',rank='underboss')
rel(ds,F,'sibling','giuseppe-calderone','antonino-calderone','corroborated',[ev(s),ev('wp-antonino-calderone')])
rel(ds,S,'succeeded','giuseppe-calderone','benedetto-santapaola','corroborated',[ev(s,note=NF)],'1978-09',notes='Santapaola took command of the Catania family after Calderone\'s death.')
rel(ds,A,'ally','giuseppe-calderone','salvatore-pillera','corroborated',[ev(s,note='Cites Stille (1995), pp. 107–08.')],'1978')

# ---------- Antonino Calderone
s='wp-antonino-calderone'
promote('antonino-calderone','Underboss of the Catania family; cooperating witness',['cosa-nostra','catania-family'],
 'Younger brother of Giuseppe Calderone and, by his own account, underboss of the Catania family. After his brother\'s murder he fled to Nice, where he was arrested in 1986. From 1987 he talked to Giovanni Falcone for almost a year; his deposition ran to about 1,000 pages and described Cosa Nostra\'s rituals, structure and ties to Catania\'s builders. He wrote the memoir Men of Dishonor with Pino Arlacchi and died abroad, at a secret location, in 2013.',
 [fact('1962','Initiated into the Catania family; he later described the ritual in detail.','testimony',[ev(s,note='Cites Arlacchi, Men of Dishonor (1992), p. 191.')]),
  fact('1983','Left Catania for Nice with his wife and three children.','corroborated',[ev(s,note=NF)]),
  fact('1986-05-09','Arrested in Nice.','corroborated',[ev(s,note=NF)]),
  fact('1987-04-09','Told Giovanni Falcone, in a Marseille prison, that he was a member of the Mafia, and began cooperating.','corroborated',[ev(s,note='Cites Stille, Excellent Cadavers (1995), p. 229; Gazzetta del Sud, 10 January 2013.')]),
  fact('1988-03-10','Falcone issued 160 arrest warrants on the basis of his statements.','corroborated',[ev(s,note=NF)]),
  fact('1992-11','Testified before the parliamentary Antimafia Commission about Catania\'s construction firms and the Mafia.','official',[ev(s,note='Cites his testimony to the Antimafia Commission, November 1992.')]),
  fact('2013-01-10','His death, at a secret location abroad, was reported.','corroborated',[ev(s,note='Cites Gazzetta del Sud and La Repubblica, 10 January 2013.')])],
 ['His underboss post is stated without a footnote and undated','He also testified in the Maxi Trial appeals and the Andreotti trial (no footnote)'],
 conflicts=['The Giuseppe Calderone article names Nitto Santapaola as underboss under Calderone; the Antonino Calderone article names Antonino. Neither gives dates.','Age at death: infobox says 77, text says 78.'])
hr('deputy','antonino-calderone','catania-family','testimony',[ev(s,note=NF)],role='Underboss, by his own account',rank='underboss')
rel(ds,A,'investigated','giovanni-falcone','antonino-calderone','corroborated',[ev(s,note='Cites Stille (1995), p. 229.')],'1987-04-09',notes='Calderone cooperated with Falcone from April 1987.')

# ---------- Vittorio Mangano
s='wp-mangano'
promote('vittorio-mangano','Porta Nuova man of honour; "the stable-keeper of Arcore"',['cosa-nostra','porta-nuova'],
 'Palermo mafioso of the Porta Nuova family who in 1973–75 worked at Silvio Berlusconi\'s villa at Arcore, nominally as stable-keeper. Pentiti later said his Mafia membership was known when he was hired. Paolo Borsellino named him in an interview in May 1992. In July 2000 he was sentenced to life for a double murder and died of cancer in prison days later.',
 [fact('1973','Hired at Villa San Martino, Arcore, Silvio Berlusconi\'s residence, as a stable-keeper.','corroborated',[ev(s,note='Cites BBC News, 8 January 2003.')]),
  fact('1974-12-07','Suspected of involvement in the kidnapping of Luigi D\'Angerio after a dinner at the villa.','alleged',[ev(s,note='Cites La Repubblica, July 2000.')]),
  fact('1975','Left Arcore.','corroborated',[ev(s,note=NF)],approx=True),
  fact('1985','Named as a man of honour of the Porta Nuova family by Tommaso Buscetta and Salvatore Contorno.','testimony',[ev(s,note=NF)],approx=True),
  fact('1992-05-19','Named by Paolo Borsellino in what became his last interview.','corroborated',[ev(s,note=NF)]),
  fact('2000-07-19','Sentenced to life for the January 1995 murders of Giuseppe Pecoraro and Giovambattista Romano.','judicial',[ev(s,note='Cites La Repubblica, "Ergastolo a Vittorio Mangano ex \'stalliere\' di Berlusconi".')],finding='Life imprisonment (first instance; court not named in the source).'),
  fact('2000-07-23','Died of cancer in prison.','corroborated',[ev(s,note='Cites La Repubblica, 23 July 2000.')])],
 ['Statements by Giuffrè and Cancemi on Fininvest payments are testimony and not recorded as fact'],
 conflicts=['The sentence date: the text says 19 July 2000; the cited article is listed as 17 July 2000.'])
hr('member','vittorio-mangano','porta-nuova','testimony',[ev(s,note=NF)],role='Man of honour, per Buscetta and Contorno',rank='member')
rel(ds,A,'associate','vittorio-mangano','stefano-bontade','testimony',[ev(s,note='Cites BBC News, 8 January 2003 (Antonino Giuffrè).')],notes='Giuffrè called him a go-between for Bontade.')

# ---------- Vito Cascio Ferro
s='wp-cascio-ferro'
promote('vito-cascio-ferro','Bisacquino mafioso; suspected of the Petrosino murder',['cosa-nostra'],
 'Mafioso from Bisacquino, later a figure of legend. He spent 1901–04 in New York and New Orleans and was linked to the Morello gang; he returned to Sicily after NYPD Lieutenant Joe Petrosino sought his arrest. He was widely held to be behind Petrosino\'s murder in Palermo in 1909 but was discharged in 1911. Caught in Prefect Mori\'s round-ups, he was sentenced to life in 1930 and died in custody; accounts of how and when differ.',
 [fact('1898','Sentenced to three years for kidnapping the 19-year-old Baroness Clorinda Peritelli di Valpetrosa.','judicial',[ev(s,note='Cites Petacco, Joe Petrosino, pp. 101–103; Critchley, pp. 39–41; La Sicilia, 27 February 2005.')],finding='Three years\' imprisonment (court not named in the source).'),
  fact('1901-09','Arrived in New York.','corroborated',[ev(s,note='Cites Critchley, The Origin of Organized Crime in America, pp. 39–41.')]),
  fact('1902-05-21','Arrested in Hackensack, New Jersey, in a counterfeiting case; he escaped conviction.','corroborated',[ev(s,note='Cites Critchley, pp. 39–41.')]),
  fact('1904-09','Returned to Sicily after Petrosino sought his arrest over the Barrel Murder.','corroborated',[ev(s,note='Cites Critchley, pp. 39–41; NY Press, 19 November 2002.')]),
  fact('1909-03-12','Joe Petrosino was shot dead in Palermo; Cascio Ferro is widely considered the mastermind, though he had an alibi.','alleged',[ev(s,note='Cites Marino, I Padrini; Critchley, pp. 68–69; Dickie, Cosa Nostra, pp. 209–211.')],event='murder-petrosino'),
  fact('1911-07','The Palermo Court of Appeal discharged him, Carlo Costantino and Antonino Passananti in the Petrosino case.','judicial',[ev(s,note='Cites Critchley, pp. 68–69.')],finding='Discharged (Palermo Court of Appeal).',event='murder-petrosino'),
  fact('1926-05','Arrested in Prefect Cesare Mori\'s round-up around Corleone and Bisacquino.','corroborated',[ev(s,note='Cites Dickie, Cosa Nostra, pp. 185–186.')]),
  fact('1930-06-27','Sentenced to life imprisonment.','judicial',[ev(s,note='Cites La Sicilia, 27 February 2005; Petacco, Joe Petrosino, p. 206.')],finding='Life imprisonment (court not named in the source).'),
  fact('2014-06-23','An Italian police wiretap recorded a mafioso naming his relative Paolo Palazzotto as Petrosino\'s killer.','corroborated',[ev(s,note='Cites ANSA, La Repubblica, BBC News and The Guardian, 23 June 2014.')],event='murder-petrosino')],
 ['The claim that he admitted the Petrosino killing is attributed in the article to Petacco but footnoted to Arlacchi; not recorded'],
 conflicts=['Death: accounts range from an Allied bombardment at Pozzuoli (1942–43), to dehydration in summer 1943, to natural causes at Ucciardone in 1945; La Stampa (1973) gives 20 September 1943 on Procida.'])
addpart('murder-petrosino','vito-cascio-ferro','suspected mastermind; discharged 1911','alleged')

# ---------- Angelo La Barbera
s='wp-angelo-la-barbera'
promote('angelo-la-barbera','Co-leader of the Palermo Centro family',['cosa-nostra','palermo-centro-family'],
 'Born in the Partanna-Mondello slums, he and his brother Salvatore rose through the building boom of Salvo Lima\'s Palermo to lead the Palermo Centro family. The murder of Calcedonio Di Pisa in December 1962 set off the First Mafia War against the Grecos: Salvatore vanished and Angelo was shot in Milan in May 1963. Sentenced at the Catanzaro trial in 1968, he was stabbed to death in Perugia prison in 1975.',
 [fact('1955','Vice-boss and de facto head of the Palermo Centro family.','corroborated',[ev(s,note='Paragraph cites Schneider & Schneider, Reversible Destiny (2003), p. 62.')],approx=True),
  fact('1957-10-12','Attended the meetings of American and Sicilian mafiosi in Palermo.','corroborated',[ev(s,note='Cites Servadio (1976), p. 189; Shawcross & Young (1987), p. 44; Sterling (1990), p. 83.')],event='palermo-meetings-1957'),
  fact('1963-05-25','Shot and badly wounded in Milan, then arrested in hospital.','corroborated',[ev(s,note='Cites Shawcross & Young (1987), pp. 61–64; Dickie (2004), pp. 311–13.')],event='first-mafia-war'),
  fact('1968-12','Sentenced to 22 years at the trial of 114 defendants in Catanzaro.','judicial',[ev(s,note='Cites The New York Times, 24 December 1968.')],finding='22 years\' imprisonment, Catanzaro (first instance).'),
  fact('1970-05','Released provisionally pending appeal under a new law.','corroborated',[ev(s,note='Cites The New York Times, 11 June 1970.')]),
  fact('1973','Sentence reduced on appeal to 10 years and 6 months.','judicial',[ev(s,note='Cites La Stampa, 4 April 1975, p. 9.')],finding='10 years 6 months on appeal.',approx=True),
  fact('1975-10-28','Stabbed to death in Perugia prison.','corroborated',[ev(s,note='Cites La Stampa, 29 October 1975.')],event='murder-angelo-la-barbera')],
 ['His ties to Salvo Lima rest on a 1986 newspaper article and Buscetta\'s statements'])
hr('deputy','angelo-la-barbera','palermo-centro-family','corroborated',[ev(s,note='Paragraph cites Schneider & Schneider (2003), p. 62.')],'1955','1963',role='Vice-boss and de facto head',rank='underboss',sa=True)
hr('boss','salvatore-la-barbera','palermo-centro-family','corroborated',[ev(s,note=NF)],'1958','1963-01-17',role='Capomandamento for Borgo Vecchio, Porta Nuova and Palermo Centro',rank='capomandamento',sa=True)
hr('member','salvatore-la-barbera','commission','corroborated',[ev(s,note=NF)],'1958','1963-01-17',role='Member of the first Commission',rank='capomandamento',sa=True)
rel(ds,F,'sibling','salvatore-la-barbera','angelo-la-barbera','corroborated',[ev(s)])
rel(ds,A,'rival','angelo-la-barbera','salvatore-greco-ciaschiteddu','corroborated',[ev(s,note='Cites The New York Times, 17 November 1967.')],'1962-12','1963-06')
rel(ds,A,'associate','tommaso-buscetta','angelo-la-barbera','corroborated',[ev(s,note='Cites Dickie (2004), pp. 314–15.')],notes='Described as La Barbera\'s hitman; Buscetta said he later accepted a contract on him.')
P['salvatore-la-barbera']['role']='Capomandamento of Palermo Centro; first Commission'
addpart('palermo-meetings-1957','angelo-la-barbera','attended','corroborated')
addpart('palermo-meetings-1957','calcedonio-di-pisa','attended','corroborated')

# ---------- Giovanni Bontate
s='wp-giovanni-bontade'
promote('giovanni-bontate','Santa Maria di Gesù mafioso; brother of Stefano Bontade',['cosa-nostra','santa-maria-di-gesu'],
 'Younger brother of Stefano Bontade, trained as a lawyer. After Stefano\'s murder in 1981 some suspected he had sided with the Corleonesi. At the Maxi Trial he spoke for the defendants, and on appeal used the word "we", which prosecutor Pietro Grasso called the first admission by a non-pentito that Cosa Nostra existed. He and his wife, Francesca Citarda, were shot dead at home in September 1988.',
 [fact('1986','At the Maxi Trial, denied Buscetta\'s accusations and tried to clear Cosa Nostra of the murder of 11-year-old Claudio Domino.','corroborated',[ev(s,note=NF)],event='maxi-trial-opens',approx=True),
  fact('1988-09-28','Shot dead at home in Palermo with his wife, Francesca Citarda.','corroborated',[ev(s,note='Cites UPI, 28 September 1988.')],event='murder-giovanni-bontate')],
 ['His Maxi Trial sentence is not given in the article'],
 conflicts=['The killer: the English article names his lieutenant Pietro Aglieri, without a footnote.'])
hr('member','giovanni-bontate','santa-maria-di-gesu','corroborated',[ev(s,note='Cites UPI, 28 September 1988.')],end='1988-09-28',role='Member',rank='member')
rel(ds,F,'sibling','stefano-bontade','giovanni-bontate','corroborated',[ev(s)])
addpart('maxi-trial-opens','giovanni-bontate','defendant','corroborated')

# ---------- Calcedonio Di Pisa
s='wp-di-pisa'
promote('calcedonio-di-pisa','Boss of the Noce family; member of the first Commission',['cosa-nostra','commission','noce-family'],
 'Head of the Noce family in Palermo and a member of the first Commission. He took part in the 1957 Palermo meetings with American mafiosi. Suspected of cheating on a heroin shipment co-financed by the La Barberas, he was cleared by most of the Commission but shot dead on 26 December 1962, setting off the First Mafia War. Buscetta later said Michele Cavataio had killed him to set the families against each other.',
 [fact('1957-10-12','Attended the Palermo meetings of American and Sicilian mafiosi.','corroborated',[ev(s,note='Cites Servadio (1976), p. 189; Sterling (1990), p. 83.')],event='palermo-meetings-1957'),
  fact('1962','Summoned before the Commission over an underweight heroin shipment; most members believed him innocent.','corroborated',[ev(s,note='Cites Shawcross & Young (1987), pp. 57, 62.')],approx=True),
  fact('1962-12-26','Shot dead in Piazza Principe di Camporeale.','corroborated',[ev(s,note='Cites Lewis, pp. 217–219; Shawcross & Young, p. 62; Dickie, p. 311.')],event='murder-di-pisa')],
 [])
rel(ds,A,'rival','michele-cavataio','calcedonio-di-pisa','testimony',[ev(s,note='Cites Stille (1995), p. 103.')],end='1962-12-26',notes='Buscetta said Cavataio killed him.')

# ---------- Mariano Agate
s='wp-agate'
promote('mariano-agate','Boss of Mazara del Vallo',['cosa-nostra','mazara-family','corleonesi'],
 'Head of the Mazara del Vallo family from the 1970s and of the surrounding mandamento, he backed the Corleonesi in the Second Mafia War and became Riina\'s key ally in Trapani province. He received life sentences, including for the 1992 bombings that killed Falcone and Borsellino. From prison he was accused of directing a cocaine ring with \'Ndrangheta clans through his son. He died at home under house arrest in 2013.',
 [fact('1975','Became boss of the Mazara del Vallo family, replacing Mariano Licari.','corroborated',[ev(s,note=NF)],approx=True),
  fact('1982','Arrested for heroin trafficking.','corroborated',[ev(s,note=NF)]),
  fact('1992','Arrested again, a year after his release.','corroborated',[ev(s,note=NF)]),
  fact('2006-04-21','Among thirteen defendants sentenced to life for the 1992 bombings.','judicial',[ev(s,note='Cites La Sicilia, "Stragi del \'92, tredici ergastoli", 21 April 2006.')],finding='Life imprisonment (1992 bombings; court not named in the source).',event='capaci-bombing'),
  fact('2003-06','Accused, while held under 41-bis, of running an international cocaine ring with \'Ndrangheta clans through his son Epifanio.','alleged',[ev(s,note='Cites Il Messaggero, 1 June 2003.')]),
  fact('2013-04-03','Died at home in Mazara del Vallo; a public funeral was banned.','corroborated',[ev(s,note='Cites Corriere del Mezzogiorno, 4 April 2013.')])],
 ['His Commission seat and 1985 life sentence (Ciaccio Montalto, Lipari) are not footnoted in the article'])
hr('boss','mariano-agate','mazara-family','corroborated',[ev(s,note=NF)],'1975','2013-04-03',role='Boss; head of the Mazara mandamento',rank='capomandamento',sa=True)
rel(ds,A,'ally','mariano-agate','salvatore-riina','corroborated',[ev(s,note=NF)],'1981',sa=True)
addpart('capaci-bombing','mariano-agate','sentenced to life','judicial','La Sicilia, 21 April 2006.')

# ---------- Salvatore Biondino
s='wp-biondino'
promote('salvatore-biondino','Capomandamento of San Lorenzo; Riina\'s driver',['cosa-nostra','san-lorenzo-family','corleonesi'],
 'San Lorenzo mafioso with no criminal record who replaced Giuseppe Giacomo Gambino at the head of the mandamento. He was driving Totò Riina when both were arrested on 15 January 1993. Courts found he helped organise the Capaci and Via D\'Amelio bombings and the failed 1989 Addaura attack on Falcone; he is serving life under 41-bis.',
 [fact('1992-07-19','Procured and tested the remote detonator for the Via D\'Amelio bomb and helped track Borsellino\'s car that morning, according to the Cassation ruling.','judicial',[ev(s,note='Cites the Borsellino-bis Cassation ruling (2003).')],finding='Life imprisonment (Via D\'Amelio).',event='via-damelio-bombing'),
  fact('1992-05-23','Organised the killing of Giovanni Falcone.','judicial',[ev(s,note='Cites Fondazione Falcone, "Le condanne all\'ergastolo"; Vecchio (2012), p. 30.')],finding='Life imprisonment (Capaci).',event='capaci-bombing'),
  fact('1993-01-15','Arrested with Totò Riina, whom he was driving, by the Carabinieri ROS.','corroborated',[ev(s,note='Cites Vecchio (2012), p. 30; ANSA, 17 November 2017.')],event='arrest-riina'),
  fact('2004-05-20','Final conviction for ordering the murder of Emanuele Piazza.','judicial',[ev(s,note=NF)],finding='Final conviction (sentence not given).')],
 ['He also received life for the murder of Salvo Lima and 26 years for the Addaura attack (Vecchio 2012; Cassation ruling)'])
P['salvatore-biondino']['facts'].append(fact('1992-03-12','Sentenced to life for the murder of Salvo Lima.','judicial',[ev(s,note='Cites Vecchio (2012), p. 30.')],finding='Life imprisonment (Lima murder).',event='murder-lima'))
hr('boss','salvatore-biondino','san-lorenzo-family','official',[ev(s,note='Cites the Cassation ruling on the Addaura attack.')],end='1993-01-15',role='Capomandamento, replacing Giuseppe Giacomo Gambino',rank='capomandamento')
hr('boss','giuseppe-giacomo-gambino','san-lorenzo-family','official',[ev(s,note='Cites the Cassation ruling on the Addaura attack.')],role='Capomandamento',rank='capomandamento')
rel(ds,S,'succeeded','giuseppe-giacomo-gambino','salvatore-biondino','official',[ev(s,note='Cites the Cassation ruling on the Addaura attack.')],notes='Biondino replaced Gambino at the head of the San Lorenzo mandamento.')
rel(ds,A,'associate','salvatore-biondino','salvatore-riina','corroborated',[ev(s,note='Cites Vecchio (2012), p. 30.')],end='1993-01-15',notes='Was driving Riina when both were arrested.')
addpart('arrest-riina','salvatore-biondino','arrested with Riina','corroborated')
addpart('capaci-bombing','salvatore-biondino','convicted','judicial','Life sentence.')
addpart('via-damelio-bombing','salvatore-biondino','convicted','judicial','Life sentence (Borsellino-bis).')
addpart('murder-lima','salvatore-biondino','convicted','judicial','Life sentence.')

# ---------- Procopio Di Maggio
s='wp-procopio-di-maggio'
promote('procopio-di-maggio','Capomandamento of Cinisi',['cosa-nostra','cinisi'],
 'Head of the Cinisi mandamento after Gaetano Badalamenti was expelled from Cosa Nostra. He survived attacks in 1983 and 1986 and died in Cinisi in 2016, aged 100; obituaries called him the world\'s longest-lived mafioso and the last surviving member of the Commission.',
 [fact('1981','Became head of the Cinisi mandamento after Gaetano Badalamenti\'s expulsion.','corroborated',[ev(s,note=NF)]),
  fact('1983','Survived an attack.','corroborated',[ev(s,note=NF)]),
  fact('1986','Survived another attack.','corroborated',[ev(s,note=NF)]),
  fact('2016-06-02','Died in Cinisi, aged 100.','corroborated',[ev(s,note='Cites PalermoToday, MeridioNews, Lettera43 and BlogSicilia obituaries.')])],
 ['No arrests or convictions are given in the article'])
rel(ds,S,'succeeded','gaetano-badalamenti','procopio-di-maggio','corroborated',[ev(s,note=NF)],'1981',notes='Took over Cinisi after Badalamenti\'s expulsion.')
ds.save()
print('ok')
