import sys,json; sys.path.insert(0,'/home/user/omerta/scripts/cards')
from lib import *
exec(open('/home/user/omerta/scripts/cards/_common.py').read())
for sid,t,pg in [('wp-filippo-marchese','Filippo Marchese','Filippo_Marchese'),('wp-salamone','Antonio Salamone','Antonio_Salamone'),('wp-rotolo','Antonino Rotolo','Antonino_Rotolo'),
  ('wp-spera','Benedetto Spera','Benedetto_Spera'),('wp-motisi','Giovanni Motisi','Giovanni_Motisi')]: src(sid,t,pg,'en')
loc(ds,'corso-dei-mille','Corso dei Mille',13.3790,38.1050,'district','palermo')
loc(ds,'pagliarelli','Pagliarelli',13.3330,38.0960,'district','palermo')
org(ds,'corso-dei-mille-family','Corso dei Mille family','Famiglia di Corso dei Mille','corso-dei-mille','Family of the Corso dei Mille district of Palermo, called by La Repubblica in 1984 "the most ferocious of the clans". Under Filippo Marchese it ran the "room of death" on Piazza Sant\'Erasmo, where about 100 people were killed for the Corleonesi during the Second Mafia War.',[ev('wp-filippo-marchese',note='Cites La Repubblica, 20 October 1984; the Dell\'Utri ruling, 11 December 2004.')])
org(ds,'pagliarelli-family','Pagliarelli family','Famiglia di Pagliarelli','pagliarelli','Family and mandamento of the Pagliarelli district of Palermo, traditionally controlled by the Motisi. Buscetta named it as one of the three Palermo families that dominated heroin trafficking around 1980. Antonino Rotolo led the mandamento from 2002 until Operation Gotha in 2006.',[ev('wp-rotolo',note='Cites Paoli, Mafia Brotherhoods (2003); Giornale di Sicilia, 17 February 2009.'),ev('wp-motisi',note='Cites Giornale di Sicilia, 17 February 2009.')])
org(ds,'belmonte-mezzagno-family','Belmonte Mezzagno family','Famiglia di Belmonte Mezzagno','belmonte-mezzagno','Family and mandamento of Belmonte Mezzagno, south of Palermo, led by Benedetto Spera, a Commission member allied with the Corleonesi and later one of Provenzano\'s trusted men.',[ev('wp-spera',note=NF)])
event(ds,'operation-gotha','Operation Gotha','2006-06-20','palermo','arrest',
 'Police executed 52 warrants against the leadership of Palermo\'s Cosa Nostra, two months after Bernardo Provenzano\'s arrest. Antonino Rotolo, one of Provenzano\'s deputies in Palermo, was among those arrested; wiretaps showed his plans against the Lo Piccolos over the return of the Inzerillo family.',
 'corroborated',[ev('wp-rotolo',note='Cites ITALY Magazine; The Guardian and Corriere della Sera, 21 June 2006.')],[part('antonio-rotolo','arrested','corroborated'),part('antonino-cina','arrested; part of Rotolo\'s triumvirate','corroborated')],['cosa-nostra','pagliarelli-family'])

s='wp-filippo-marchese'
promote('filippo-marchese','Boss of Corso dei Mille; ran the "room of death"',['cosa-nostra','corso-dei-mille-family','corleonesi'],
 'Boss of the Corso dei Mille family, closely tied to the Grecos of Ciaculli, who ran the "room of death" near Piazza Sant\'Erasmo where about 100 people were killed for the Corleonesi in the Second Mafia War. The informant Vincenzo Sinagra, who worked for him there, later testified at the Maxi Trial. Marchese was himself strangled in September 1982 on Riina\'s orders; the Maxi Trial sentenced him to life in absentia in 1987, unaware he was dead.',
 [fact('1981','Ran the "room of death" on Piazza Sant\'Erasmo, where about 100 people were killed during the Second Mafia War.','corroborated',[ev(s,note='Cites La Repubblica, 20 October 1984.')],event='second-mafia-war'),
  fact('1982-09','Lured to a warehouse by Salvatore Montalto and strangled by Pino Greco, Giuseppe Giacomo Gambino and others on Riina\'s orders, according to the pentito Salvatore Cucuzza.','testimony',[ev(s,note=NF)]),
  fact('1987-12-16','Sentenced to life in absentia at the Maxi Trial.','judicial',[ev(s,note='Cites Reuters, 25 May 1988; La Repubblica, 17 December 1987.')],finding='Life imprisonment in absentia (Maxi Trial, first instance).',event='maxi-trial-verdict')],
 ['The date of death (10 September 1982) comes from Wikidata; the article says only "September 1982"'])
