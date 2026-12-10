import sys,json; sys.path.insert(0,'/home/user/omerta/scripts/cards')
from lib import *
ds=DS()
P={p['id']:p for p in ds.d['people']}
H,A,F,S='hierarchy','association','family','succession'
NF='No footnote in the article.'
def src(sid,title,page,lang='en'): wp(ds,sid,title,f'https://{lang}.wikipedia.org/wiki/{page}',lang)
for sid,t,pg in [('wp-boris-giuliano','Boris Giuliano','Boris_Giuliano'),('wp-livatino','Rosario Livatino','Rosario_Livatino'),('wp-notarbartolo','Emanuele Notarbartolo','Emanuele_Notarbartolo'),
  ('wp-petrosino','Joseph Petrosino','Joseph_Petrosino'),('wp-de-mauro','Mauro De Mauro','Mauro_De_Mauro'),('wp-fava','Giuseppe Fava','Giuseppe_Fava'),('wp-scaglione','Pietro Scaglione','Pietro_Scaglione'),
  ('wp-di-cristina','Giuseppe Di Cristina','Giuseppe_Di_Cristina'),('wp-cancemi','Salvatore Cancemi','Salvatore_Cancemi'),('wp-atria','Rita Atria','Rita_Atria')]: src(sid,t,pg)
def promote(pid,role,orgs,summary,aliases,facts,gaps,conflicts=None,category=None):
    p=P[pid]; p.update(role=role,orgs=orgs,summary=summary,aliases=aliases,facts=facts,research={'status':'tertiary-index','gaps':gaps})
    if category: p['category']=category
    if conflicts is not None: p['conflicts']=conflicts
al=lambda n,s: {'name':n,'evidence':[ev(s)]}
def addpart(eid,pid,role,cls,note=None):
    e=[x for x in ds.d['events'] if x['id']==eid][0]
    e['participants']=[x for x in e['participants'] if x['person']!=pid]+[part(pid,role,cls,note)]

# Boris Giuliano
s='wp-boris-giuliano'
event(ds,'murder-boris-giuliano','Murder of Boris Giuliano','1979-07-21','palermo','murder',
 'Boris Giuliano, head of the Palermo Flying Squad, was shot dead early in the morning at the Lux Bar while drinking a cappuccino. He had been investigating heroin trafficking and money flowing through Michele Sindona\'s banks.',
 'judicial',[ev(s,note='Cites Sterling, Octopus (1990); The Independent, 26 June 1995; Corriere della Sera, 1 March 1997.')],
 [part('boris-giuliano','victim','corroborated'),part('leoluca-bagarella','gunman','judicial','Life sentence, reported 1 March 1997.')]+
 [part(x,'Commission member; reported life sentence','alleged','The article\'s footnote for this is a 1995 report on the dalla Chiesa case; to be checked against the judgment.') for x in ['salvatore-riina','bernardo-provenzano','michele-greco','francesco-madonia','giuseppe-calo','bernardo-brusca','nene-geraci']],
 ['cosa-nostra','corleonesi'],finding='Leoluca Bagarella sentenced to life for the killing (Corriere della Sera, 1 March 1997). The court is not named in the source.')
promote('boris-giuliano','Head of the Palermo Flying Squad',[],
 'Police investigator who joined the Palermo Flying Squad in 1963 and led it from 1976. He worked on the disappearance of Mauro De Mauro, on heroin trafficking, and with Giorgio Ambrosoli on money flowing through Michele Sindona\'s banks. Shortly before his death he found a hideout of Leoluca Bagarella. He was shot dead in a Palermo bar in July 1979; Bagarella was later sentenced to life for the killing.',
 [],
 [fact('1963','Assigned at his own request to the Palermo Flying Squad, during the First Mafia War.','corroborated',[ev(s,note='Cites Antimafia Duemila no. 18, 2001–02.')]),
  fact('1970-09','Took part in the investigation into the disappearance of journalist Mauro De Mauro.','corroborated',[ev(s,note='Cites La Repubblica, 18 June 2005.')],event='disappearance-de-mauro'),
  fact('1976','Became head of the Palermo Flying Squad.','official',[ev(s,note='Cites La Sicilia, 21 July 2013.')]),
  fact('1979','Found a suitcase at Punta Raisi airport holding $500,000, which opened an investigation into heroin money; coordinated with Giorgio Ambrosoli, liquidator of Sindona\'s banks.','corroborated',[ev(s,note='Cites Sterling, Octopus (1990), pp. 215–16; Chicago Tribune, 20 December 1987; Time, 7 April 1980.')],approx=True),
  fact('1979','Found a hideout of Leoluca Bagarella containing weapons, four kilograms of heroin and false documents; Bagarella escaped.','corroborated',[ev(s,note='Cites Antimafia Duemila no. 14, 2001.')],approx=True),
  fact('1979-07-21','Shot dead at the Lux Bar in Palermo.','corroborated',[ev(s,note='Cites Sterling (1990); The Independent, 26 June 1995.')],event='murder-boris-giuliano')],
 ['The judgments on his murder have not been read directly','The life sentences for Commission members rest on a footnote about another case'])
