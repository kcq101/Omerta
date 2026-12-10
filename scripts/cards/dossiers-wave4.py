import sys,json; sys.path.insert(0,'/home/user/omerta/scripts/cards')
from lib import *
ds=DS()
P={p['id']:p for p in ds.d['people']}
H,A,F,S='hierarchy','association','family','succession'
NF='No footnote in the article.'
def src(sid,title,page,lang='en'): wp(ds,sid,title,f'https://{lang}.wikipedia.org/wiki/{page}',lang)
for sid,t,pg,lg in [('wp-francesco-madonia','Francesco Madonia','Francesco_Madonia','en'),('wp-raffaele-ganci','Raffaele Ganci','Raffaele_Ganci','en'),('wp-aglieri','Pietro Aglieri','Pietro_Aglieri','en'),
  ('wp-piddu-madonia','Giuseppe Madonia (1946)','Giuseppe_Madonia_(1946)','it'),('wp-fidanzati','Gaetano Fidanzati','Gaetano_Fidanzati','en'),('wp-alberti','Gerlando Alberti','Gerlando_Alberti','en'),
  ('wp-leonardo-messina','Leonardo Messina','Leonardo_Messina','en'),('wp-di-carlo','Francesco Di Carlo','Francesco_Di_Carlo','en'),('wp-gioacchino-la-barbera','Gioacchino La Barbera','Gioacchino_La_Barbera','en'),('wp-allegra','Melchiorre Allegra','Melchiorre_Allegra','it')]: src(sid,t,pg,lg)
al=lambda n,s: {'name':n,'evidence':[ev(s)]}
def promote(pid,role,orgs,summary,aliases,facts,gaps,conflicts=None,category=None):
    p=P[pid]; p.update(role=role,orgs=orgs,summary=summary,aliases=aliases,facts=facts,research={'status':'tertiary-index','gaps':gaps})
    if category: p['category']=category
    if conflicts is not None: p['conflicts']=conflicts
def addpart(eid,pid,role,cls,note=None):
    e=[x for x in ds.d['events'] if x['id']==eid][0]
    e['participants']=[x for x in e['participants'] if x['person']!=pid]+[part(pid,role,cls,note)]
MAXI=[ev('wp-maxi-trial',note='Cites the list of the 19 life sentences in The New York Times, 17 December 1987.')]

# Francesco Madonia
s='wp-francesco-madonia'
promote('francesco-madonia','Boss of Resuttana; Commission member',['cosa-nostra','commission'],
 'Head of the Resuttana family in Palermo, who joined the Commission in 1978 and backed the Corleonesi throughout the Second Mafia War; his sons took part in its killings. Arrested in 1987, he was sentenced to life at the Maxi Trial and later for the murders of Captain Emanuele Basile, Rocco Chinnici and Libero Grassi. He died in a prison hospital in 2007.',
 [al('Ciccio','wpit-francesco-madonia')],
 [fact('1978','Became head of the Resuttana mandamento and joined the Commission, at Riina\'s request.','corroborated',[ev(s,note=NF)]),
  fact('1981','Backed the Corleonesi in the Second Mafia War; his sons Nino and Salvuccio took part in murders.','corroborated',[ev(s,note=NF)],event='second-mafia-war',approx=True),
  fact('1987','Arrested with his son Giuseppe.','corroborated',[ev(s,note='Cites La Repubblica, 17 December 1987.')]),
  fact('1987-12-16','Sentenced to life at the first-instance Maxi Trial verdict.','judicial',MAXI+[ev(s,note='Cites La Repubblica, 17 December 1987.')],finding='Life imprisonment, Corte d\'Assise di Palermo, 16 December 1987 (first instance).',event='maxi-trial-verdict'),
  fact('1992-11-14','Sentenced to life, with Salvatore Riina, for the murder of Carabinieri captain Emanuele Basile.','judicial',[ev(s,note='Cites La Repubblica, 15 November 1992.')],finding='Life imprisonment (Basile murder).'),
  fact('2002-06','Sentenced to life for the murder of Rocco Chinnici.','judicial',[ev(s,note='Cites La Repubblica, 26 June 2002.')],finding='Life imprisonment (Chinnici bombing).',event='murder-chinnici'),
  fact('2007-03-13','Died in a prison hospital in Naples while serving life under the 41-bis regime.','corroborated',[ev(s,note='Cites La Repubblica, 14 March 2007.')])],
 ['His role in the murders of Mattarella, dalla Chiesa and Cassarà is stated in the article without footnotes and is not recorded here'],
 conflicts=['The Madonia article dates his conviction for the Grassi murder to 1991; the Libero Grassi article says the Madonias were convicted in October 2006.'])
