import sys,json; sys.path.insert(0,'/home/user/omerta/scripts/cards')
from lib import *
ds=DS()
P={p['id']:p for p in ds.d['people']}
H,A,F,S='hierarchy','association','family','succession'
NF='No footnote in the article.'
def src(sid,title,page,lang='en'):
    wp(ds,sid,title,f'https://{lang}.wikipedia.org/wiki/{page}',lang)
src('wp-filippo-graviano','Filippo Graviano','Filippo_Graviano','it')
src('wp-leonardo-vitale','Leonardo Vitale','Leonardo_Vitale')
src('wp-ciancimino','Vito Ciancimino','Vito_Ciancimino')
src('wp-luigi-impastato','Luigi Impastato','Luigi_Impastato','it')
src('wp-vizzini','Calogero Vizzini','Calogero_Vizzini')
src('wp-genco-russo','Giuseppe Genco Russo','Giuseppe_Genco_Russo')
src('wp-spatuzza','Gaspare Spatuzza','Gaspare_Spatuzza')
src('wp-lima','Salvatore Lima','Salvatore_Lima')
src('wp-mattarella','Piersanti Mattarella','Piersanti_Mattarella')
src('wp-grassi','Libero Grassi','Libero_Grassi')
def promote(pid,role,orgs,summary,aliases,facts,gaps,conflicts=None,born=None,died=None,category=None):
    p=P[pid]
    p.update(role=role,orgs=orgs,summary=summary,aliases=aliases,facts=facts,research={'status':'tertiary-index','gaps':gaps})
    if category: p['category']=category
    if born: p['born']=born
    if died: p['died']=died
    if conflicts is not None: p['conflicts']=conflicts
def addpart(eid,pid,role,cls,note=None):
    e=[x for x in ds.d['events'] if x['id']==eid][0]
    e['participants']=[x for x in e['participants'] if x['person']!=pid]+[part(pid,role,cls,note)]
al=lambda n,s: {'name':n,'evidence':[ev(s)]}

# ---------- Filippo Graviano
s='wp-filippo-graviano'
promote('filippo-graviano','Brancaccio co-regent with his brother Giuseppe',['cosa-nostra','brancaccio-family'],
 'Younger brother of Giuseppe Graviano. From 1990 the two ran the Brancaccio-Ciaculli mandamento after Giuseppe Lucchese\'s arrest. An Italian intelligence report gives them an important role in organising the 1993 bombings. Both were arrested in Milan in January 1994. He is serving a life sentence and has declared his dissociation from Cosa Nostra.',
 [al('u Baruni',s)],
 [fact('1990','With his brother Giuseppe, became acting head (reggente) of the Brancaccio-Ciaculli mandamento after Giuseppe Lucchese\'s arrest.','corroborated',[ev(s,note=NF)]),
  fact('1993','Given, with his brother, an important role in organising the 1993 bombings in Palermo, Rome, Florence and Milan.','official',[ev(s,note='Cites the SISDE report "La strategia terroristico-mafiosa connessa con gli attentati del 1993 in Italia".')],event='bombings-1993'),
  fact('1993-09-15','The Graviano brothers received life sentences for ordering the murder of Father Pino Puglisi.','judicial',[ev(s,note='Cites La Repubblica, 23 June 1994 and 2 March 2003.'),ev('wp-graviano',note='Cites La Repubblica, 20 February 2001.')],finding='Life sentence for the Graviano brothers (reported 20 February 2001).',event='murder-puglisi'),
  fact('1994-01-27','Arrested in Milan with his brother Giuseppe.','corroborated',[ev(s,note='Cites La Repubblica, 7 February 1996; Corriere della Sera, 21 February 1998; BBC News, 23 February 1998.')],event='arrest-graviano'),
  fact('2009-12-11','Before the Palermo court, denied the claims made by Gaspare Spatuzza.','corroborated',[ev('wp-spatuzza',note='Cites La Repubblica and BBC News, 11 December 2009.')]),
  fact('2021','Declared his dissociation from Cosa Nostra, without becoming a collaborator.','testimony',[ev(s,note='Cites Antimafia Duemila, 19 February 2021.')],approx=True),
  fact('2023','Held under the 41-bis regime at L\'Aquila, serving a life sentence.','judicial',[ev(s,note='Cites PalermoToday, 16 February 2023.')],finding='Life imprisonment (ergastolo). The source does not name every judgment behind it.')],
 ['The judgments behind his life sentence have not been read directly','The article gives no footnote for his 1990 role'])
