import sys,json; sys.path.insert(0,'/home/user/omerta/scripts/cards')
from lib import *
exec(open('/home/user/omerta/scripts/cards/_common.py').read())
for sid,t,pg in [('wp-gg-gambino','Giuseppe Giacomo Gambino','Giuseppe_Giacomo_Gambino'),('wp-giovanni-inzerillo','Giovanni Inzerillo','Giovanni_Inzerillo'),
  ('wp-capizzi','Benedetto Capizzi','Benedetto_Capizzi'),('wp-guttadauro','Giuseppe Guttadauro','Giuseppe_Guttadauro'),('wp-prestifilippo','Mario Prestifilippo','Mario_Prestifilippo')]: src(sid,t,pg,'en')
event(ds,'operation-perseo','Operation Perseo','2008-12-16','palermo','arrest',
 'Police arrested 94 mafiosi in the Palermo area to stop an attempt to rebuild the Commission, with Benedetto Capizzi nominated to head it. Many of those arrested had recently been released from prison on health grounds. Gaetano Lo Presti killed himself in prison hours after his arrest.',
 'corroborated',[ev('wp-capizzi',note='Cites La Repubblica, 16 December 2008; The Independent, 17 and 18 December (article dated 2009).')],
 [part('benedetto-capizzi','arrested; nominated to head the new Commission','corroborated'),part('gaetano-lo-presti','arrested; killed himself in prison','corroborated')],['cosa-nostra','commission'])

s='wp-gg-gambino'
promote('giuseppe-giacomo-gambino','Capomandamento of San Lorenzo; Commission member; Riina\'s deputy',['cosa-nostra','san-lorenzo-family','commission','corleonesi'],
 'Head of the San Lorenzo mandamento, known as "u tignusu" (the bald one), who sat on the Commission and was Totò Riina\'s deputy from the 1970s. In the Second Mafia War he belonged to the Corleonesi "death squad" with Prestifilippo, Marchese, Puccio, Lucchese, Pino Greco and Nino Madonia. He was jailed in 1986 and succeeded by Mariano Tullio Troia; he died by suicide in San Vittore prison in Milan in 1996.',
 [fact('1981','Member of the Corleonesi "death squad" in the Second Mafia War.','corroborated',[ev(s,note=NF)],approx=True,event='second-mafia-war'),
  fact('1982-11','Took part in the strangling of Rosario Riccobono, according to the article.','corroborated',[ev(s,note=NF)],event='riccobono-massacre'),
  fact('1994-04-11','Named in a Caltanissetta custody order as head of San Lorenzo and Commission member.','official',[ev(s,note='Cites Tribunale di Caltanissetta, GIP, ordinanza di custodia cautelare, 11 April 1994.')]),
  fact('1996-11-30','Died by suicide in San Vittore prison, Milan.','corroborated',[ev(s,note='Cites Corriere della Sera, 2 December 1996.')])],
 ['Dates of arrest and sentences not given','Involvement in the Falcone, Borsellino, Lima and Grassi murders is stated without footnote'],aliases=[{'name':'U tignusu','evidence':[ev(s)]}])
hr('boss','giuseppe-giacomo-gambino','san-lorenzo-family','corroborated',[ev(s,note='Cites the Caltanissetta custody order, 11 April 1994.')],end='1986',role='Capomandamento',rank='capomandamento')
hr('member','giuseppe-giacomo-gambino','commission','corroborated',[ev(s,note='Cites the Caltanissetta custody order, 11 April 1994.')],end='1986',role='Seat for San Lorenzo',rank='capomandamento')
rel(ds,A,'ally','giuseppe-giacomo-gambino','salvatore-riina','corroborated',[ev(s,note=NF)],notes='Riina\'s deputy from the 1970s; the two often travelled together.')
for x in ['mario-prestifilippo','vincenzo-puccio','giuseppe-lucchese','giuseppe-greco-scarpuzzedda','antonino-madonia','filippo-marchese']:
    rel(ds,A,'co-conspirator','giuseppe-giacomo-gambino',x,'corroborated',[ev(s,note=NF)],'1981',sa=True,notes='Members of the same Corleonesi "death squad" in the Second Mafia War.')