rel(ds,S,'succeeded','antonino-matranga','francesco-madonia','corroborated',[ev(s,note=NF)],'1971',notes='Succeeded Matranga as patriarch of the Resuttana family.')
rel(ds,A,'ally','francesco-madonia','corleonesi','corroborated',[ev(s,note=NF)],'1981','1984')
addpart('murder-chinnici','francesco-madonia','ordered the bombing','judicial','Life sentence, June 2002.')
addpart('murder-grassi','francesco-madonia','ordered the killing','judicial','Conviction reported in La Repubblica, 14 March 2007; the year is disputed between sources.')
for pid in ['emanuele-basile']:
    p=P[pid]; p['facts']=[fact('1992-11-14','Salvatore Riina and Francesco Madonia were sentenced to life for his murder.','judicial',[ev(s,note='Cites La Repubblica, 15 November 1992.')],finding='Life imprisonment for Riina and Madonia.')]

# Raffaele Ganci
s='wp-raffaele-ganci'
promote('raffaele-ganci','Boss of the Noce; Commission member; Riina\'s right-hand man',['cosa-nostra','commission','corleonesi'],
 'Butcher from Palermo\'s Noce district, described in a 1994 court order as Totò Riina\'s right-hand man. He sided with the Corleonesi in the Second Mafia War and took over the Noce after killing his own boss, Salvatore Scaglione. Arrested in 1993 after five years on the run, he received life sentences for the murders of General dalla Chiesa and Rocco Chinnici. His son Calogero later became a cooperating witness. He died in 2022.',
 [],
 [fact('1981','Held responsible for the killings of Stefano Bontade and Salvatore Inzerillo.','alleged',[ev(s,note='Cites La Repubblica, 11 June 1993.')],event='second-mafia-war'),
  fact('1982-09-03','Received a life sentence for the murder of General Carlo Alberto dalla Chiesa; in 1996 he reportedly confessed to it.','judicial',[ev(s,note='Cites RaiNews24, 3 September 2007; Corriere della Sera, 19 June 1996.')],finding='Life imprisonment (dalla Chiesa murder). The court and year are not given in the source.',event='murder-dalla-chiesa'),
  fact('1983','Appointed by Riina to the Commission for the Noce mandamento, after killing his own boss Salvatore Scaglione.','corroborated',[ev(s,note='Cites Paoli, Mafia Brotherhoods (2003), p. 54.')]),
  fact('1993-06-10','Arrested in Terrasini after five years as a fugitive, with his son Calogero and son-in-law Francesco Paolo Anzelmo.','corroborated',[ev(s,note='Cites La Repubblica, 11 June 1993.')]),
  fact('2002-06-26','Sentenced to life for his role in the Chinnici bombing.','judicial',[ev(s,note='Cites La Repubblica, 26 June 2002.')],finding='Life imprisonment (Chinnici bombing).',event='murder-chinnici'),
  fact('2022-06-03','Died in Milan, aged 90.','corroborated',[ev(s,note='Cites La Repubblica, 3 June 2022.')])],
 ['His alleged roles in the 1992 and 1993 bombings rest on unfootnoted text or his son\'s testimony'])