rel(ds,A,'colleague','boris-giuliano','giorgio-ambrosoli','corroborated',[ev(s,note='Cites Time, 7 April 1980.')],'1979',notes='Coordinated the investigation into Sindona\'s banks.',sa=True)
rel(ds,A,'investigated','boris-giuliano','leoluca-bagarella','corroborated',[ev(s)],'1979',sa=True,notes='Found Bagarella\'s hideout shortly before his own murder.')

# Mauro De Mauro
s='wp-de-mauro'
event(ds,'disappearance-de-mauro','Disappearance of Mauro De Mauro','1970-09-16','palermo','kidnapping',
 'Journalist Mauro De Mauro of L\'Ora was kidnapped outside his home in Via delle Magnolie, Palermo, and never found. He had been researching the death of ENI president Enrico Mattei. Totò Riina, the last defendant, was acquitted in 2011; the appeal court in 2014 attributed the killing to Stefano Bontade\'s group.',
 'judicial',[ev(s,note='Cites The New York Times, 22 September 1970; La Repubblica, 10 June 2011; Gazzetta del Mezzogiorno, 27 January 2014; La Repubblica, 4 February 2016.')],
 [part('mauro-de-mauro','victim','corroborated'),part('salvatore-riina','defendant, acquitted','judicial','Acquitted 10 June 2011; confirmed on appeal 2014 and by the Court of Cassation 2015.'),
  part('stefano-bontade','his group held responsible by the appeal court','judicial','Palermo Court of Appeal, 27 January 2014.'),part('boris-giuliano','investigator','corroborated'),part('pietro-scaglione','chief prosecutor; reportedly the last person to see him','corroborated')],
 ['cosa-nostra'],finding='Palermo court, 10 June 2011: Riina acquitted for insufficient evidence. Court of Appeal, 27 January 2014: acquittal confirmed; killing attributed to Bontade\'s group. Court of Cassation, June 2015: acquittal final.')
promote('mauro-de-mauro','Journalist, L\'Ora',[],
 'Journalist with a Fascist past who rebuilt his career in Palermo and joined L\'Ora in 1959. In 1962 he published Melchiorre Allegra\'s 1937 testimony and a detailed map of the Mafia. In September 1970, while researching the death of Enrico Mattei, he was kidnapped outside his home and never seen again. The courts acquitted Totò Riina and attributed the killing to Stefano Bontade\'s group; the motive remains debated.',
 [],
 [fact('1948','Absolved by a court of the accusation of taking part in the Fosse Ardeatine massacre.','judicial',[ev(s,note='Cites Romano (2008).')],finding='Absolved.'),
  fact('1959','Joined the Palermo daily L\'Ora.','corroborated',[ev(s,note='Cites The Independent on Sunday, 19 June 2005.')]),
  fact('1962-01','Published in L\'Ora the 1937 testimony of Melchiorre Allegra about the Mafia.','corroborated',[ev(s,note='Cites La Repubblica, 20 February 2009.')]),
  fact('1970-09-16','Kidnapped outside his home in Palermo; never found.','corroborated',[ev(s,note='Cites The New York Times, 22 September 1970.')],event='disappearance-de-mauro'),
  fact('1994-05','Tommaso Buscetta said the Mafia killed De Mauro because he was investigating Mattei\'s death, and that Stefano Bontade organised the kidnapping.','testimony',[ev(s,note='Cites La Repubblica, 23 May 1994.')]),
  fact('2001-01-26','Francesco Di Carlo said De Mauro was killed because he had learned of the Borghese coup plans; the inquiry was reopened.','testimony',[ev(s,note='Cites La Repubblica, 26 January 2001; Corriere della Sera, 27 January 2001.')]),
  fact('2015-06','The Court of Cassation made Riina\'s acquittal final, holding that what De Mauro knew about Mattei was the most likely motive.','judicial',[ev(s,note='Cites La Repubblica, 4 February 2016.')],finding='Riina acquitted; motive most likely linked to Mattei.')],
 ['His body has never been found','The motive is still debated'],
 conflicts=['The Giuseppe Di Cristina article gives 17 September 1970 for the disappearance; the De Mauro article gives the evening of 16 September.'])

