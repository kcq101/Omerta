import sys,json; sys.path.insert(0,'/home/user/omerta/scripts/cards')
from lib import *
exec(open('/home/user/omerta/scripts/cards/_common.py').read())
for sid,t,pg,lg in [('wp-torretta','Pietro Torretta','Pietro_Torretta','en'),('wp-manzella','Cesare Manzella','Cesare_Manzella','en'),('wp-gaetano-riina','Gaetano Riina','Gaetano_Riina','en'),
 ('wp-virga','Vincenzo Virga','Vincenzo_Virga','en'),('wp-greco-engineer','Salvatore "The Engineer" Greco','Salvatore_%22The_Engineer%22_Greco','en'),('wp-montalto','Salvatore Montalto','Salvatore_Montalto','it'),
 ('wp-geraci','Nenè Geraci','Nen%C3%A8_Geraci','it'),('wp-nino-madonia','Antonino Madonia','Antonino_Madonia','it'),('wp-michelangelo-la-barbera','Michelangelo La Barbera','Michelangelo_La_Barbera','it')]: src(sid,t,pg,lg)

org(ds,'villabate-family','Villabate family','Famiglia di Villabate','villabate','Family of Villabate, east of Palermo. Salvatore Montalto, once Salvatore Inzerillo\'s right-hand man, became head of its mandamento in the early 1980s after switching to the Corleonesi.',[ev('wp-montalto',note=NF)])
org(ds,'partinico-family','Partinico family','Famiglia di Partinico','partinico','Historic family of Partinico, west of Palermo, led for decades by Antonino "Nenè" Geraci, a Commission member from the mid-1970s and an ally of the Corleonesi.',[ev('wp-geraci',note=NF)])
org(ds,'trapani-family','Trapani family','Famiglia di Trapani','trapani','Family and mandamento of the city of Trapani. Vincenzo Virga took it over in 1982 after the murder of Salvatore Minore.',[ev('wp-virga',note=NF)])
event(ds,'trial-of-the-114','Trial of the 114 (Catanzaro)','1968-12-22','catanzaro' if any(l['id']=='catanzaro' for l in ds.d['locations']) else None,'verdict',
 'Mass trial in Catanzaro of mafiosi indicted after the First Mafia War and the Ciaculli bomb, on the investigation of judge Cesare Terranova. Most defendants were acquitted or received light sentences; Pietro Torretta (27 years) and Angelo La Barbera (22 years) were among the few given heavy terms.',
 'corroborated',[ev('wp-torretta',note='Cites The New York Times, 24 December 1968; Dickie, Cosa Nostra (2004), p. 325.'),ev('wp-angelo-la-barbera',note='Cites The New York Times, 24 December 1968.')],
 [part('pietro-torretta','sentenced to 27 years','judicial'),part('angelo-la-barbera','sentenced to 22 years','judicial'),part('salvatore-greco-the-engineer','10-year term in absentia reported without a footnote','corroborated','No footnote in the article.'),part('cesare-terranova','investigating judge','corroborated')],
 ['cosa-nostra'],finding='Sentences reported by The New York Times, 24 December 1968.',approx=True)
event(ds,'murder-manzella','Murder of Cesare Manzella','1963-04-26','cinisi','murder',
 'Cesare Manzella, head of the Cinisi family and an ally of the Grecos, was killed by a car bomb on his estate during the First Mafia War.',
 'corroborated',[ev('wp-manzella',note='Cites Lewis, The Honoured Society; Dickie, Cosa Nostra (2004).')],[part('cesare-manzella','victim','corroborated')],['cosa-nostra','cinisi'])
addpart('first-mafia-war','cesare-manzella','killed by car bomb, April 1963','corroborated')