rel(ds,F,'parent','raffaele-ganci','calogero-ganci','corroborated',[ev(s)])
rel(ds,A,'associate','raffaele-ganci','salvatore-riina','official',[ev(s,note='Cites the Caltanissetta custody order of 11 April 1994.')],notes='Described as Riina\'s right-hand man.')
rel(ds,S,'succeeded','salvatore-scaglione','raffaele-ganci','corroborated',[ev(s,note='Cites Paoli (2003).')],'1983',notes='Ganci killed Scaglione and took over the Noce.')
rel(ds,A,'betrayal','calogero-ganci','raffaele-ganci','corroborated',[ev(s)],'1996',notes='Calogero Ganci became a cooperating witness and testified about his family.')
addpart('murder-dalla-chiesa','raffaele-ganci','convicted','judicial','Life sentence; confessed in 1996.')
addpart('murder-chinnici','raffaele-ganci','convicted','judicial','Life sentence, June 2002.')

# Pietro Aglieri
s='wp-aglieri'
event(ds,'arrest-aglieri','Arrest of Pietro Aglieri','1997-06-06','bagheria','arrest',
 'Pietro Aglieri, boss of Santa Maria di Gesù and a fugitive since 1989, was arrested in a disused lemon warehouse in Bagheria. His hideout contained a chapel where a priest had said Mass for him.',
 'corroborated',[ev(s,note='Cites The Independent, 7 June 1997; BBC News, 4 November 1997.')],[part('pietro-aglieri','arrested','corroborated')],['cosa-nostra','santa-maria-di-gesu'])
promote('pietro-aglieri','Boss of Santa Maria di Gesù',['cosa-nostra','santa-maria-di-gesu','corleonesi'],
 'Took over the Santa Maria di Gesù family after Giovanni Bontate was killed in 1988. A fugitive from 1989, he was sentenced to life in absentia for the 1992 bombings and, after Riina\'s arrest, sided with Provenzano\'s quieter strategy. Arrested in Bagheria in 1997 in a hideout with its own chapel, he later studied theology in prison and in 2004 said he preferred harsh prison to cooperating with justice.',
 [],
 [fact('1988','Became boss of the Santa Maria di Gesù family after the murder of Giovanni Bontate.','corroborated',[ev(s,note=NF)]),
  fact('1992','Sentenced to life in absentia for the bombings that killed Falcone and Borsellino.','judicial',[ev(s,note='Cites The Independent, 7 June 1997; BBC News, 14 February 1999; La Repubblica, 22 April 2006.')],finding='Life imprisonment (1992 bombings).',event='capaci-bombing'),
  fact('1993','After Riina\'s arrest, supported Bernardo Provenzano\'s less violent strategy.','corroborated',[ev(s,note='Cites Longrigg, Boss of Bosses (2008), p. 80.')]),
  fact('1997-06-06','Arrested in Bagheria.','corroborated',[ev(s,note='Cites The Independent, 7 June 1997.')],event='arrest-aglieri'),
  fact('2002-03-28','Wrote to prosecutors Pierluigi Vigna and Pietro Grasso asking to negotiate a "dissociation" from Cosa Nostra.','corroborated',[ev(s,note='Cites La Repubblica, 17 April 2002.')]),
  fact('2003-06-13','The Court of Cassation annulled his life sentence for the murder of Salvo Lima.','judicial',[ev('wp-lima',note='Cites Corriere della Sera, 13 June 2003 and the Cassation judgment.')],finding='Life sentence annulled by the Court of Cassation.',event='murder-lima')],
 ['The article says he was given life for the murder of judge Antonino Scopelliti, without a footnote; not recorded here'])
rel(ds,S,'succeeded','giovanni-bontate','pietro-aglieri','corroborated',[ev(s,note=NF)],'1988',notes='Became boss of Santa Maria di Gesù after Bontate\'s murder.')
rel(ds,H,'boss','pietro-aglieri','santa-maria-di-gesu','corroborated',[ev(s)],'1988','1997-06-06')
rel(ds,A,'ally','pietro-aglieri','bernardo-provenzano','corroborated',[ev(s,note='Cites Longrigg (2008).')],'1993')
addpart('capaci-bombing','pietro-aglieri','convicted in absentia','judicial','Life sentence.')
addpart('murder-lima','pietro-aglieri','life sentence annulled','judicial','Annulled by the Court of Cassation, 13 June 2003.')