# Pietro Scaglione
s='wp-scaglione'
event(ds,'murder-scaglione','Murder of Pietro Scaglione','1971-05-05','palermo','murder',
 'Palermo\'s Chief Prosecutor Pietro Scaglione and his driver Antonino Lo Russo were shot dead after his daily visit to his wife\'s grave at the Cappuccini cemetery: the first murder of an Italian magistrate by the Mafia since the war. No one has been convicted.',
 'corroborated',[ev(s,note='Cites Servadio, Mafioso (1976), p. 230; The New York Times, 15 May 1973; La Sicilia, 23 July 2006.')],
 [part('pietro-scaglione','victim','corroborated'),part('luciano-leggio','suspect; tried twice and acquitted','alleged','Buscetta said Leggio killed Scaglione with Riina\'s help.'),part('salvatore-riina','suspect; not brought to trial','alleged')],
 ['cosa-nostra'],notes='In January 1991 prosecutors decided not to bring suspects including Fidanzati, Alberti, Riina, Leggio and Calò to court for lack of proof.')
promote('pietro-scaglione','Chief Prosecutor of Palermo',[],
 'Magistrate who became Chief Prosecutor of Palermo in 1962 and, with Cesare Terranova, led the crackdown after the First Mafia War. He was shot dead with his driver in May 1971, the first magistrate killed by the Mafia since the war. Luciano Leggio was tried twice and acquitted; no one has been convicted. Some observers suspected him over the De Mauro case, but recent research describes him as an honest judge.',
 [],
 [fact('1962-04','Became Chief Prosecutor of Palermo.','official',[ev(s,note='Cites La Sicilia, 23 July 2006.')]),
  fact('1970-09','Reportedly the last person to see Mauro De Mauro before his disappearance.','corroborated',[ev(s,note='Cites La Sicilia, 23 July 2006.')],event='disappearance-de-mauro'),
  fact('1971-05-05','Shot dead with his driver Antonino Lo Russo in Palermo.','corroborated',[ev(s,note='Cites Servadio (1976), p. 230.')],event='murder-scaglione'),
  fact('1991-01','Prosecutors decided not to bring the suspects in his murder to court for lack of proof.','official',[ev(s,note='Cites La Sicilia, 23 July 2006.')])],
 ['No one has been convicted of his murder'])
rel(ds,A,'colleague','pietro-scaglione','cesare-terranova','corroborated',[ev(s,note=NF)],'1963',sa=True,notes='Together led the repression of the Mafia after the First Mafia War.')

# Notarbartolo
s='wp-notarbartolo'
event(ds,'murder-notarbartolo','Murder of Emanuele Notarbartolo','1893-02-01','termini-imerese','murder',
 'Emanuele Notarbartolo, former mayor of Palermo and director-general of the Banco di Sicilia, was stabbed 27 times on the train between Termini Imerese and Trabia. The politician Raffaele Palizzolo was tried as the instigator: convicted in 1902, the verdict was annulled, and he was acquitted in Florence in 1904.',
 'judicial',[ev(s,note='Cites Dickie, Cosa Nostra (2004), p. 112; storiamediterranea.it on the Palizzolo trial.')],
 [part('emanuele-notarbartolo','victim','corroborated')],['cosa-nostra'],
 finding='1902: Raffaele Palizzolo found guilty and given 30 years; annulled by the Court of Cassation. July 1904: acquitted in Florence for insufficient evidence.')