hr('boss','filippo-marchese','corso-dei-mille-family','corroborated',[ev(s,note='Cites the Dell\'Utri ruling, 11 December 2004.')],end='1982-09',role='Boss',rank='boss')
hr('member','vincenzo-sinagra','corso-dei-mille-family','testimony',[ev(s,note=NF)],'1981','1982-08-11',role='Worked in the room of death; later an informant',rank='soldier')
rel(ds,A,'betrayal','vincenzo-sinagra','filippo-marchese','corroborated',[ev(s,note=NF)],'1982',notes='Sinagra testified at the Maxi Trial.')
rel(ds,A,'betrayal','salvatore-montalto','filippo-marchese','corroborated',[ev(s,note=NF)],'1982-09',notes='Lured him to the warehouse where he was killed.')
rel(ds,F,'relative','filippo-marchese','giuseppe-marchese','corroborated',[ev(s)],notes='Uncle and nephew.')
rel(ds,A,'betrayal','giuseppe-marchese','vincenzo-puccio','corroborated',[ev(s,note=NF)],'1989',notes='Killed Puccio in prison on Riina\'s orders.')

s='wp-salamone'
promote('antonio-salamone','Boss of San Giuseppe Jato; member of the first Commission',['cosa-nostra','san-giuseppe-jato','commission'],
 'Head of the San Giuseppe Jato family and a member of the first Commission, with Bernardo Brusca as his stand-in. After the Ciaculli bomb he moved to Brazil, then New York, where he ran pizzerias with Giuseppe Ganci, and back to São Paulo. A friend of Buscetta and Bontade, he was sentenced to 22 years at the Maxi Trial, left Italy in 1989 and died in São Paulo in 1998 without being extradited.',
 [fact('1963','Moved to São Paulo after the Ciaculli massacre.','corroborated',[ev(s,note=NF)],event='ciaculli-massacre'),
  fact('1968','Acquitted at the first Trial of the 114.','judicial',[ev(s,note=NF)],finding='Acquitted.',event='trial-of-the-114'),
  fact('1982','Reappeared publicly and returned to his place of internal exile at Sacile.','corroborated',[ev(s,note='Cites Stille, Excellent Cadavers (1995), p. 117.')]),
  fact('1987-12-16','Sentenced to 22 years at the Maxi Trial.','judicial',[ev(s,note='Paragraph cites Sterling, Octopus (1990), pp. 291–92; Stille (1995), p. 251.')],finding='22 years\' imprisonment (Maxi Trial, first instance).',event='maxi-trial-verdict'),
  fact('1993-04-16','Arrested in São Paulo; Brazil did not extradite him.','corroborated',[ev(s,note='Cites Supremo Tribunal Federal, March 2006.')])],
 ['His Commission seat and Pizza Connection role rest on unfootnoted text or secondary sources not yet consulted'])
hr('boss','antonio-salamone','san-giuseppe-jato','corroborated',[ev(s,note=NF)],role='Head; Bernardo Brusca stood in for him',rank='boss')
hr('member','antonio-salamone','commission','corroborated',[ev(s,note=NF)],'1958',role='Member of the first Commission',rank='capomandamento',sa=True)
rel(ds,A,'ally','antonio-salamone','tommaso-buscetta','corroborated',[ev(s,note=NF)],notes='Close friends.')
rel(ds,A,'ally','antonio-salamone','stefano-bontade','corroborated',[ev(s,note='Cites Shawcross & Young (1987), pp. 139–44.')],end='1981-04-23')
rel(ds,F,'in-law','antonio-salamone','salvatore-greco-the-engineer','corroborated',[ev(s)],notes='Salamone\'s second wife was the Engineer\'s sister.')
addpart('maxi-trial-verdict','antonio-salamone','sentenced to 22 years','judicial')

s='wp-rotolo'
promote('antonio-rotolo','Capomandamento of Pagliarelli; Provenzano\'s deputy in Palermo',['cosa-nostra','pagliarelli-family','corleonesi'],
 'Pagliarelli mafioso, once Matteo Motisi\'s underboss, whom the pentito Giuseppe Marchese named as Santo Inzerillo\'s killer in 1981. Arrested with Pippo Calò in 1985, he later obtained house arrest by feigning illness and ran the Pagliarelli mandamento from it. Provenzano\'s messages named him and Salvatore Lo Piccolo as his deputies in Palermo; he was arrested in Operation Gotha in June 2006 amid a rivalry with the Lo Piccolos over the return of the Inzerillos.',
 [fact('1981-05-26','Strangled Santo Inzerillo, according to the pentito Giuseppe Marchese.','testimony',[ev(s,note='Cites La Stampa, 20 June 2006.')],event='second-mafia-war'),
  fact('1985-05-31','Arrested with Giuseppe Calò at Calò\'s villa near Rome.','corroborated',[ev(s,note=NF)],event='arrest-calo'),
  fact('2006-04-11','After Provenzano\'s arrest, his messages identified Rotolo and Lo Piccolo as his deputies in Palermo.','corroborated',[ev(s,note='Cites The Guardian, 21 June 2006.')],event='arrest-provenzano'),
  fact('2006-06-20','Arrested in Operation Gotha.','corroborated',[ev(s,note='Cites ITALY Magazine.')],event='operation-gotha'),
  fact('2008-01-21','Sentenced to 20 years, reduced to 13 years and 2 months under an abbreviated procedure.','judicial',[ev(s,note='Cites La Repubblica, 21 January 2008.')],finding='13 years 2 months (abbreviated trial).')],
 [],aliases=[{'name':'Nino Rotolo','evidence':[ev(s)]}])