# Torretta
s='wp-torretta'
promote('pietro-torretta','Palermo boss of the "new Mafia"',['cosa-nostra'],
 'Palermo mafioso, probably the son of a mafioso named in the 1898–1900 Sangiorgi reports, and once a member of Salvatore Giuliano\'s band. In the First Mafia War he sided with the La Barbera brothers against the Grecos and was first suspected of the Ciaculli car bomb, later attributed to Michele Cavataio. Arrested in 1964, he received one of the few heavy sentences at the 1968 Catanzaro trial and died in custody on Asinara in 1975.',
 [fact('1948','First arrested, for extortion; released for lack of evidence.','corroborated',[ev(s,note='Cites The New York Times, 10 February 1964.')]),
  fact('1963','Sided with the La Barbera brothers in the First Mafia War; he and Tommaso Buscetta ambushed two enemies at his house.','corroborated',[ev(s,note='Cites Dickie, Cosa Nostra (2004), p. 314.')],event='first-mafia-war'),
  fact('1964-02-09','Arrested.','corroborated',[ev(s,note='Cites The New York Times, 10 February 1964.')]),
  fact('1967','Charged with 14 killings in the indictment of 121 defendants.','official',[ev(s,note='Cites The New York Times, 17 November 1967.')],approx=True),
  fact('1968-12','Sentenced to 27 years at the Catanzaro trial.','judicial',[ev(s,note='Cites The New York Times, 24 December 1968.')],finding='27 years\' imprisonment, Catanzaro (first instance).',event='trial-of-the-114'),
  fact('1970','Released on bail pending appeal and sent into internal exile at Cittadella.','corroborated',[ev(s,note='Cites The New York Times, 11 June 1970.')]),
  fact('1975-10-03','Died of kidney failure on Asinara.','corroborated',[ev(s,note='Cites La Stampa, 4 October 1975; ABC, 7 October 1975.')])],
 ['The article does not name his family or post'])
rel(ds,A,'ally','pietro-torretta','angelo-la-barbera','corroborated',[ev(s,note='Cites Servadio (1976), p. 179.')],'1962','1963')
rel(ds,A,'associate','tommaso-buscetta','pietro-torretta','corroborated',[ev(s,note='Cites Dickie (2004), p. 314.')],'1963')
addpart('first-mafia-war','pietro-torretta','sided with the La Barberas','corroborated')

# Manzella
s='wp-manzella'
promote('cesare-manzella','Boss of Cinisi; member of the first Commission',['cosa-nostra','cinisi','commission'],
 'Head of the Cinisi family, with Gaetano Badalamenti as his deputy, and a member of the first Commission. Expelled from the United States in 1947, he was also president of Catholic Action in Cinisi. A co-financer of the heroin shipment at the root of the First Mafia War, he was killed by a car bomb in April 1963. He was an uncle by marriage of Peppino Impastato.',
 [fact('1947','Expelled by US authorities.','corroborated',[ev(s,note=NF)]),
  fact('1958','Member of the first Commission.','corroborated',[ev(s,note=NF)],approx=True),
  fact('1962','Co-financed, with the Grecos and the La Barberas, the heroin shipment whose disputed weight led to the First Mafia War.','corroborated',[ev(s,note=NF)],approx=True),
  fact('1963-04-26','Killed by a car bomb.','corroborated',[ev(s,note='Cites Lewis, The Honoured Society; Dickie, Cosa Nostra (2004).')],event='murder-manzella')],
 ['Page numbers for Shawcross & Young, Lewis and Dickie are not stated'])
hr('deputy','gaetano-badalamenti','cinisi','corroborated',[ev(s,note='Cites Shawcross & Young, Men of Honour (1987).')],end='1963-04-26',role='Deputy to Cesare Manzella',rank='underboss')
hr('member','cesare-manzella','commission','corroborated',[ev(s,note=NF)],'1958','1963-04-26',role='Member of the first Commission',rank='capomandamento',sa=True)