promote('emanuele-notarbartolo','Banker; former mayor of Palermo',[],
 'Palermo aristocrat, mayor of Palermo and director-general of the Banco di Sicilia, whose integrity at the bank made him enemies. In February 1893 he was stabbed to death on a train, the first "illustrious victim" of the Mafia. The politician Raffaele Palizzolo was tried as the instigator, convicted in 1902, and finally acquitted in 1904.',
 [],
 [fact('1873','Mayor of Palermo until 1876.','official',[ev('wpit-emanuele-notarbartolo')]),
  fact('1893-02-01','Stabbed 27 times on the train between Termini Imerese and Trabia by Matteo Filippello and Giuseppe Fontana.','corroborated',[ev(s,note=NF)],event='murder-notarbartolo'),
  fact('1904-07','The Florence court acquitted Raffaele Palizzolo, the alleged instigator, for insufficient evidence.','judicial',[ev(s,note='Cites storiamediterranea.it.')],finding='Acquitted for insufficient evidence.',event='murder-notarbartolo')],
 ['The trial records have not been read directly'],
 conflicts=['Wikidata gives Trabia as his place of death; the Wikipedia articles give Termini Imerese.'])

# Petrosino
s='wp-petrosino'
event(ds,'murder-petrosino','Murder of Joe Petrosino','1909-03-12','palermo','murder',
 'New York police lieutenant Joe Petrosino, on a secret mission to gather evidence for deporting Italian criminals, was shot dead in Piazza Marina, Palermo, while waiting for an informant. No one was convicted. Vito Cascio Ferro was arrested and released on an alibi.',
 'corroborated',[ev(s,note='Cites The New York Times, 14 March 1909 and 13 May 1909; Purcell (2000); Dash, The First Family (2009).')],
 [part('joe-petrosino','victim','corroborated'),part('vito-cascio-ferro','suspect; arrested and released','alleged')],['cosa-nostra'],
 notes='Historian Mike Dash names Carlo Costantino and Antonio Passananti as the likely gunmen. In 2014 a descendant of Paolo Palazzotto was overheard claiming Palazzotto did it for Cascio Ferro.')
promote('joe-petrosino','NYPD lieutenant; head of the Italian Squad',[],
 'Italian-born New York detective who joined the NYPD in 1883 and led its Italian Squad against the Black Hand. In 1903 he arrested Vito Cascio Ferro, who was acquitted. In 1909 he travelled secretly to Sicily to gather evidence for deportations and was shot dead in Palermo\'s Piazza Marina. No one was ever convicted.',
 [],
 [fact('1883-10-19','Joined the New York Police Department.','official',[ev(s,note='Cites Jackson, Encyclopedia of New York City (1995).')]),
  fact('1903','Arrested Vito Cascio Ferro on suspicion of murder; Cascio Ferro was acquitted.','corroborated',[ev(s,note=NF)]),
  fact('1908-12','Promoted to lieutenant and put in charge of the Italian Squad.','official',[ev(s,note='Cites Jackson (1995).')]),
  fact('1909-03-12','Shot dead in Piazza Marina, Palermo.','corroborated',[ev(s,note='Cites The New York Times, 14 March 1909.')],event='murder-petrosino'),
  fact('1909-04-12','Funeral at St Patrick\'s Cathedral, New York, attended by more than 200,000 people.','corroborated',[ev(s)])],
 ['No trial for his murder reached a verdict'])
rel(ds,A,'investigated','joe-petrosino','vito-cascio-ferro','corroborated',[ev(s,note=NF)],'1903',notes='Arrested him on suspicion of murder in New York; Cascio Ferro was acquitted.')

# Livatino
s='wp-livatino'
event(ds,'murder-livatino','Murder of Rosario Livatino','1990-09-21','agrigento','murder',
 'Judge Rosario Livatino was killed on the SS 640 road while driving to court in Agrigento without an escort, by four gunmen paid by the Stidda of Agrigento. He was beatified in 2021.',
 'corroborated',[ev(s,note='Cites Antimafiaduemila.com.')],[part('rosario-livatino','victim','corroborated')],[],
 notes='The source does not name the court or year of the killers\' convictions. One of them, Gaetano Puzzangaro, was interviewed in prison in 2017.')