P['antonio-rotolo']['name']='Antonino Rotolo'
hr('boss','antonio-rotolo','pagliarelli-family','corroborated',[ev('wp-motisi',note='Cites Giornale di Sicilia, 17 February 2009.')],'2002','2006-06-20',role='Capomandamento',rank='capomandamento')
hr('deputy','antonio-rotolo','pagliarelli-family','corroborated',[ev(s,note=NF)],end='2002',role='Underboss to Matteo Motisi',rank='underboss')
rel(ds,A,'rival','antonio-rotolo','salvatore-lo-piccolo','corroborated',[ev(s,note='Cites The Guardian, 21 June 2006; The Independent, 21 June 2006.')],'2006',notes='Rivalry over the return of the Inzerillo family.')
rel(ds,A,'ally','antonio-rotolo','bernardo-provenzano','corroborated',[ev(s,note='Cites The Guardian, 21 June 2006.')],end='2006-04-11',notes='One of Provenzano\'s two deputies in Palermo.')
rel(ds,A,'associate','antonio-rotolo','antonino-cina','corroborated',[ev(s)],notes='Right-hand man; part of a Palermo triumvirate with Rotolo and Francesco Bonura.')
addpart('arrest-calo','antonio-rotolo','arrested with Calò','corroborated')

s='wp-motisi'
promote('giovanni-motisi','Pagliarelli boss; fugitive since 1998',['cosa-nostra','pagliarelli-family','corleonesi'],
 'Rose as one of Totò Riina\'s killers and later grew close to Provenzano. He succeeded his uncle Matteo Motisi at the head of the clan and the Pagliarelli mandamento, and was sentenced to life for the 1985 murder of police officer Beppe Montana. A fugitive since 1998, he was replaced at Pagliarelli by Antonino Rotolo in 2002.',
 [fact('1985-07-28','Police officer Beppe Montana was murdered; Motisi was later sentenced to life for it.','judicial',[ev(s,note='Cites Giornale di Sicilia, 17 February 2009.')],finding='Life imprisonment (Montana murder; date of sentence not given).'),
  fact('1998','Became a fugitive and was placed on the Interior Ministry\'s most-wanted list.','official',[ev(s,note='Cites the Interior Ministry most-wanted list.')]),
  fact('1999-12-10','Wanted internationally.','official',[ev(s,note='Cites PalermoToday, 29 April 2018.')]),
  fact('2001-03','Escaped an attempt to arrest him.','corroborated',[ev(s,note='Cites La Repubblica, 24 March 2001.')])],
 ['Still a fugitive according to the article'])
hr('boss','giovanni-motisi','pagliarelli-family','corroborated',[ev(s,note='Cites La Repubblica, 28 August 2003.')],end='2002',role='Capomandamento, after his uncle Matteo',rank='capomandamento')
rel(ds,S,'succeeded','giovanni-motisi','antonio-rotolo','corroborated',[ev(s,note='Cites Giornale di Sicilia, 17 February 2009.')],'2002')

s='wp-spera'
promote('benedetto-spera','Boss of Belmonte Mezzagno; Commission member',['cosa-nostra','belmonte-mezzagno-family','commission','corleonesi'],
 'Boss of the Belmonte Mezzagno family and mandamento, a Commission member allied with the Corleonesi and one of Provenzano\'s most trusted advisers, part of the directorate Provenzano set up after 1995. He was sentenced to life in absentia for the 1992 bombings and was arrested in January 2001 at a farmhouse in Mezzojuso, where he was due to meet Provenzano.',
 [fact('1995','Joined the directorate set up by Provenzano to run Cosa Nostra.','corroborated',[ev(s,note='Cites Reuters, 12 April 2006; Oliva & Palazzolo, L\'altra mafia (2001).')],approx=True),
  fact('2001-01','Arrested at a farmhouse in Mezzojuso, where he was due to meet Provenzano.','corroborated',[ev(s,note='Cites BBC News and La Repubblica, 30 January 2001.')])],
 ['His life sentences for the 1992 bombings are stated without a footnote or date'],
 conflicts=['Arrest date: the article text gives 20 January 2001; the cited reports are dated 30 January 2001.'])
hr('boss','benedetto-spera','belmonte-mezzagno-family','corroborated',[ev(s,note=NF)],end='2001-01',role='Boss and capomandamento',rank='capomandamento')
hr('member','benedetto-spera','commission','corroborated',[ev(s,note=NF)],end='2001-01',role='Capomandamento, Belmonte Mezzagno',rank='capomandamento')
rel(ds,A,'ally','benedetto-spera','bernardo-provenzano','corroborated',[ev(s,note='Cites BBC News, 30 January 2001.')],end='2001-01')
ds.save(); print('ok')