# Gaetano Riina
s='wp-gaetano-riina'
promote('gaetano-riina','Brother of Totò Riina; Corleonesi consigliere',['cosa-nostra','corleonesi','mazara-family'],
 'Elder brother of Totò Riina, injured as a boy in the 1943 explosion that killed their father and younger brother. From the 1970s he lived in Mazara del Vallo as a partner of Mariano Agate; in 1985 judge Alberto Giacomelli ordered his villa there confiscated, and Giacomelli was murdered in 1988. Arrested in 2011 for Mafia association, he was released to house arrest in 2021 and died in Mazara in 2024.',
 [fact('1943','Injured in a bomb explosion that killed his father Giovanni and brother Francesco.','corroborated',[ev(s,note='Cites Virgilio.it, 24 February 2024.')]),
  fact('1982','Appointed consigliere of the Corleonesi.','corroborated',[ev(s,note=NF)]),
  fact('1985-01-28','Judge Alberto Giacomelli ordered the confiscation of his villa and land in Mazara del Vallo.','official',[ev(s,note='Cites La Repubblica, 10 September 2009; RaiNews, 19 July 2017.')]),
  fact('2011-07-01','Arrested with two grandsons after two years of Carabinieri wiretaps, accused of Mafia association.','corroborated',[ev(s,note='Cites UPI and La Repubblica, 1 July 2011.')]),
  fact('2021-04-21','Released to house arrest in Trapani province.','corroborated',[ev(s,note='Cites TG24 Sky; PalermoToday, 21 April 2021.')]),
  fact('2024-02-22','Died in Mazara del Vallo, aged 90.','corroborated',[ev(s,note=NF)])],
 ['The court and length of his Mafia-association sentence are not given'])
hr('consigliere','gaetano-riina','corleonesi','corroborated',[ev(s,note=NF)],'1982',role='Consigliere',rank='consigliere')
rel(ds,F,'sibling','gaetano-riina','salvatore-riina','corroborated',[ev(s,note='Cites swissinfo.ch and The Telegraph, 1 July 2011.')])
rel(ds,A,'associate','gaetano-riina','mariano-agate','corroborated',[ev(s,note='Cites La Repubblica, 6 July 1993.')],'1975',sa=True)

# Virga
s='wp-virga'
promote('vincenzo-virga','Boss of the Trapani mandamento',['cosa-nostra','trapani-family'],
 'Took over the Trapani family and mandamento in 1982 after Salvatore Minore was murdered. One of Bernardo Provenzano\'s trusted men after Riina\'s arrest, he was a fugitive from 1994 until his capture near Trapani in 2001. He was convicted of ordering the 1985 Pizzolungo bombing, which killed a mother and her twin sons.',
 [fact('1982','Became boss of the Trapani family and mandamento after Salvatore Minore\'s murder.','corroborated',[ev(s,note=NF)]),
  fact('1994','Became a fugitive, sought for the murders of judge Alberto Giacomelli and journalist Mauro Rostagno; he was later acquitted of both.','corroborated',[ev(s,note='Cites CNN, 21 February 2001; La Repubblica, 10 September 2009.')]),
  fact('2001-02-21','Arrested in a remote cottage near Trapani.','corroborated',[ev(s,note='Cites La Repubblica, 21 February 2001; BBC News, 22 February 2001.')]),
  fact('2002','Convicted, with Totò Riina and Balduccio Di Maggio, of ordering the 1985 Pizzolungo bombing; the sentence was confirmed in 2004.','judicial',[ev(s,note='Cites La Repubblica, 30 May 2004.')],finding='Convicted of ordering the Pizzolungo bombing; confirmed 2004 (court not named in the source).')],
 ['His life sentence is stated without date or footnote','His membership of Provenzano\'s directorate is cited to Oliva & Palazzolo (2001) without a date'])
hr('boss','vincenzo-virga','trapani-family','corroborated',[ev(s,note=NF)],'1982','2001-02-21',role='Boss and capomandamento',rank='capomandamento')
hr('boss','salvatore-minore','trapani-family','corroborated',[ev(s,note=NF)],end='1982-11-20',role='Boss',rank='boss')
rel(ds,S,'succeeded','salvatore-minore','vincenzo-virga','corroborated',[ev(s,note=NF)],'1982',notes='Virga took over Trapani after Minore\'s murder.')
rel(ds,A,'ally','vincenzo-virga','bernardo-provenzano','corroborated',[ev(s,note='Cites La Repubblica, 21 February 2001.')],'1993',sa=True)