promote('rosario-livatino','Magistrate, Agrigento',[],
 'Magistrate from Canicattì who served as a prosecutor at Agrigento from 1979 and as a judge from 1989. He was killed in September 1990 by gunmen of the Stidda while driving to court without an escort. In 2021 the Catholic Church beatified him as a martyr, the first magistrate declared "Blessed".',
 [],
 [fact('1979','Became deputy prosecutor at Agrigento, a post he held until 1989.','official',[ev(s,note=NF)]),
  fact('1989','Became an assistant judge (giudice a latere).','official',[ev(s,note=NF)]),
  fact('1990-09-21','Killed on the SS 640 by four gunmen paid by the Stidda of Agrigento.','corroborated',[ev(s,note='Cites Antimafiaduemila.com.')],event='murder-livatino'),
  fact('2021-05-09','Beatified in Agrigento Cathedral, after Pope Francis approved the decree of martyrdom in December 2020.','official',[ev(s,note='Cites The Guardian, 22 December 2020; Corriere della Sera, 8 May 2021.')])],
 ['The judgments on his murder have not been read directly'],
 conflicts=['Wikidata gives Agrigento as place of death; the Italian article says he was killed near Favara, on the road to Agrigento.'])

# Giuseppe Fava
s='wp-fava'
event(ds,'murder-fava','Murder of Giuseppe Fava','1984-01-05','catania','murder',
 'Writer and journalist Giuseppe "Pippo" Fava, founder of I Siciliani, was shot dead in Catania while waiting to collect his granddaughter from a theatre rehearsal. Nitto Santapaola and Aldo Ercolano were convicted of ordering the killing.',
 'judicial',[ev(s,note='Cites Associated Press, 7 January 1984; BBC News, 19 July 1998; Antimafia Duemila, 5 January 2009.')],
 [part('giuseppe-fava','victim','corroborated'),part('benedetto-santapaola','ordered the killing','judicial','Life sentence 1998; confirmed 2001 and 2003.'),part('aldo-ercolano','ordered the killing','judicial','Life sentence 1998; confirmed 2001 and 2003.')],
 ['cosa-nostra','catania-family'],finding='1998: Santapaola and Ercolano convicted. 2001: Catania Court of Appeal confirmed the sentences of Santapaola, Ercolano and the confessed killer Maurizio Avola, and acquitted three others. 2003: confirmed by the Supreme Court.')
promote('giuseppe-fava','Writer and journalist; founder of I Siciliani',[],
 'Writer, playwright and journalist from Palazzolo Acreide. In January 1983 he launched the monthly I Siciliani in Catania with an exposé of the city\'s "four horsemen of the Mafia apocalypse", four powerful businessmen. He was shot dead in January 1984. Santapaola\'s nephew Maurizio Avola confessed to the killing in 1994, and Nitto Santapaola and Aldo Ercolano were convicted of ordering it.',
 [],
 [fact('1980','Became editor-in-chief of Il Giornale del Sud in Catania.','corroborated',[ev(s,note=NF)]),
  fact('1983-01','Founded I Siciliani; its first issue carried "I quattro cavalieri dell\'apocalisse mafiosa".','corroborated',[ev(s,note='Cites I Siciliani, January 1983.')]),
  fact('1983-12-28','In his last interview, with Enzo Biagi, said the Mafiosi were in Parliament.','corroborated',[ev(s,note='Cites the Biagi interview, 28 December 1983.')]),
  fact('1984-01-05','Shot dead in Catania.','corroborated',[ev(s,note='Cites Associated Press, 7 January 1984.')],event='murder-fava'),
  fact('1998','Nitto Santapaola and Aldo Ercolano were convicted of ordering his murder; confirmed by the Supreme Court in 2003.','judicial',[ev(s,note='Cites BBC News, 19 July 1998; Antimafia Duemila, 5 January 2009.')],finding='Life sentences for Santapaola and Ercolano.',event='murder-fava')],
 ['The judgments on his murder have not been read directly'],
 conflicts=['The article gives the confessed killer Maurizio Avola both a sentence of six years and six months and a confirmed life sentence.'])