rel(ds,F,'sibling','filippo-graviano','giuseppe-graviano','corroborated',[ev(s)])
rel(ds,H,'boss','filippo-graviano','brancaccio-family','corroborated',[ev(s,note=NF)],'1990','1994-01-27',role='Co-regent with his brother')
rel(ds,S,'succeeded','filippo-graviano','giuseppe-lucchese','corroborated',[ev(s,note=NF)],'1990',notes='The Graviano brothers took over the mandamento after Lucchese was arrested.')
addpart('murder-puglisi','filippo-graviano','ordered the murder','judicial')
addpart('arrest-graviano','filippo-graviano','arrested','corroborated')
P['giuseppe-lucchese']['orgs']=['cosa-nostra','brancaccio-family']

# ---------- Gaspare Spatuzza
s='wp-spatuzza'
promote('gaspare-spatuzza','Brancaccio mafioso; cooperating witness since 2008',['cosa-nostra','brancaccio-family'],
 'Brancaccio mafioso under the Graviano brothers. He confessed to the murder of Father Pino Puglisi and to stealing the Fiat 126 used in the Via D\'Amelio bombing, and received life sentences for the Puglisi killing and the 1993 bombings. After eleven years under the 41-bis regime he began cooperating in 2008; his statements reopened the Borsellino case. His claims about Silvio Berlusconi and Marcello Dell\'Utri are allegations that both men deny.',
 [al("'u Tignusu",'wpit-gaspare-spatuzza')],
 [fact('1992-07-19','By his own later admission, stole the Fiat 126 used as the car bomb that killed Paolo Borsellino.','testimony',[ev(s,note='Cites Corriere della Sera, 29 July 2009.')],event='via-damelio-bombing'),
  fact('1993-09-15','Received a life sentence, with Mangano, Lo Nigro and Giacalone, for the murder of Father Pino Puglisi, to which he later confessed.','judicial',[ev(s,note='Cites La Repubblica, 20 February 2001; Reuters, 4 December 2009.')],finding='Life sentence, 14 April 1998.',event='murder-puglisi'),
  fact('1997-07','Arrested.','corroborated',[ev(s,note='Cites La Repubblica, 15 October 2008.')]),
  fact('1998-06','Received a life sentence for the 1993 bombings.','judicial',[ev(s,note='Cites La Repubblica, 15 October 2008 and the Centro Impastato chronology.')],finding='Life sentence, June 1998.',event='bombings-1993'),
  fact('2008','Began cooperating with prosecutors after eleven years under the 41-bis regime; this became public in October 2008.','corroborated',[ev(s,note='Cites Corriere della Sera, 29 July 2009; La Repubblica, 15 October 2008.')]),
  fact('2009-12-04','At Marcello Dell\'Utri\'s appeal hearing, repeated his claim that Giuseppe Graviano told him in 1994 that Berlusconi was bargaining with the Mafia. Berlusconi and Dell\'Utri deny any link.','testimony',[ev(s,note='Cites BBC News and the Daily Telegraph, 4 December 2009; Adnkronos, 23 October 2009.')]),
  fact('2012-01-17','Received 12 years for his part in the murder of Giuseppe Di Matteo, whose family he had asked for forgiveness in court.','judicial',[ev(s,note='Cites La Repubblica, 17 January 2012 and 3 December 2010.')],finding='12 years, 17 January 2012.',event='murder-di-matteo')],
 ['The article does not say when he was initiated','His role after the Graviano arrests rests on a single unsourced sentence'])
rel(ds,H,'member','gaspare-spatuzza','brancaccio-family','corroborated',[ev(s)],end='1997-07')
rel(ds,A,'associate','gaspare-spatuzza','giuseppe-graviano','testimony',[ev(s)],notes='Spatuzza served under the Graviano brothers; his account of their 1994 conversation is contested.')
rel(ds,S,'succeeded','gaspare-spatuzza','giuseppe-graviano','alleged',[ev(s,note=NF)],'1994',notes='The article says he "apparently" took over as regent after the Graviano arrests.')
addpart('murder-puglisi','gaspare-spatuzza','killer (confessed)','judicial')
addpart('via-damelio-bombing','gaspare-spatuzza','stole the car used as the bomb (own admission)','testimony')
addpart('bombings-1993','gaspare-spatuzza','convicted participant','judicial')
for e in ds.d['events']:
    if e['id']=='bombings-1993':
        e.setdefault('participants',[]); 
        if not any(x['person']=='filippo-graviano' for x in e['participants']): e['participants'].append(part('filippo-graviano','organiser (SISDE report)','official'))