# Greco the Engineer
s='wp-greco-engineer'
promote('salvatore-greco-the-engineer','Ciaculli Greco; fugitive since 1963 ("the Engineer")',['cosa-nostra','ciaculli-greco'],
 'Cousin of Salvatore "Ciaschiteddu" Greco and one of the Greco leaders in the First Mafia War. After the Ciaculli car bomb of 1963 he went on the run and was never caught: sentenced in his absence at Catanzaro in 1968, he never served time, and police in 2001 overheard a boss saying he was still alive. His date of death is unknown.',
 [fact('1946','His father Pietro Greco was killed in a feud between Greco factions in Ciaculli and Croceverde Giardini.','corroborated',[ev(s,note=NF)]),
  fact('1952','A six-kilogram heroin load sent to him by Frank Coppola was intercepted at Alcamo.','corroborated',[ev(s,note=NF)]),
  fact('1963','Went on the run after the Ciaculli car bomb and remained a fugitive.','corroborated',[ev(s,note=NF)],event='ciaculli-massacre'),
  fact('1968','The article reports a 10-year term imposed in his absence at the Catanzaro trial, without a footnote; he never served it.','corroborated',[ev(s,note=NF)],event='trial-of-the-114'),
  fact('2001','Police overheard boss Giuseppe Guttadauro suggesting he was still alive.','corroborated',[ev(s,note='Cites La Repubblica, 2 April 2003.')])],
 ['Death unknown; Interpol placed him in Lebanon, other sources in Venezuela'],aliases=[{'name':'l\'ingegnere','evidence':[ev(s)]},{'name':'Totò il lungo','evidence':[ev(s)]}])
rel(ds,F,'cousin','salvatore-greco-ciaschiteddu','salvatore-greco-the-engineer','corroborated',[ev(s)])
hr('member','salvatore-greco-the-engineer','ciaculli-greco','corroborated',[ev(s,note=NF)],role='Leader alongside his cousin',rank='member')
addpart('first-mafia-war','salvatore-greco-the-engineer','Greco leader','corroborated')

# Montalto
s='wp-montalto'
promote('salvatore-montalto','Capomandamento of Villabate',['cosa-nostra','villabate-family','corleonesi'],
 'Villabate mafioso who started as Salvatore Inzerillo\'s right-hand man and switched to the Corleonesi, taking part in killing Inzerillo and his brother Santo. Head of the Villabate mandamento from the early 1980s, he was blamed for the "triangle of death" killings of August 1982 and was arrested that November in a raid led by Ninni Cassarà. He was released with terminal cancer shortly before he died in 2012.',
 [fact('1981','Switched from Inzerillo to the Corleonesi in the Second Mafia War.','corroborated',[ev(s,note=NF)],event='second-mafia-war'),
  fact('1982-08','Carried out three murders in the "triangle of death" (Altavilla Milicia, Casteldaccia, Bagheria).','corroborated',[ev(s,note=NF)]),
  fact('1982-11-07','Arrested in a raid led by Ninni Cassarà.','corroborated',[ev(s,note=NF)]),
  fact('2012-04-04','Died in Milan, days after release from prison on health grounds.','corroborated',[ev(s,note='Cites 19luglio1992.org (Pippo Giordano); La Repubblica, 10 April 2012.')])],
 ['The Italian article is largely unfootnoted; his Maxi Trial life sentence is recorded from the Maxi Trial article'])
hr('boss','salvatore-montalto','villabate-family','corroborated',[ev(s,note=NF)],'1981','1982-11-07',role='Capomandamento',rank='capomandamento',sa=True)
rel(ds,A,'betrayal','salvatore-montalto','salvatore-inzerillo','corroborated',[ev(s,note=NF)],'1981',notes='Inzerillo\'s right-hand man who switched to the Corleonesi.')