# Giuseppe Di Cristina
s='wp-di-cristina'
event(ds,'murder-di-cristina','Murder of Giuseppe Di Cristina','1978-05-30','palermo','murder',
 'Giuseppe Di Cristina, boss of Riesi, was shot dead at a bus stop in Palermo, weeks after secretly describing the Corleonesi to the Carabinieri. The killing, in Salvatore Inzerillo\'s territory, is attributed to the Corleonesi.',
 'corroborated',[ev(s,note='Cites Stille, Excellent Cadavers (1995).')],[part('giuseppe-di-cristina','victim','corroborated')],['cosa-nostra','corleonesi'],
 notes='The article says Antonio "Nino" Marchese received a life sentence for the murder, without a footnote.')
promote('giuseppe-di-cristina','Boss of Riesi; head of Cosa Nostra in Caltanissetta province',['cosa-nostra'],
 'Boss of Riesi from a Mafia dynasty, known as "the tiger". He became head of Cosa Nostra in Caltanissetta province in 1975 and clashed with the Corleonesi. In April 1978, after surviving an attack, he secretly told a Carabinieri officer about the Corleonesi\'s death squad and the rise of Riina and Provenzano. He was shot dead in Palermo the following month.',
 [al('la tigre','wpit-giuseppe-di-cristina')],
 [fact('1963','Sent into internal exile in Turin after the Ciaculli massacre.','official',[ev(s,note=NF)]),
  fact('1969-12-10','One of his trusted men, Damiano Caruso, is alleged to have been among the killers of Michele Cavataio on Viale Lazio.','alleged',[ev(s,note='Cites Stille (1995), pp. 103–04.')],event='viale-lazio'),
  fact('1970','Allegedly visited Prince Junio Valerio Borghese in Rome with Giuseppe Calderone about support for a coup.','alleged',[ev(s,note='Cites Stille (1995), pp. 151–53; La Repubblica, 26 January 2001.')]),
  fact('1974-07','Acquitted for lack of evidence at the second Trial of the 114.','judicial',[ev(s,note=NF)],finding='Acquitted for lack of evidence.'),
  fact('1975','Became head of Cosa Nostra in the province of Caltanissetta and a member of the Interprovincial Commission.','corroborated',[ev(s,note=NF)]),
  fact('1977-11-21','Survived a shooting in which two of his men were killed; the attack is attributed to the Corleonesi.','alleged',[ev(s,note=NF)]),
  fact('1978-03-16','Killed Francesco Madonia, boss of Vallelunga, together with Salvatore Pillera.','alleged',[ev(s,note='Cites Tescaroli (2003), p. 115.')]),
  fact('1978-04-16','Met a Carabinieri officer and described the Corleonesi\'s secret death squad of fourteen men and the growing power of Riina and Provenzano.','testimony',[ev(s,note='Cites Stille (1995), p. 107.')]),
  fact('1978-05-30','Shot dead at a bus stop in Palermo.','corroborated',[ev(s,note=NF)],event='murder-di-cristina')],
 ['The judgment against his killer has not been read directly'],
 conflicts=['The Francesco Madonia he is said to have killed in 1978 is the Vallelunga boss, not the Palermo boss of the same name who has a card in this archive.'])
rel(ds,F,'parent','francesco-di-cristina','giuseppe-di-cristina','corroborated',[ev(s)])
rel(ds,A,'associate','giuseppe-di-cristina','damiano-caruso','alleged',[ev(s,note='Cites Stille (1995).')],notes='Caruso is described as one of his trusted men.')
rel(ds,A,'ally','giuseppe-di-cristina','giuseppe-calderone','corroborated',[ev(s,note=NF)],notes='Calderone was best man at his wedding.')
rel(ds,A,'rival','giuseppe-di-cristina','corleonesi','corroborated',[ev(s)],'1977')
rel(ds,A,'associate','giuseppe-di-cristina','salvatore-pillera','alleged',[ev(s,note='Cites Tescaroli (2003).')],'1978-03-16')
addpart('viale-lazio','damiano-caruso','alleged gunman','alleged')