# ---------- Leonardo Vitale
s='wp-leonardo-vitale'
event(ds,'vitale-confession','Leonardo Vitale confesses','1973-03-29','palermo','cooperation',
 'Leonardo Vitale walked into a Palermo police station, said he was a member of the Mafia, confessed to extortion, arson and two murders, and described how a Mafia family and the Commission were organised, more than a decade before Tommaso Buscetta.',
 'corroborated',[ev(s,note='Cites Stille, Excellent Cadavers (1995) and Dickie, Cosa Nostra (2004).')],[part('leonardo-vitale','confessing mafioso','corroborated')],['cosa-nostra'])
event(ds,'murder-vitale','Murder of Leonardo Vitale','1984-12-02','palermo','murder',
 'Leonardo Vitale was shot dead as he left church after Mass with his mother and sister, months after his release from a psychiatric hospital.',
 'corroborated',[ev(s,note='Cites Dickie (2004) and Stille (1995).')],[part('leonardo-vitale','victim','corroborated')],['cosa-nostra'],
 notes='The killers are not named in the source.')
promote('leonardo-vitale','Altarello mafioso; first post-war pentito',['cosa-nostra'],
 'Mafioso of the Altarello family, led by his uncle Giovanbattista Vitale. In March 1973 he walked into a Palermo police station and described the Mafia\'s structure, including the Commission. Prosecutors indicted 28 people on his word, but the court doubted his sanity: only he and his uncle were imprisoned, and he spent most of the next years in a psychiatric hospital. He was murdered in December 1984, months after his release. Giovanni Falcone later said the Mafia had understood his importance better than the state.',
 [al('Leuccio','wpit-leonardo-vitale')],
 [fact('1960','Affiliated with the Altarello family, led by his uncle Giovanbattista "Titta" Vitale.','corroborated',[ev(s,note=NF)],approx=True),
  fact('1972','Detained on suspicion of involvement in the kidnapping of the industrialist Luciano Cassina and released after a week in isolation on Asinara. In custody he showed severe distress and was given electroconvulsive therapy.','corroborated',[ev(s,note='Cites Dickie, Cosa Nostra (2004).')]),
  fact('1973-03-29','Declared himself a Mafia member at a Palermo police station and described the organisation, including the Commission.','corroborated',[ev(s,note='Cites Stille (1995); Dickie (2004).')],event='vitale-confession'),
  fact('1977','Trial on his testimony: of 28 defendants, all but Vitale and his uncle were acquitted for lack of evidence and doubts about his mental state.','judicial',[ev(s,note='Cites Dickie (2004).')],finding='Vitale and his uncle imprisoned; 26 co-defendants acquitted.'),
  fact('1984-06','Released from the psychiatric hospital where he had spent most of the intervening years.','corroborated',[ev(s,note='Cites Stille (1995); Dickie (2004).')]),
  fact('1984-12-02','Shot dead leaving church after Mass.','corroborated',[ev(s,note='Cites Dickie (2004); Stille (1995).')],event='murder-vitale'),
  fact('1986','His written testimony was used at the Maxi Trial.','corroborated',[ev(s,note=NF)],approx=True)],
 ['The 1977 judgment has not been read directly','His killers are not named in the source'],
 conflicts=['The text says his uncle led the Altarello family; the Italian card describes the uncle as head of the Altarello mandamento.'])
rel(ds,F,'relative','giovanbattista-vitale','leonardo-vitale','corroborated',[ev(s)],role='Uncle')


# ---------- Vito Ciancimino
s='wp-ciancimino'
event(ds,'sack-of-palermo','The Sack of Palermo','1959','palermo','organizational',
 'A building boom in Palermo from the late 1950s, during which Salvo Lima was mayor and Vito Ciancimino ran public works. Over five years more than 4,000 building licences were signed, over half in the names of three pensioners.',
 'corroborated',[ev('wp-lima',note='Cites Servadio, Mafioso (1976); Stille (1995); Schneider & Schneider (2003).'),ev(s,note='Cites Schneider & Schneider, Reversible Destiny (2003), pp. 14–19.')],
 [part('salvo-lima','mayor of Palermo','official'),part('vito-ciancimino','assessore for public works','official')],[],approx=True,endDate='1964')