# Geraci
s='wp-geraci'
promote('nene-geraci','Boss of Partinico; Commission member ("il vecchio")',['cosa-nostra','partinico-family','commission','corleonesi'],
 'Patriarch of the Partinico family and a Commission member from the mid-1970s, allied with the Corleonesi; Buscetta said he looked after Totò Riina while Riina was a fugitive in Partinico. In 1995–2002 he received a string of life sentences as a Commission member, for the murders of dalla Chiesa, Mattarella, La Torre, Terranova and Chinnici and for the Capaci bombing. He died at home in Partinico in 2007.',
 [fact('1995-03-18','Sentenced to life, with other Commission members, for the murders of Carlo Alberto dalla Chiesa, Boris Giuliano and Paolo Giaccone and the circonvallazione massacre.','judicial',[ev(s,note='Cites Corriere della Sera, 18 March 1995.')],finding='Life imprisonment.',event='murder-dalla-chiesa'),
  fact('1995-04-12','Sentenced to life for the political murders of Piersanti Mattarella, Pio La Torre and Michele Reina.','judicial',[ev(s,note='Cites La Repubblica, 13 April 1995.')],finding='Life imprisonment.',event='murder-mattarella'),
  fact('1997-06','Sentenced to life for the murder of Cesare Terranova.','judicial',[ev(s,note='Cites Corriere della Sera, 4 June 1997.')],finding='Life imprisonment.',event='murder-terranova'),
  fact('1997-09-26','Sentenced to life for the Capaci bombing.','judicial',[ev(s,note='Cites La Repubblica, 27 September 1997; Fondazione Falcone.')],finding='Life imprisonment (Capaci, first instance).',event='capaci-bombing'),
  fact('2002-06','Sentenced to life by the Caltanissetta Corte d\'Assise for the Chinnici bombing; confirmed on appeal and by the Cassation in November 2003.','judicial',[ev(s,note='Cites La Repubblica, 26 June 2002 and 22 November 2003; Adnkronos, 21 November 2003.')],finding='Life imprisonment, final November 2003.',event='murder-chinnici'),
  fact('2007-02-06','Died at home in Partinico, aged 90.','corroborated',[ev(s,note='Cites La Repubblica, February 2007.')])],
 ['Commission seat (mid-1970s) and the Riina hideout claim have no footnote'],aliases=[{'name':'il vecchio','evidence':[ev(s)]}])
P['nene-geraci']['name']='Antonino "Nenè" Geraci' if P['nene-geraci']['name']=='Nenè Geraci' else P['nene-geraci']['name']
hr('boss','nene-geraci','partinico-family','corroborated',[ev(s,note=NF)],role='Boss of the historic Partinico family',rank='capomandamento')
hr('member','nene-geraci','commission','corroborated',[ev(s,note=NF)],'1975',role='Capomandamento, Partinico',rank='capomandamento',sa=True)
for e,r in [('murder-dalla-chiesa','convicted (Commission)'),('murder-mattarella','convicted (Commission)'),('murder-terranova','convicted (Commission)'),('capaci-bombing','convicted'),('murder-chinnici','convicted')]: addpart(e,'nene-geraci',r,'judicial')

# Antonino Madonia
s='wp-nino-madonia'
promote('antonino-madonia','Regent of Resuttana; Corleonesi killer',['cosa-nostra','resuttana-family','corleonesi'],
 'Eldest son of Francesco Madonia and one of the killers Totò Riina relied on in the Second Mafia War. Sentenced to 15 years at the Maxi Trial, he was released after a year and made regent of Resuttana for his imprisoned father. Arrested again in December 1989 with a ledger of about 150 businesses paying protection money, he has since received several life sentences, most recently in 2021 for the 1989 murder of police officer Antonino Agostino and his wife.',
 [fact('1971','Arrested with his father after about 400 sticks of dynamite were found on the family estate.','corroborated',[ev(s,note='Cites PalermoToday, 16 March 2020; La Repubblica, 29 May 1992.')]),
  fact('1981','Named as responsible for the killings of Stefano Bontade, Salvatore Inzerillo and Rosario Riccobono in the Second Mafia War.','alleged',[ev(s,note='Cites L\'Unità, 10 March 1993, p. 9.')],event='second-mafia-war'),
  fact('1987-05','Arrested with his father and brother Giuseppe.','corroborated',[ev(s,note='Cites La Repubblica, 31 December 1989.')]),
  fact('1988','Released; Riina made him regent of the Resuttana mandamento in place of his father.','corroborated',[ev(s,note=NF)],approx=True),
  fact('1989-12','Arrested in Via Mariano D\'Amelio with an extortion ledger listing about 150 businesses.','corroborated',[ev(s,note='Cites Stille, Excellent Cadavers, pp. 346–47; La Repubblica, 10 April 1993.')]),
  fact('2021-03-19','Sentenced to life by the Palermo GUP for the 1989 murders of police officer Antonino Agostino and his wife Ida Castelluccio.','judicial',[ev(s,note='Cites Il Fatto Quotidiano and AGI, 19 March 2021.')],finding='Life imprisonment, GUP of Palermo (abbreviated trial).')],
 ['The article says he received seven life sentences, without a footnote','His roles in the dalla Chiesa, Chinnici and Cassarà murders are listed without footnotes; the Mattarella attribution was never tried'])