addpart('riccobono-massacre','giuseppe-giacomo-gambino','took part, according to the article (no footnote)','corroborated')

s='wp-giovanni-inzerillo'
promote('giovanni-inzerillo','Son of Salvatore Inzerillo; returned from New York to Passo di Rigano',['cosa-nostra','passo-di-rigano','american-mafia'],
 'Born in Brooklyn, son of the Passo di Rigano boss Salvatore Inzerillo, who was killed on Riina\'s orders in 1981. After the Second Mafia War, relatives in the Gambino family arranged refuge in the United States for the surviving Inzerillos, the "scappati", on condition they never return to Sicily. He returned in 2000, living in his father\'s house in Passo di Rigano as a builder, and was arrested in Operation Old Bridge in February 2008.',
 [fact('1981','After his father\'s murder, the family went into exile in the United States under a deal arranged through Gambino relatives, on condition they never return.','corroborated',[ev(s,note='Cites DNI Open Source Center, 19 November 2007; Time, 5 November 2007.')],event='second-mafia-war'),
  fact('2000','Returned to Palermo.','corroborated',[ev(s,note=NF)]),
  fact('2008-02-07','Arrested in Operation Old Bridge.','corroborated',[ev(s,note='Cites La Repubblica, 7 February 2008.')],event='operation-old-bridge')],
 ['Outcome of the Old Bridge case for him not given'])
rel(ds,F,'parent','salvatore-inzerillo','giovanni-inzerillo','corroborated',[ev(s,note=NF)])
addpart('operation-old-bridge','giovanni-inzerillo','arrested','corroborated')

s='wp-capizzi'
promote('benedetto-capizzi','Villagrazia boss; nominated to head a rebuilt Commission (2008)',['cosa-nostra','santa-maria-di-gesu'],
 'Mafia boss of the Villagrazia area of Palermo. In December 2008 police arrested him with 93 others in Operation Perseo, which they said had stopped an attempt to rebuild the Commission with Capizzi at its head. In 2010 he received 30 years for his part in the murder of the boy Giuseppe Di Matteo. He died in hospital in 2023.',
 [fact('2008-12-16','Arrested in Operation Perseo; police said he had been nominated to head a new Commission.','corroborated',[ev(s,note='Cites La Repubblica, 16 December 2008; The Independent.')],event='operation-perseo'),
  fact('2010-03-31','Sentenced to 30 years for his role in the murder of Giuseppe Di Matteo.','judicial',[ev(s,note='Cites La Repubblica, 31 March 2010.')],finding='30 years\' imprisonment.',event='murder-di-matteo'),
  fact('2023-09-12','Died in hospital, aged 79.','corroborated',[ev(s,note='Cites MilanoToday.')])],
 ['His family is placed only as "Villagrazia area"; the link to the Santa Maria di Gesù mandamento is not stated in the source'])
hr('boss','benedetto-capizzi','santa-maria-di-gesu','corroborated',[ev(s,note=NF)],role='Boss in the Villagrazia area',rank='boss')
addpart('murder-di-matteo','benedetto-capizzi','sentenced to 30 years (2010)','judicial')