# Salvatore Cancemi
s='wp-cancemi'
promote('salvatore-cancemi','Porta Nuova boss; first Commission member to surrender',['cosa-nostra','porta-nuova','commission'],
 'Porta Nuova mafioso who replaced Giuseppe Calò on the Commission in 1985. He was involved in the 1992 attacks on Falcone and Borsellino, acting as a lookout at Capaci. On 22 July 1993 he walked into a Carabinieri station and surrendered, becoming a cooperating witness. He confessed to strangling two of Tommaso Buscetta\'s sons. His allegations about Berlusconi and Dell\'Utri were investigated and closed without charges.',
 [],
 [fact('1976','Initiated into the Porta Nuova family; his sponsor was Vittorio Mangano.','testimony',[ev(s,note=NF)]),
  fact('1982','Strangled two of Tommaso Buscetta\'s sons on Riina\'s orders, by his own confession in 1993.','testimony',[ev(s,note=NF)],event='disappearance-buscetta-sons'),
  fact('1985','Replaced Giuseppe Calò on the Commission and became head of the Porta Nuova mandamento.','corroborated',[ev(s,note=NF)]),
  fact('1992-05-23','Acted as a lookout for the Capaci bomb team.','corroborated',[ev(s,note='Cites Dickie (2004), pp. 416–17; Stille (1995), pp. 404–05.')],event='capaci-bombing'),
  fact('1993-07-22','Surrendered at the Carabinieri station on Piazza Verdi, Palermo, and gave up assets estimated at £33 million.','corroborated',[ev(s,note='Cites Dickie (2004), pp. 416–17.')]),
  fact('1996','Told prosecutors that Berlusconi and Dell\'Utri had been in direct contact with Riina; the investigation was closed without charges in 2002.','testimony',[ev(s,note='Cites The Economist, 26 April 2001; La Repubblica, 5 April 2002.')]),
  fact('1997-09-27','Received 21 years in prison.','judicial',[ev(s,note='Cites La Repubblica, 27 September 1997. The offences are not specified.')],finding='21 years.'),
  fact('2011-01-14','Died of a stroke in a safe house.','corroborated',[ev(s,note='Cites La Repubblica, 27 January 2011.')])],
 ['The source does not say which case the 1997 sentence was for'])
rel(ds,H,'boss','salvatore-cancemi','porta-nuova','corroborated',[ev(s,note=NF)],'1985','1993-07-22')
rel(ds,S,'succeeded','giuseppe-calo','salvatore-cancemi','corroborated',[ev(s,note=NF)],'1985',notes='Replaced Calò on the Commission.')
rel(ds,A,'associate','vittorio-mangano','salvatore-cancemi','testimony',[ev(s)],'1976',notes='Mangano was his sponsor at initiation.')
rel(ds,A,'betrayal','salvatore-cancemi','salvatore-riina','corroborated',[ev(s)],'1993-07-22')
addpart('capaci-bombing','salvatore-cancemi','lookout','corroborated')
addpart('disappearance-buscetta-sons','salvatore-cancemi','killer (own confession)','testimony')

# Rita Atria
s='wp-atria'
promote('rita-atria','Witness of justice, Partanna',[],
 'Daughter of a Partanna mafioso shot dead in 1985. After her brother Nicola was killed in 1991 and his widow Piera Aiello began cooperating, Rita, then 17, gave testimony to Paolo Borsellino naming bosses and the killers of her father and brother. Disowned by her mother and moved to a safe house in Rome, she took her own life a week after Borsellino was killed.',
 [],
 [fact('1985','Her father Vito, a shepherd, was shot dead by a hitman from a rival Mafia family.','corroborated',[ev(s,note='Cites The Independent, 21 September 1992.')]),
  fact('1991-06','Her brother Nicola was killed by the Mafia.','corroborated',[ev(s,note=NF)]),
  fact('1991-11','Decided, aged 17, to testify, following her sister-in-law Piera Aiello; gave her testimony to Paolo Borsellino.','corroborated',[ev(s,note='Cites the Associazione antimafia Rita Atria; The Independent, 21 September 1992.')]),
  fact('1992-07-26','Took her own life in Rome, a week after the Via D\'Amelio bombing.','corroborated',[ev(s,note='Cites The Independent, 21 September 1992.')])],
 ['The names she gave investigators are not recorded here'],category='other')
rel(ds,A,'associate','rita-atria','paolo-borsellino','corroborated',[ev(s)],'1991-11','1992-07-19',notes='She gave her testimony to Borsellino, who became a father figure to her.')
ds.save(); print('ok')