promote('vito-ciancimino','Christian Democrat politician; mayor of Palermo 1970–71',['cosa-nostra'],
 'Christian Democrat politician from Corleone. As assessore for public works under mayor Salvo Lima from 1959 he presided over the peak of the Sack of Palermo, and he was briefly mayor himself in 1970–71. Arrested in 1984 after Tommaso Buscetta\'s testimony, he received 13 years in 1992 for Mafia association and money laundering; the sentence became final in 2001. In 1992 he was approached by Carabinieri colonel Mario Mori. He died in Rome under house arrest in 2002.',
 [],
 [fact('1959','Became assessore for public works and building permits after Salvo Lima became mayor of Palermo.','official',[ev(s,note=NF),ev('wp-lima',note='Cites La Repubblica, 14 November 1986.')],event='sack-of-palermo'),
  fact('1970-11-25','Became mayor of Palermo, amid public uproar; stood down on 27 April 1971.','official',[ev(s,note='Cites The Times obituary, 21 November 2002.')]),
  fact('1984-11','Arrested after Tommaso Buscetta\'s testimony.','corroborated',[ev(s,note='Cites The New York Times, "Ex-Palermo Mayor Arrested", 5 November 1984.')]),
  fact('1992','Received 13 years for Mafia association and laundering millions of dollars; after appeals the sentence became final in November 2001.','judicial',[ev(s,note='Cites The Times obituary, 21 November 2002. The court is not named.')],finding='13 years for Mafia association and money laundering; final November 2001.'),
  fact('1992','After the murders of Lima, Falcone and Borsellino, was approached by Carabinieri colonel Mario Mori.','corroborated',[ev(s,note='Cites Follain, Vendetta (2012), p. 187.')]),
  fact('2002-03','Palermo city council sought €150 million in damages from him.','corroborated',[ev(s,note='Cites The Guardian obituary, 26 November 2002.')]),
  fact('2002-11-19','Died of a heart attack in Rome while under house arrest.','corroborated',[ev(s,note='Cites La Repubblica, 19 November 2002.')])],
 ['The 1992 judgment has not been read directly','What passed between him and Colonel Mori is contested and not recorded here'])
rel(ds,A,'colleague','vito-ciancimino','salvo-lima','official',[ev('wp-lima'),ev(s)],'1959','1963-01-23',notes='Ciancimino ran public works while Lima was mayor of Palermo.')
rel(ds,A,'betrayal','tommaso-buscetta','vito-ciancimino','corroborated',[ev(s)],'1984',notes='Ciancimino was arrested after Buscetta\'s testimony.')

# ---------- Salvo Lima
s='wp-lima'
event(ds,'murder-lima','Murder of Salvo Lima','1992-03-12','palermo','murder',
 'Salvo Lima, Christian Democrat MEP and former mayor of Palermo, was shot dead by a gunman on a motorcycle about three weeks before the national election, weeks after the Supreme Court upheld the Maxi Trial verdicts.',
 'judicial',[ev(s,note='Cites The New York Times, 13 March 1992; BBC News, 15 July 1998; Corriere della Sera, 16 July 1998 and 13 June 2003.')],
 [part('salvo-lima','victim','corroborated'),part('salvatore-riina','ordered the murder','judicial','Life sentence, July 1998.'),
  part('giovanni-brusca','convicted','judicial','18 years, July 1998.'),part('salvatore-cancemi','convicted','judicial','18 years, July 1998.'),
  part('francesco-onorato','convicted (collaborator)','judicial','13 years, July 1998.')],['cosa-nostra'],
 finding='July 1998: life sentences for the bosses including Salvatore Riina; 18 years for Cancemi and Brusca; 13 years for the collaborators Onorato and Ferrante. In June 2003 the Court of Cassation annulled the life sentences of Aglieri, Farinella, Graviano and Spera.')