hr('boss','antonino-madonia','resuttana-family','corroborated',[ev(s,note=NF)],'1988','1989-12',role='Regent for his imprisoned father',rank='regent',sa=True)
rel(ds,F,'parent','francesco-madonia','antonino-madonia','corroborated',[ev(s),ev('wp-francesco-madonia')])
addpart('second-mafia-war','antonino-madonia','killer, per the article','alleged')

# Michelangelo La Barbera
s='wp-michelangelo-la-barbera'
promote('michelangelo-la-barbera','Capomandamento of Passo di Rigano–Boccadifalco; Commission member',['cosa-nostra','passo-di-rigano','commission','corleonesi'],
 'Boccadifalco mafioso who sided with the Corleonesi in the Second Mafia War with his cousin Salvatore Buscemi, then succeeded him at the head of the Passo di Rigano–Boccadifalco mandamento and on the Commission. Arrested in December 1994, he received life sentences for the Capaci bombing, the murder of Salvo Lima, Via D\'Amelio and the 1983 killing of Carabinieri captain Mario D\'Aleo. He was acquitted of the Pecorelli murder.',
 [fact('1981','Sided with the Corleonesi; with his cousin Salvatore Buscemi he killed Calogero Di Maggio and Santo Inzerillo.','corroborated',[ev(s,note='Cites La Repubblica, 6 October 2002.')],event='second-mafia-war'),
  fact('1994-12-04','Arrested after eight months on the run.','corroborated',[ev(s,note='Cites La Repubblica, 4 December 1994.')]),
  fact('1997-09-26','Sentenced to life for the Capaci bombing.','judicial',[ev(s,note='Cites La Repubblica, 27 September 1997; Fondazione Falcone.')],finding='Life imprisonment (Capaci, first instance).',event='capaci-bombing'),
  fact('1998-07-15','Sentenced to life for the murder of Salvo Lima.','judicial',[ev(s,note='Cites Corriere della Sera, 16 July 1998.')],finding='Life imprisonment (Lima murder).',event='murder-lima'),
  fact('1999-12','Sentenced to life in the Borsellino ter trial.','judicial',[ev(s,note='Cites La Repubblica, 9 December 1999.')],finding='Life imprisonment (Via D\'Amelio, Borsellino ter).',event='via-damelio-bombing'),
  fact('2002-11-17','Acquitted of being one of the gunmen in the 1979 murder of journalist Mino Pecorelli.','judicial',[ev(s,note='Cites La Repubblica, 17 November 2002; Corriere della Sera, 18 November 2002.')],finding='Acquitted (Pecorelli murder).'),
  fact('2005-04-20','The Court of Cassation made final his life sentence in the "Tempesta" trial, covering the 1983 murder of Captain Mario D\'Aleo and two Carabinieri.','judicial',[ev(s,note='Cites La Repubblica, 21 April 2005.')],finding='Life imprisonment, final (Court of Cassation).')],
 ['His Commission seat and role in the 1991–92 decisions have no footnote'])
hr('boss','michelangelo-la-barbera','passo-di-rigano','corroborated',[ev(s,note=NF)],end='1994-12-04',role='Capomandamento, Passo di Rigano–Boccadifalco, after his cousin Salvatore Buscemi',rank='capomandamento')
for e,r in [('capaci-bombing','convicted'),('murder-lima','convicted'),('via-damelio-bombing','convicted')]: addpart(e,'michelangelo-la-barbera',r,'judicial')
ds.save(); print('ok')