# Piddu Madonia
s='wp-piddu-madonia'
promote('giuseppe-madonia-1946','Head of Cosa Nostra in Caltanissetta province',['cosa-nostra'],
 'Son of the Vallelunga boss Francesco Madonia, who was murdered in 1978. According to cooperating witnesses he became Caltanissetta\'s provincial representative and deputy regional representative in 1982. A fugitive from 1983, he waged war on the Stidda in Gela and was arrested in 1992. He has life sentences, final since 2008, for the Capaci and Via D\'Amelio bombings, and in 2017 was sentenced to life for the murder of his cousin, the informant Luigi Ilardo.',
 [al('Piddu','wpit-giuseppe-madonia-1946')],
 [fact('1978-03-16','His father Francesco, head of the Vallelunga family, was killed; the order is attributed to Giuseppe Di Cristina and Giuseppe Calderone.','corroborated',[ev(s,note='Cites Tescaroli (2003); La Repubblica, 8 September 1992.')]),
  fact('1982','Became Caltanissetta provincial representative and deputy regional representative, according to Antonino Calderone and Leonardo Messina.','testimony',[ev(s,note='Cites Tescaroli (2003); La Repubblica, 11 October 1988.')]),
  fact('1983-10-09','An arrest warrant signed by Giovanni Falcone was issued against him; he went into hiding.','official',[ev(s,note='Cites La Repubblica, 8 September 1992.')]),
  fact('1992-09-06','Arrested at Ponte di Costozza after nine years as a fugitive.','corroborated',[ev(s,note='Cites La Repubblica, 8 September 1992.')]),
  fact('2008','His life sentences for the Capaci and Via D\'Amelio bombings became final.','judicial',[ev(s,note='Cites La Repubblica, 27 September 1997, 9 December 1999, 22 April 2006 and 19 September 2008.')],finding='Life imprisonment for the Capaci and Via D\'Amelio bombings; final in 2008.',event='capaci-bombing'),
  fact('2016','Testifying at the Borsellino quater trial, denied involvement in the 1992 bombings.','testimony',[ev(s,note='Cites La Sicilia, 15 January 2016.')]),
  fact('2017','Sentenced to life by the Catania Assize Court for the 1996 murder of Luigi Ilardo.','judicial',[ev(s,note='Cites Giornale di Sicilia, 22 March 2017; Il Fatto Quotidiano, 18 February 2019.')],finding='Life imprisonment (Ilardo murder), Corte d\'Assise di Catania.')],
 ['Many of his other trials are listed in the article but not recorded here'])
rel(ds,F,'relative','giuseppe-madonia-1946','luigi-ilardo','corroborated',[ev(s)],role='Cousin')
rel(ds,A,'betrayal','luigi-ilardo','giuseppe-madonia-1946','corroborated',[ev(s,note='Cites La Repubblica, 10 November 2002.')],'1993-10','1996-05-10',notes='Ilardo informed on Madonia\'s organisation.')
rel(ds,A,'betrayal','leonardo-messina','giuseppe-madonia-1946','testimony',[ev(s),ev('wp-leonardo-messina')],'1992',notes='Messina was the main accuser at the Capaci trial.')
addpart('capaci-bombing','giuseppe-madonia-1946','member of the regional leadership; convicted','judicial','Life sentence; final 2008.')
addpart('via-damelio-bombing','giuseppe-madonia-1946','convicted','judicial','Life sentence; final 2008.')