promote('salvo-lima','Christian Democrat; mayor of Palermo, MP and MEP',[],
 'Christian Democrat politician, mayor of Palermo during the Sack of Palermo and later Giulio Andreotti\'s leading man in Sicily as an MP and MEP. Antimafia Commission reports repeatedly named him as a pillar of Mafia power, and Tommaso Buscetta testified that he was the politician Cosa Nostra turned to most often. He was murdered in March 1992, weeks after the Maxi Trial verdicts became final; Salvatore Riina and others received life sentences for the killing.',
 [],
 [fact('1958-06-07','Became mayor of Palermo (until 23 January 1963), with Vito Ciancimino in charge of public works.','official',[ev(s,note='Cites La Repubblica, 14 November 1986; Il Post, 12 March 2022.')],event='sack-of-palermo'),
  fact('1964-06-23','Judge Cesare Terranova\'s indictment of Angelo La Barbera and 42 others described links between the La Barbera bosses and Lima, who admitted knowing La Barbera.','official',[ev(s,note='Cites the indictment of 23 June 1964; Corriere della Sera, 13 March 1992; Jamieson (2000).')]),
  fact('1965-01-27','Mayor of Palermo again, until 9 July 1966.','official',[ev(s,note='Infobox; the text gives 1965–1968.')]),
  fact('1968-06-05','Elected to the Chamber of Deputies for Palermo.','official',[ev(s,note='Cites Il Post, 12 March 2022.')]),
  fact('1979-07-17','Took his seat in the European Parliament.','official',[ev(s,note='Cites Il Post, 12 March 2022.')]),
  fact('1992-03-12','Shot dead in Palermo.','corroborated',[ev(s,note='Cites The New York Times, 13 March 1992.')],event='murder-lima'),
  fact('1992-11-16','Tommaso Buscetta told the Antimafia Commission that Lima was "the politician to whom Cosa Nostra turned most often".','testimony',[ev(s,quote='Salvo Lima was, in fact, the politician to whom Cosa Nostra turned most often',note='Cites the Commission hearing of 16 November 1992.')])],
 ['The 1998 and 2001 judgments on his murder have not been read directly'],
 conflicts=['The infobox gives a second term as mayor of 1965–1966; the text says 1965 to 1968.'])
rel(ds,A,'associate','tommaso-buscetta','salvo-lima','testimony',[ev(s,note='Cites Buscetta\'s Antimafia Commission hearing, 1992.')],'1958',sa=True,notes='Buscetta said he had known Lima since the late 1950s.')
rel(ds,A,'investigated','cesare-terranova','salvo-lima','official',[ev(s)],'1964-06-23',notes='Terranova\'s 1964 indictment of the La Barbera bosses described their links to Lima.')

# ---------- Piersanti Mattarella
s='wp-mattarella'
event(ds,'murder-mattarella','Murder of Piersanti Mattarella','1980-01-06','palermo','murder',
 'Piersanti Mattarella, President of the Sicilian Region, was shot dead in Palermo. At first it was thought to be neo-fascist terrorism; it came to be attributed to Cosa Nostra because of his opposition to Mafia ties among Sicilian politicians and his building-standards law.',
 'judicial',[ev(s,note='Cites Stille (1995), p. 31; Schneider & Schneider (2003), p. 158; camera.it chronology; Corriere della Sera, 5 April 1995.')],
 [part('piersanti-mattarella','victim','corroborated'),part('salvatore-riina','Commission member who ordered the murder','judicial','Life sentence, 12 April 1995.'),part('bernardo-provenzano','Commission member who ordered the murder','judicial','Life sentence, 12 April 1995.')],
 ['cosa-nostra','commission'],finding='12 April 1995: members of the Commission, including Riina and Provenzano, sentenced to life as principals. The source also lists Stefano Bontade, who had died in 1981; this needs checking against the judgment.')
promote('piersanti-mattarella','President of the Sicilian Region, 1978–1980',[],
 'Christian Democrat, son of the party boss Bernardo Mattarella and brother of the future President of Italy, Sergio Mattarella. As President of the Sicilian Region from 1978 he imposed national building standards that made the Mafia\'s construction schemes illegal. He was murdered on 6 January 1980; members of the Commission received life sentences in 1995 for ordering the killing.',
 [],
 [fact('1967','Elected to the Sicilian Regional Assembly, where he sat until 1978.','official',[ev(s,note=NF)]),
  fact('1978-03-20','Became President of the Sicilian Region.','official',[ev(s,note='Infobox.')]),
  fact('1979','Passed a law applying national building standards in Sicily, making the Mafia\'s building schemes illegal.','corroborated',[ev(s,note='Cites Stille (1995), p. 31; National Review, 1 October 2001.')],approx=True),
  fact('1980-01-06','Shot dead in Palermo.','corroborated',[ev(s,note='Cites Stille (1995), p. 31.')],event='murder-mattarella'),
  fact('1980','According to cooperating witness Francesco Marino Mannoia, Lima and the Salvo cousins had complained about him to Giulio Andreotti before the murder.','testimony',[ev(s,note='Cites Dickie (2004), pp. 423–24; The Independent, 16 April 1993.')],approx=True)],
 ['The 1995 judgment has not been read directly','The gunmen are not identified in the source'])