s='wp-guttadauro'
promote('giuseppe-guttadauro','Surgeon; regent of the Brancaccio mandamento',['cosa-nostra','brancaccio-family'],
 'Palermo surgeon who became regent of the Brancaccio mandamento after Gaspare Spatuzza\'s arrest in 1998; Antonino Giuffrè described him as an ally of Provenzano against Riina\'s violent strategy. His villa was a meeting point for mafiosi, professionals and politicians. Bugs in his home recorded talk of political appointments and of Mafia funding for Salvatore Cuffaro\'s 2001 campaign; the leak of the bug led to the "moles" case in which Cuffaro was convicted. Arrested in 2002, he was released in 2012 and arrested again in 2022.',
 [fact('1998','Became regent of Brancaccio after Spatuzza\'s arrest.','corroborated',[ev(s,note=NF)],approx=True),
  fact('2002-11','Arrested; a further warrant followed in Operation Ghiaccio on 6 December 2002.','corroborated',[ev(s,note='Cites La Sicilia, 6 December 2002; ABC News, 7 December 2002.')]),
  fact('2003','Learned his home was bugged from a doctor who said Cuffaro had warned him; the leak led to the inquiry into Cuffaro.','corroborated',[ev(s,note='Cites The Guardian, 3 September 2004; The Independent, 28 June 2003.')],approx=True),
  fact('2012-03-02','Released after serving a sentence of 13 years and four months, with 800 days off for good behaviour.','corroborated',[ev(s,note='Cites La Repubblica, 3 March 2012.')]),
  fact('2022-02','Arrested with his son Mario Carlo and placed under house arrest.','corroborated',[ev(s,note='Cites PalermoToday.')])],
 ['Court and date of his 13-year sentence not given'])
hr('boss','giuseppe-guttadauro','brancaccio-family','corroborated',[ev(s,note=NF)],'1998','2002-11',role='Regent of the mandamento',rank='regent',sa=True)
rel(ds,S,'succeeded','gaspare-spatuzza','giuseppe-guttadauro','corroborated',[ev(s,note=NF)],'1998',sa=True,notes='Regent of Brancaccio after Spatuzza\'s arrest.')
rel(ds,A,'ally','giuseppe-guttadauro','bernardo-provenzano','testimony',[ev(s,note='Cites Longrigg, Boss of Bosses (2008), p. 168, reporting Antonino Giuffrè.')])
rel(ds,A,'associate','giuseppe-guttadauro','salvatore-cuffaro','corroborated',[ev(s,note='Cites The Guardian, 3 September 2004.')],notes='Recorded describing Mafia funding of Cuffaro\'s 2001 campaign; Cuffaro was later convicted in the "moles" case.')

s='wp-prestifilippo'
promote('mario-prestifilippo','Ciaculli killer; briefly head of the Ciaculli family',['cosa-nostra','ciaculli-greco','corleonesi'],
 'Hitman of the Corleonesi "death squad" under Michele Greco in the Second Mafia War, involved in murders in 1981–82. He briefly led the Ciaculli family after Pino Greco was killed in 1985. A fugitive tried in absentia at the Maxi Trial, he was shot dead by two gunmen in Bagheria in September 1987 while riding a motorbike between hiding places.',
 [fact('1981','Hitman in the Corleonesi death squad during the Second Mafia War.','corroborated',[ev(s,note=NF)],approx=True,event='second-mafia-war'),
  fact('1985','Briefly led the Ciaculli family after Giuseppe Greco was killed.','corroborated',[ev(s,note=NF)],approx=True),
  fact('1987-09-29','Shot dead in Bagheria by two gunmen with a shotgun and an AK-47 while riding a motorbike.','corroborated',[ev(s,note='Cites Stille, Excellent Cadavers (1995), pp. 200–01.')])],
 ['Birth date has no footnote','Maxi Trial outcome for him not given (he died during the trial)'])
P['mario-prestifilippo']['died']={'date':'1987-09-29','place':'bagheria','evidence':[ev(s,note='Cites Stille (1995), pp. 200–01.')]}
hr('boss','mario-prestifilippo','ciaculli-greco','corroborated',[ev(s,note=NF)],'1985','1987-09-29',role='Briefly head of the family',rank='boss',sa=True)
rel(ds,S,'succeeded','giuseppe-greco-scarpuzzedda','mario-prestifilippo','corroborated',[ev(s,note=NF)],'1985',sa=True)
ds.save(); print('ok')