# Fidanzati
s='wp-fidanzati'
promote('gaetano-fidanzati','Boss of the Arenella; heroin trafficker',['cosa-nostra','acquasanta-family'],
 'One of five brothers from Palermo\'s Arenella district who moved to Milan in the 1960s and allied with Gerlando Alberti. Acquitted at the Trial of the 114 in 1968, he received 12 years for drug trafficking at the Maxi Trial but was freed on a technicality and fled. He was arrested in Buenos Aires in 1990 and, after years in and out of prison, captured in Milan in 2009 by Alessandro Giuliano, son of Boris Giuliano. He died in 2013.',
 [al('Don Tanino','wpit-gaetano-fidanzati')],
 [fact('1968','Acquitted, with most of the other defendants, at the Trial of the 114.','judicial',[ev(s,note='Cites Sterling, Octopus (1990).')],finding='Acquitted.'),
  fact('1987-12-16','Sentenced to 12 years for drug trafficking at the Maxi Trial; soon freed on a technicality, he fled.','judicial',[ev(s,note='Cites The Independent, 20 April 1993.')],finding='12 years (first instance).',event='maxi-trial-verdict'),
  fact('1990-02-22','Arrested in Buenos Aires; extradited to Italy in April 1993.','corroborated',[ev(s,note='Cites The Independent, 20 April 1993; Corriere della Sera, 19 April 1993.')]),
  fact('2009-12-05','Arrested in Milan by Flying Squad chief Alessandro Giuliano, son of Boris Giuliano.','corroborated',[ev(s,note='Cites La Repubblica, 5 December 2009.')]),
  fact('2013-10-05','Died, aged 78.','corroborated',[ev(s,note='Cites Livesicilia, 5 October 2013.')])],
 ['The article names Arenella, not Acquasanta; the Italian card describes him as boss of Arenella-Acquasanta'])
rel(ds,A,'ally','gaetano-fidanzati','gerlando-alberti','corroborated',[ev(s,note='Cites l\'Unità, 24 February 1990.')],'1960',sa=True)
addpart('maxi-trial-verdict','gaetano-fidanzati','sentenced to 12 years','judicial')

# Gerlando Alberti
s='wp-alberti'
promote('gerlando-alberti','Porta Nuova mafioso; heroin trafficker',['cosa-nostra','porta-nuova'],
 'Porta Nuova mafioso under Giuseppe Calò, known as "U Paccarè" (the imperturbable). He set up a base in Milan in 1961, was repeatedly tried in the Trials of the 114, and in 1980 was caught at a heroin refinery in Trabia with three Corsican chemists. He survived an attempt on his life in prison in 1983 and was still being tried in his eighties. He died in 2012.',
 [al('U Paccarè','wpit-gerlando-alberti')],
 [fact('1961','Set up a textile business in Milan and formed a group with bases in Milan and Genoa.','corroborated',[ev(s,note='Cites Farrell (1997); Servadio (1976).')]),
  fact('1970-06-17','Stopped by Milan traffic police in a car with Tommaso Buscetta, Gaetano Badalamenti and Giuseppe Calderone, and let go.','corroborated',[ev(s,note='Cites Servadio (1976), pp. 230–42; Shawcross & Young (1987), p. 88.')]),
  fact('1971-05-05','Pietro Scaglione was killed in the district Alberti controlled; Alberti had arrived from Naples just before and left right after.','alleged',[ev(s,note='Cites Servadio (1976).')],event='murder-scaglione'),
  fact('1974','Given six years at the second Trial of the 114.','judicial',[ev(s,note='Paragraph cites Servadio (1976).')],finding='Six years.'),
  fact('1980-08-25','Arrested at a heroin refinery in Trabia with three Corsican chemists.','corroborated',[ev(s,note='Cites Lodato (1994); The Scotsman, 31 January 2004.')]),
  fact('1983-02-09','Survived an attempt on his life in Ucciardone prison.','corroborated',[ev(s,note='Cites Lodato (1994).')]),
  fact('2008-01-21','Acquitted by the Palermo court in the Gotha case; on appeal he received 8 years and 5 months.','judicial',[ev(s,note='Cites La Repubblica, 21 January 2008; Adnkronos, 14 January 2010.')],finding='Acquitted at first instance; 8 years 5 months on appeal.'),
  fact('2012-02-01','Died at home in Porta Nuova.','corroborated',[ev(s,note='Cites Adnkronos, 1 February 2012.')])],
 ['His membership of Porta Nuova under Calò is stated without a footnote'])