rel(ds,A,'betrayal','francesco-marino-mannoia','salvo-lima','testimony',[ev(s)],notes='Marino Mannoia testified that Lima and the Salvo cousins complained about Mattarella to Andreotti.')

# ---------- Libero Grassi
s='wp-grassi'
event(ds,'murder-grassi','Murder of Libero Grassi','1991-08-29','palermo','murder',
 'Libero Grassi, owner of the Sigma clothing factory, was shot three times in Via Alfieri, Palermo, at 7:30 in the morning, eight months after he publicly refused to pay protection money. About 10,000 people protested in the streets.',
 'judicial',[ev(s,note='Cites La Sicilia, 30 August 2009; Business Week, 4 November 1991; New York Times, 12 October 1991; La Repubblica, 14 March 2007.')],
 [part('libero-grassi','victim','corroborated')],['cosa-nostra'],
 finding='October 2006: members of the Madonia family convicted of the killing. A cooperating witness had named Salvatore Madonia as the gunman in 1993.')
promote('libero-grassi','Palermo clothing manufacturer who refused the pizzo',[],
 'Catania-born owner of the Sigma clothing factory in Palermo. In January 1991 he published an open letter, "Dear extortionist", refusing to pay protection money and gave the extortionists\' names to the police. He was shot dead in August 1991. Members of the Madonia family were convicted of the murder in 2006; his stand inspired the Addiopizzo movement.',
 [],
 [fact('1991-01-10','Published an open letter in the Giornale di Sicilia beginning "Dear extortionist" and reported the extortionists\' names to the police.','corroborated',[ev(s,note='Cites La Sicilia, 30 August 2009; Business Week, 4 November 1991; La Repubblica, 30 August 1991.')]),
  fact('1991-03','His report led to five arrests.','corroborated',[ev(s,note='Cites Business Week, 4 November 1991.')]),
  fact('1991-04-11','Appeared on national television on Michele Santoro\'s Samarcanda.','corroborated',[ev(s,note='Cites La Sicilia, 30 August 2009.')]),
  fact('1991-08-29','Shot dead in Via Alfieri, Palermo.','corroborated',[ev(s,note='Cites La Sicilia, 30 August 2009.')],event='murder-grassi'),
  fact('2006-10','Members of the Madonia family were convicted of his murder.','judicial',[ev(s,note='Cites La Repubblica, 14 March 2007.')],finding='Madonia family members convicted, October 2006.',event='murder-grassi')],
 ['The 2006 judgment has not been read directly','The individual Madonia family members convicted are not listed in the source'])

# ---------- Luigi Impastato
s='wp-luigi-impastato'
promote('luigi-impastato','Cinisi mafioso; father of Peppino Impastato',['cosa-nostra','cinisi'],
 'Cinisi mafioso from a family of small livestock breeders tied to the local Mafia. His sister married the Cinisi boss Cesare Manzella, and after Manzella\'s murder in 1963 he stayed close to the new boss, Gaetano Badalamenti. His son Peppino became an outspoken anti-Mafia activist. He was killed by a car at night in September 1977; it was never established whether this was deliberate.',
 [],
 [fact('1930','Sent to three years of internal exile (confino) on Ustica for Mafia activity under Fascism.','corroborated',[ev(s,note=NF)],approx=True),
  fact('1947','Married Felicia Bartolotta, who had tried to stop the marriage on learning of his Mafia ties.','corroborated',[ev(s,note=NF)]),
  fact('1963','After Cesare Manzella\'s murder, kept good relations with the new boss Gaetano Badalamenti and helped him.','corroborated',[ev(s,note='Cites peppinoimpastato.com, "Realtà e fiction ne I cento passi".')]),
  fact('1977-09-19','Killed by a car at night in Cinisi. It was never established whether the death was deliberate.','corroborated',[ev(s,note='Cites fondazionefrancese.org interview with Felicia Impastato.')]),
  fact('1977-09','At his funeral, his son Peppino refused to shake hands with the Cinisi bosses.','corroborated',[ev(s,note='Cites peppinoimpastato.com.')])],
 ['The date of his internal exile is not given; 1930 is an approximation for "the Fascist era"'])
rel(ds,F,'parent','luigi-impastato','peppino-impastato','corroborated',[ev(s)])
rel(ds,F,'in-law','luigi-impastato','cesare-manzella','corroborated',[ev(s,note='His sister married Manzella.')])
rel(ds,A,'associate','luigi-impastato','gaetano-badalamenti','corroborated',[ev(s)],'1963')
rel(ds,H,'member','luigi-impastato','cinisi','corroborated',[ev(s)])
rel(ds,H,'boss','cesare-manzella','cinisi','corroborated',[ev('wpit-cesare-manzella')],end='1963-04-26')
rel(ds,S,'succeeded','gaetano-badalamenti','cesare-manzella','corroborated',[ev(s)],'1963',notes='Badalamenti became boss of Cinisi after Manzella\'s murder.')

# ---------- Calogero Vizzini
s='wp-vizzini'
event(ds,'villalba-attack-1944','Shooting at the Villalba rally','1944-09-16','villalba','attack',
 'At a rally in Villalba, the Communist leaders Girolamo Li Causi and Michele Pantaleone were interrupted by Calogero Vizzini; in the shooting that followed 14 people were wounded, including both speakers. Vizzini\'s account differs from the others\'. The attempted-manslaughter trial dragged on, and Vizzini died before any verdict against him.',
 'corroborated',[ev(s,note='Cites Finkelstein (1998), pp. 95–97; Dickie (2004), pp. 245–48; Servadio (1976), p. 99.')],[part('calogero-vizzini','accused of starting the attack','alleged')],['cosa-nostra'])
promote('calogero-vizzini','Boss of Villalba ("Don Calò")',['cosa-nostra'],
 'Boss of the Villalba Mafia from at least 1914, with interests in land and sulphur mines. Repeatedly tried and acquitted. After the Allied invasion in 1943 the occupation government made him mayor of Villalba. The popular story that he guided the US Army inland is treated by historians as a legend. He was accused over the 1944 shooting at a Communist rally in Villalba but died in 1954 before any verdict. Historians now think his power was exaggerated.',
 [al('Don Calò','wpit-calogero-vizzini')],
 [fact('1902','Arrested with the bandit Varsallona\'s band and acquitted of criminal association.','judicial',[ev(s,note='Cites Lewis (1964), pp. 47–48; Badolati & Dodaro (1985).')],finding='Acquitted.'),
  fact('1914','By the start of the First World War, the undisputed head of the Villalba Mafia.','corroborated',[ev(s,note='Cites Lewis, The Honoured Society (1964), pp. 49–50.')]),
  fact('1917','Given 20 years at first instance for fraud, corruption and murder; later absolved.','judicial',[ev(s,note=NF)],finding='20 years at first instance; later absolved.'),
  fact('1931-01-08','Tried and acquitted, but sent into internal exile in Basilicata by the police.','judicial',[ev(s,note=NF)],finding='Acquitted.'),
  fact('1943-07','Alleged to have helped the US Army during the invasion of Sicily. Historians treat the story of a yellow silk foulard marked "L" dropped for him as a legend.','alleged',[ev(s,note='Cites Lupo (2009), p. 187; Newark (2007); Dickie (2004), pp. 235–40; Pantaleone (1966).')]),
  fact('1943','Appointed mayor of Villalba by the Allied military government.','corroborated',[ev(s,note='Cites Dickie (2004), pp. 235–40; Newark (2007), p. 239.')]),
  fact('1943-12-06','Attended the first clandestine regional convention of the Sicilian Independence Movement in Catania.','corroborated',[ev(s,note='Cites Lupo (2009); Antimafia Commission report (1976), p. 117.')]),
  fact('1944-09-16','Interrupted a Communist rally in Villalba; 14 people were wounded in the shooting that followed.','corroborated',[ev(s,note='Cites Finkelstein (1998); Dickie (2004).')],event='villalba-attack-1944'),
  fact('1949','Set up a candy factory in Palermo with Lucky Luciano that was suspected of heroin trafficking; it closed in April 1954 after the newspaper Avanti! exposed it.','alleged',[ev(s,note='Cites McCoy (1972); Pantaleone (1983).')]),
  fact('1954-07-10','Died while being taken home by ambulance from a Palermo clinic.','corroborated',[ev(s,note='Cites La Stampa and The New York Times, 13 July 1954.')])],
 ['He was never convicted over the Villalba shooting because he died first','The size of his estate at death is disputed'],
 conflicts=['English Wikipedia (citing La Stampa and The New York Times, 13 July 1954) gives 10 July 1954 as his date of death; Italian Wikipedia gives 12 July.','His help to the Allies in 1943 is disputed; historians call the foulard story a legend.'])