rel(ds,H,'member','gerlando-alberti','porta-nuova','corroborated',[ev(s,note=NF)])
rel(ds,A,'associate','gerlando-alberti','tommaso-buscetta','corroborated',[ev(s)],'1963',notes='Suspected with Buscetta of the 1963 attack on Angelo La Barbera; together in the car stopped in Milan in 1970.')
addpart('murder-scaglione','gerlando-alberti','suspect; not brought to trial','alleged')

# Leonardo Messina
s='wp-leonardo-messina'
promote('leonardo-messina','San Cataldo mafioso; cooperating witness from 1992',['cosa-nostra'],
 'San Cataldo mafioso initiated in 1982. Arrested in 1992, he began cooperating that June and spoke to Paolo Borsellino weeks before Borsellino was killed. His statements led to 203 arrest warrants in Operation Leopard and, in December 1992, he testified before the Antimafia Commission. Some of his claims, about Andreotti, freemasonry and a global Mafia commission, remain allegations; specialists reject the last.',
 [],
 [fact('1982-04','Became a man of honour of the San Cataldo family after four years in prison for armed robbery.','testimony',[ev(s,note=NF)]),
  fact('1992-04','Arrested; decided to cooperate.','corroborated',[ev(s,note='Cites Stille (1995), p. 365.')]),
  fact('1992-06-30','Began cooperating and gave information to Paolo Borsellino.','corroborated',[ev(s,note=NF)]),
  fact('1992-11-17','His statements led to 203 arrest warrants in Operation Leopard.','corroborated',[ev(s,note='Cites Stille (1995), p. 365.')]),
  fact('1992-12-04','Testified before the parliamentary Antimafia Commission.','official',[ev(s,note='Cites the Commission transcript of 4 December 1992.')]),
  fact('1992-12-04','Named Giulio Andreotti as the final reference point for efforts to alter the Maxi Trial verdict, with Salvo Lima as liaison.','testimony',[ev(s,note='Cites Stille (1995), pp. 381–82, 390.')])],
 ['The article does not report his own sentences'])
rel(ds,A,'associate','leonardo-messina','paolo-borsellino','corroborated',[ev(s)],'1992-06-30','1992-07-19',notes='Messina gave information to Borsellino.')

# Francesco Di Carlo
s='wp-di-carlo'
promote('francesco-di-carlo','Altofonte boss; cooperating witness from 1996',['cosa-nostra'],
 'Altofonte mafioso who became head of his family in the 1970s, was expelled from Cosa Nostra in 1982 and moved to England, where he was convicted in 1987 of heroin trafficking. Francesco Marino Mannoia accused him of killing the banker Roberto Calvi; he denied it, while admitting Calò had approached him. He began cooperating in 1996 and testified about politicians and the De Mauro case. He died in Paris in 2020.',
 [al('Franco','wpit-francesco-di-carlo')],
 [fact('1966','Initiated into the Altofonte family.','official',[ev(s,note='Cites the court ruling on Dell\'Utri and Cinà, 11 December 2004.')]),
  fact('1982','Expelled from Cosa Nostra, by his own account for refusing to betray members of the Cuntrera-Caruana clan.','testimony',[ev(s,note=NF)]),
  fact('1987-03','Convicted in Britain of heroin trafficking and sentenced to 25 years.','judicial',[ev(s,note='Cites The New York Times, 12 March 1987.')],finding='25 years (UK court).'),
  fact('1991-07','Francesco Marino Mannoia claimed Di Carlo killed Roberto Calvi on Giuseppe Calò\'s orders; Di Carlo denied it.','testimony',[ev(s,note='Cites the Daily Telegraph, 10 December 2005; Sunday Mirror, 12 May 2012.')]),
  fact('1996-06','Began cooperating with Italian authorities and was transferred from a British prison to Rome.','corroborated',[ev(s,note=NF)]),
  fact('2001-01-26','Said Mauro De Mauro was killed after learning of the Borghese coup plans.','testimony',[ev(s,note='Cites La Repubblica, 26 January 2001.')],event='disappearance-de-mauro'),
  fact('2020-04-16','Died in Paris of COVID-19, aged 79.','corroborated',[ev(s,note='Cites Tp24.it, 16 April 2020.')])],
 ['His becoming head of the family is stated without a footnote'])