P['calogero-vizzini']['died']['date']='1954-07-10'
P['calogero-vizzini']['died']['evidence']=[ev(s,note='Cites La Stampa and The New York Times, 13 July 1954.'),ev('wikidata',locator=P['calogero-vizzini'].get('wikidata'))]

# ---------- Genco Russo
s='wp-genco-russo'
promote('giuseppe-genco-russo','Boss of Mussomeli',['cosa-nostra'],
 'Mussomeli mafioso, acquitted of several murders in the 1920s and convicted once under Prefect Mori. The Allied military government made him mayor of Mussomeli in 1943, and he went on to become a Christian Democrat councillor. The press called him Calogero Vizzini\'s heir, but cooperating witness Antonino Calderone said he was never head of Cosa Nostra. He attended the 1957 Palermo meetings and was sent into exile in the 1960s.',
 [],
 [fact('1928','Acquitted for lack of evidence of four murders, robberies and extortion.','judicial',[ev(s,note='Cites La Stampa, 19 March 1976.')],finding='Acquitted for lack of evidence.'),
  fact('1929','Arrested with 331 others by Prefect Cesare Mori; given seven years for criminal association, later reduced to three.','judicial',[ev(s,note='Cites La Stampa, 19 March 1976; Dickie (2004).')],finding='Seven years, reduced to three.'),
  fact('1943','Appointed mayor of Mussomeli by the Allied military government.','corroborated',[ev(s,note='Cites Servadio (1976); Newark (2007).')]),
  fact('1944','A court granted him rehabilitation for his single conviction.','judicial',[ev(s,note='Cites Arlacchi, Mafia Business (1988).')],finding='Rehabilitation decree.'),
  fact('1950','Calogero Vizzini was a witness at his son\'s wedding.','corroborated',[ev(s,note='Cites Dickie (2004); Arlacchi (1988).')]),
  fact('1957-10-12','Attended the meetings at the Grand Hotel et des Palmes in Palermo.','corroborated',[ev(s,note='Cites Servadio (1976); Sterling (1990). Dickie suggests he came because his relative Santo Sorge was there.')],event='palermo-meetings-1957'),
  fact('1962','Forced to step down as a Christian Democrat town councillor after denunciations in the press.','corroborated',[ev(s,note='Cites Mangano (2000).')]),
  fact('1964-02-06','Turned himself in during the round-ups after the First Mafia War; later given five years by the Caltanissetta court and sent into exile at Lovere.','judicial',[ev(s,note='Cites The Guardian, 8 February 1964; Servadio (1976).')],finding='Five years (Caltanissetta court); date of sentence not given.'),
  fact('1976-03-18','Died in Mussomeli.','corroborated',[ev(s,note='Cites La Stampa and The New York Times, 19 March 1976.')])],
 ['The 1960s judgment has not been read directly'],
 conflicts=['The press called him "boss of bosses" and Vizzini\'s heir; Antonino Calderone said he was never head of Cosa Nostra, and the article notes there is no such post.'])
rel(ds,A,'associate','calogero-vizzini','giuseppe-genco-russo','corroborated',[ev(s)],'1950',notes='Vizzini was a witness at Genco Russo\'s son\'s wedding.')
rel(ds,S,'succeeded','giuseppe-genco-russo','calogero-vizzini','alleged',[ev(s)],'1954',dispute='Antonino Calderone said Genco Russo was never head of Cosa Nostra.',notes='Regarded by the press as Vizzini\'s heir.')
addpart('palermo-meetings-1957','giuseppe-genco-russo','attendee','corroborated')
ds.save(); print('ok')