rel(ds,A,'betrayal','francesco-marino-mannoia','francesco-di-carlo','testimony',[ev(s)],'1991-07',notes='Accused him of the Calvi murder.')
rel(ds,A,'associate','giuseppe-calo','francesco-di-carlo','testimony',[ev(s)],notes='Di Carlo said Calò approached him about killing Calvi.')

# Gioacchino La Barbera
s='wp-gioacchino-la-barbera'
promote('gioacchino-la-barbera','Altofonte mafioso; cooperating witness from 1993',['cosa-nostra'],
 'Altofonte mafioso who became regent of his family in 1986. Arrested in March 1993 after police taped him planning bombings, he began cooperating that November and confessed to his part in the Capaci bombing, following Falcone\'s car and keeping in contact with the bomb team. In 1994 his father was murdered and the killing staged as a suicide.',
 [],
 [fact('1981','Initiated into the Altofonte family.','testimony',[ev(s,note=NF)]),
  fact('1986','Became regent of the Altofonte family after Bernardo Brusca\'s arrest.','corroborated',[ev(s,note=NF)]),
  fact('1992-05-23','By his own confession, followed Falcone\'s car and stayed in contact with Bagarella, Gioè and Brusca near Capaci; Brusca set off the explosion.','testimony',[ev(s,note='Cites The New York Times, 13 November 1993.')],event='capaci-bombing'),
  fact('1993-03-23','Arrested in Palermo with Antonino Gioè after police taped them planning bomb attacks.','corroborated',[ev(s,note=NF)]),
  fact('1993-11','Began cooperating with the authorities.','corroborated',[ev(s,note=NF)]),
  fact('1994-06-10','His father Girolamo was murdered and the killing staged as a suicide.','corroborated',[ev(s,note='Cites La Sicilia, 3 March 2003.')])],
 ['The article\'s infobox and text disagree on his own sentences'],
 conflicts=['The article says Domenico Raccuglia and Michele Traina got life for his father\'s murder in June 2005, but cites a 2003 article for it.'])
rel(ds,A,'betrayal','gioacchino-la-barbera','giovanni-brusca','testimony',[ev(s)],'1993-11',notes='Testified about Brusca\'s role at Capaci.')
addpart('capaci-bombing','gioacchino-la-barbera','tracked Falcone\'s car (own confession)','testimony')

# Melchiorre Allegra
s='wp-allegra'
promote('melchiorre-allegra','Physician; author of the 1937 confession',['cosa-nostra'],
 'Physician from Gibellina initiated into the Mafia\'s Pagliarelli family in Palermo. Arrested in 1937 over a murder, he gave police a long statement describing the organisation from the inside, the first such account. It stayed in the files until Mauro De Mauro published it in L\'Ora in 1962. He died in Castelvetrano in 1951.',
 [],
 [fact('1924','Stood unsuccessfully in the elections on a list arranged by Salvatore Maranzano.','corroborated',[ev(s,note=NF)]),
  fact('1926','Opened a clinic in Castelvetrano.','corroborated',[ev(s,note=NF)]),
  fact('1928','Arrested over an extortion letter; later acquitted of aiding and abetting.','judicial',[ev(s,note=NF)],finding='Acquitted.'),
  fact('1937','Arrested over the murder of a mafioso named Ponzio; gave police in Alcamo a long statement on the structure of the Mafia.','testimony',[ev(s,note=NF)]),
  fact('1962-01','Mauro De Mauro published 25 of the 26 pages of his statement in L\'Ora.','corroborated',[ev(s,note=NF),ev('wp-de-mauro',note='Cites La Repubblica, 20 February 2009.')])],
 ['Most of the article is unfootnoted','The date of his army service is disputed (1911, 1916 or 1926)'])
rel(ds,A,'associate','mauro-de-mauro','melchiorre-allegra','corroborated',[ev('wp-de-mauro')],'1962-01',notes='De Mauro published Allegra\'s 1937 statement after Allegra\'s death.') if False else None
ds.save(); print('ok')
