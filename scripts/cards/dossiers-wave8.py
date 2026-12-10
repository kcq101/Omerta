import sys,json; sys.path.insert(0,'/home/user/omerta/scripts/cards')
from lib import *
exec(open('/home/user/omerta/scripts/cards/_common.py').read())
# NB: leonardo-vitale in the dataset is the 1941-born pentito, NOT Vito Vitale's brother Leonardo (b. 1955); never link them.
for sid,t,pg in [('wp-vito-vitale','Vito Vitale','Vito_Vitale'),('wp-giusy-vitale','Giusy Vitale','Giusy_Vitale'),('wp-troia','Mariano Tullio Troia','Mariano_Tullio_Troia'),
  ('wp-lucchese','Giuseppe Lucchese','Giuseppe_Lucchese'),('wp-farinella','Giuseppe Farinella','Giuseppe_Farinella')]: src(sid,t,pg,'en')
org(ds,'san-mauro-castelverde-family','San Mauro Castelverde family','Famiglia di San Mauro Castelverde','san-mauro-castelverde','Family of San Mauro Castelverde in the Madonie mountains, head of the Gangi–San Mauro Castelverde mandamento, whose influence reached into the province of Messina. Led for decades by Giuseppe Farinella, a Commission member close to the Corleonesi.',[ev('wp-farinella',note='Cites the DIA report for the first half of 2000.')])

s='wp-vito-vitale'
promote('vito-vitale','Boss of Partinico; Corleonesi killer',['cosa-nostra','partinico-family','corleonesi'],
 'Youngest of three Vitale brothers of Partinico, he became head of the family after his brother Leonardo\'s arrest, rising through his skill as a killer and his ties to Leoluca Bagarella; he was once described as Riina\'s heir. He took part in the kidnapping of the boy Giuseppe Di Matteo, and the Vitales fought the Geraci family, loyal to Provenzano, for control of Partinico. He was arrested on 14 April 1998.',
 [fact('1985-05-18','Arrest warrant issued for arms trafficking.','corroborated',[ev(s,note='Cites La Repubblica, "Storia di Fardazza, il killer di Cosa Nostra".')]),
  fact('1993','Took part in the kidnapping of Giuseppe Di Matteo, held for 26 months to make his father retract his testimony.','corroborated',[ev(s,note='Cites Jamieson, The Antimafia (2000), p. 217.')],approx=True,event='kidnapping-di-matteo'),
  fact('1998','Named by his sister, the pentita Giusy Vitale, as one of the "young turks" (with Brusca, Raccuglia and Messina Denaro) who wanted to set Provenzano aside.','testimony',[ev(s,note='Cites La Sicilia, 4 June 2005; ANSA, 6 April 2005.')]),
  fact('1998-04-14','Arrested; relatives, including his wife, assaulted police during his transfer to prison.','corroborated',[ev(s,note='Cites La Repubblica, 14 and 15 April 1998; New York Times, 15 April 1998.')]),
  fact(None,'The article reports a life sentence for murder in the Di Matteo case; no court or date is given, and the judgment has not been consulted.','corroborated',[ev(s,note=NF)])],
 ['Trial, court and date of the life sentence not given','His formal rank (capomandamento or family head) is not stated in the cited text'],
 aliases=[{'name':'Fardazza','evidence':[ev(s)]}])
hr('boss','vito-vitale','partinico-family','corroborated',[ev(s,note='Cites La Repubblica, "Storia di Fardazza".')],end='1998-04-14',role='Head of the family after his brother Leonardo\'s arrest',rank='boss')
rel(ds,A,'ally','vito-vitale','leoluca-bagarella','corroborated',[ev(s,note='Cites La Repubblica, "Storia di Fardazza".')])
rel(ds,A,'rival','vito-vitale','nene-geraci','corroborated',[ev(s,note='Cites La Sicilia, 4 June 2005; La Repubblica, 13 February 2008.')],notes='Struggle for control of Partinico; the Geracis were loyal to Provenzano, the Vitales backed by Riina and Bagarella.')
rel(ds,A,'rival','vito-vitale','bernardo-provenzano','testimony',[ev(s,note='Cites ANSA, 6 April 2005.')],'1998',notes='According to Giusy Vitale, the "young turks" told Provenzano to "go home and take care of your family".')
rel(ds,A,'ally','domenico-raccuglia','vito-vitale','corroborated',[ev(s,note='Cites Giornale di Sicilia, 5 October 2005.')],notes='Raccuglia sided with the Vitale clan.')
addpart('kidnapping-di-matteo','vito-vitale','took part in the kidnapping','corroborated')

s='wp-giusy-vitale'
promote('giusy-vitale','Regent of the Partinico mandamento; later a pentita',['cosa-nostra','partinico-family'],
 'Sister of the Partinico bosses Leonardo, Michele and Vito Vitale, she kept the clan running for her brothers, passing their messages and taking part in their decisions. After Vito\'s arrest in April 1998 she became regent of the mandamento, a position the court said had "never [been] seen involving a woman". Arrested in June 1998 and again in 2003, she became a state witness in February 2005; her brother Leonardo publicly disowned her.',
 [fact('1998-04','Became regent of the Partinico mandamento after Vito\'s arrest, though she could not attend Mafia meetings.','corroborated',[ev(s,note='Cites The Independent on Sunday, 3 July 2005; Principato, Narcomafie, October 2005.')]),
  fact('1998-06','Arrested.','corroborated',[ev(s,note='Cites BBC News, 26 June 1998.')]),
  fact('2002-12','Released; arrested again in March 2003 for ordering a murder.','corroborated',[ev(s,note='Cites Principato, Narcomafie, October 2005.')]),
  fact('2005-02','Became a state witness while in prison, "for the good of my children".','corroborated',[ev(s,note='Cites Corriere della Sera, 26 March 2005; The Daily Telegraph, 17 April 2005; La Repubblica, 8 April 2005.')]),
  fact('2005-07','Testified about her life in the family and her role as its head.','corroborated',[ev(s,note='Cites The Independent on Sunday, 3 July 2005.')])],
 ['Her six-year sentence is reported without a footnote or court'])
hr('boss','giusy-vitale','partinico-family','corroborated',[ev(s,note='Cites The Independent on Sunday, 3 July 2005; Narcomafie, October 2005.')],'1998-04','1998-06',role='Regent for her imprisoned brothers',rank='regent')
rel(ds,F,'sibling','giusy-vitale','vito-vitale','corroborated',[ev(s)])
rel(ds,A,'betrayal','giusy-vitale','vito-vitale','corroborated',[ev(s,note='Cites The Daily Telegraph, 17 April 2005.')],'2005-02',notes='Testified against her family as a state witness.')
rel(ds,A,'associate','giusy-vitale','leoluca-bagarella','corroborated',[ev(s,note=NF)],notes='The court said she contacted Bagarella and Brusca.')
rel(ds,A,'associate','giusy-vitale','giovanni-brusca','corroborated',[ev(s,note=NF)],notes='The court said she contacted Bagarella and Brusca.')

s='wp-troia'
promote('mariano-tullio-troia','Capomandamento of San Lorenzo; Commission member',['cosa-nostra','san-lorenzo-family','commission','corleonesi'],
 'Son of the San Lorenzo boss Mariano Troia, he rose quietly in Cosa Nostra and became one of Totò Riina\'s most trusted lieutenants, succeeding Giuseppe Giacomo Gambino as head of the San Lorenzo mandamento and its seat on the Commission after 1986. His former driver Alberto Lo Cicero turned informant in 1992 and said the Commission met at Troia\'s villa. A fugitive from 1992, he was found in Tommaso Natale in September 1998, held responsible for some 40 murders, and died in prison in 2010.',
 [fact('1986','Succeeded Giuseppe Giacomo Gambino, jailed that year, as head of San Lorenzo and member of the Commission.','corroborated',[ev(s,note='Cites La Repubblica, 15 September 1998; Caltanissetta custody order, 11 April 1994.')],approx=True),
  fact('1987','Named as a backer of the killings of Mario Prestifilippo (1987) and Giovanni Fici (1988).','corroborated',[ev(s,note='Cites La Repubblica, 15 September 1998.')]),
  fact('1992-08','His former driver Alberto Lo Cicero became an informant.','corroborated',[ev(s,note='Cites La Repubblica, 15 September 1998; Corriere della Sera, 13 March 1993.')]),
  fact('1992-10','Indicted for the murder of Salvo Lima.','alleged',[ev(s,note=NF)],event='murder-lima'),
  fact('1994-04-11','Named in a Caltanissetta custody order over Commission decisions.','official',[ev(s,note='Cites Tribunale di Caltanissetta, GIP, ordinanza di custodia cautelare, 11 April 1994.')]),
  fact('1998-09-15','Arrested in a house in Tommaso Natale after six years on the run; reported to have taken part in or ordered some 40 murders.','corroborated',[ev(s,note='Cites La Repubblica, 15 September 1998; Corriere della Sera, 16 September 1998.')]),
  fact('2010-03-27','Died in the prison hospital of Viterbo.','corroborated',[ev(s,note='Cites Antimafia Duemila, 7 April 2010.')])],
 ['Outcome of the Lima indictment not given','South Africa sojourn rests on a 1998 Western Cape police briefing reported by the Mail & Guardian'])
hr('boss','mariano-tullio-troia','san-lorenzo-family','corroborated',[ev(s,note='Cites La Repubblica, 15 September 1998.')],'1986','1998-09-15',role='Capomandamento',rank='capomandamento',sa=True)
hr('member','mariano-tullio-troia','commission','corroborated',[ev(s,note='Cites Caltanissetta custody order, 11 April 1994.')],'1986','1998-09-15',role='Seat for San Lorenzo',rank='capomandamento',sa=True)
rel(ds,S,'succeeded','giuseppe-giacomo-gambino','mariano-tullio-troia','corroborated',[ev(s,note='Cites La Repubblica, 15 September 1998.')],'1986',sa=True,notes='Head of the San Lorenzo mandamento.')
rel(ds,A,'ally','mariano-tullio-troia','salvatore-riina','corroborated',[ev(s,note='Cites La Repubblica, 15 September 1998.')],notes='One of Riina\'s most trusted lieutenants.')
rel(ds,A,'associate','mariano-tullio-troia','vito-roberto-palazzolo','corroborated',[ev(s,note='Cites Palermo draft judgement, 5 July 2006; Corriere della Sera, 5 July 1998.')])
addpart('murder-lima','mariano-tullio-troia','indicted (outcome not given)','alleged')

s='wp-lucchese'
promote('giuseppe-lucchese','Capomandamento of Ciaculli–Brancaccio; Corleonesi hitman',['cosa-nostra','brancaccio-family','corleonesi'],
 'Brancaccio mafioso nicknamed "Lucchiseddu" and "Eyes of ice", one of the Corleonesi\'s favoured killers in the Second Mafia War. With Vincenzo Puccio he killed his own boss Pino Greco "Scarpuzzedda" in 1985, became Puccio\'s substitute and, after Puccio\'s murder in 1989, head of the Ciaculli–Brancaccio mandamento. Arrested in 1990, he received life sentences, including for the murders of General Dalla Chiesa and Pio La Torre; La Repubblica in 1993 credited him with some 50 murders.',
 [fact('1985','Killed his boss Giuseppe "Pino" Greco with Vincenzo Puccio, and became Puccio\'s deputy.','corroborated',[ev(s,note=NF)],approx=True),
  fact('1987-12-16','Sentenced to life in absentia at the Maxi Trial.','judicial',[ev(s,note='Cites La Repubblica, 17 December 1987.')],finding='Life imprisonment in absentia (Maxi Trial, first instance).',event='maxi-trial-verdict'),
  fact('1989-05-11','Became capomandamento of Ciaculli–Brancaccio after Puccio\'s murder.','corroborated',[ev(s,note='The footnote on this sentence points to an unrelated web page; treated as unsourced.')]),
  fact('1990-04-01','Arrested.','corroborated',[ev(s,note=NF)]),
  fact('1993-03-11','Accused of about 50 murders.','alleged',[ev(s,note='Cites La Repubblica, 11 March 1993.')]),
  fact('2006-05-12','Court of Cassation confirmed his life sentence for the murder of Carlo Alberto Dalla Chiesa.','judicial',[ev(s,note='Cites La Sicilia, 12 May 2006 (dead link).')],finding='Life imprisonment confirmed by the Court of Cassation.',event='murder-dalla-chiesa'),
  fact('2007-04-28','Sentenced to life for the murder of Pio La Torre.','judicial',[ev(s,note='Cites La Sicilia, 28 April 2007 (dead link).')],finding='Life imprisonment.',event='murder-la-torre')],
 ['The source for his succession as capomandamento is a broken citation','Suspected role in the Bontade and Inzerillo murders is unsourced'],
 aliases=[{'name':'Lucchiseddu','evidence':[ev(s)]},{'name':'Occhi di ghiaccio','evidence':[ev(s)]}])
hr('deputy','giuseppe-lucchese','brancaccio-family','corroborated',[ev(s,note=NF)],'1985','1989-05-11',role='Substitute for Vincenzo Puccio',rank='underboss',sa=True)
hr('boss','giuseppe-lucchese','brancaccio-family','corroborated',[ev(s,note='Footnote broken; treated as unsourced.')],'1989-05-11','1990-04-01',role='Capomandamento of Ciaculli–Brancaccio',rank='capomandamento')
rel(ds,A,'betrayal','giuseppe-lucchese','giuseppe-greco-scarpuzzedda','corroborated',[ev(s,note=NF)],'1985',notes='Killed him with Vincenzo Puccio.')
rel(ds,A,'co-conspirator','giuseppe-lucchese','vincenzo-puccio','corroborated',[ev(s,note=NF)],'1985')
rel(ds,S,'succeeded','vincenzo-puccio','giuseppe-lucchese','corroborated',[ev(s,note='Footnote broken; treated as unsourced.')],'1989-05-11',notes='Head of the Ciaculli–Brancaccio mandamento.')
addpart('maxi-trial-verdict','giuseppe-lucchese','sentenced to life in absentia','judicial')
addpart('murder-dalla-chiesa','giuseppe-lucchese','life sentence confirmed 2006','judicial')
addpart('murder-la-torre','giuseppe-lucchese','sentenced to life 2007','judicial')

s='wp-farinella'
promote('giuseppe-farinella','Capomandamento of Gangi–San Mauro Castelverde; Commission member',['cosa-nostra','san-mauro-castelverde-family','commission'],
 'Son of Mariano Farinella, already a known criminal at the time of Mori\'s campaign, he was boss of San Mauro Castelverde and capomandamento of the Gangi–San Mauro Castelverde area in the Madonie, with influence into the province of Messina. Pentiti placed him on the Commission from the late 1970s; he backed the Corleonesi but his remote family played no active part in the Second Mafia War. He reportedly forbade his men to extort local shopkeepers. Arrested in 1992, he died in prison custody in Parma in 2017.',
 [fact('1978','Member of the Commission from the late 1970s, according to Salvatore Cancemi, Francesco Di Carlo and Giovanni Brusca.','testimony',[ev(s,note='Cites the appeal judgment Riina + 7 (Francese murder).')],approx=True),
  fact('1992-03-21','Arrested.','corroborated',[ev(s,note=NF)]),
  fact('1993-01-10','Received nine years in the Madonie Mafia trial, as boss of the area (first instance, as reported by Corriere della Sera; judgment not consulted).','corroborated',[ev(s,note='Cites Corriere della Sera, 10 January 1993.')]),
  fact(None,'The article reports life sentences, as a Commission member, for the murders of Falcone and Borsellino; no court or date is given, and the judgments have not been consulted.','corroborated',[ev(s,note=NF)]),
  fact('2017-09-05','Died in Parma, aged 91.','corroborated',[ev(s,note=NF)])],
 ['Court and date of the Capaci and Via D\'Amelio sentences not given'])
hr('boss','giuseppe-farinella','san-mauro-castelverde-family','corroborated',[ev(s,note='Cites the DIA report, first half of 2000.')],end='1992-03-21',role='Boss; capomandamento of Gangi–San Mauro Castelverde',rank='capomandamento')
hr('member','giuseppe-farinella','commission','testimony',[ev(s,note='Cites the appeal judgment Riina + 7 (Francese murder).')],'1978','1992-03-21',role='Seat for the Madonie',rank='capomandamento',sa=True)
rel(ds,A,'ally','giuseppe-farinella','salvatore-riina','corroborated',[ev(s,note=NF)],notes='Close to the Corleonesi and supported them in the Second Mafia War.')
r=[x for x in ds.d['relationships'] if x['id']=='boss--nene-geraci--partinico-family'][0]
r['end']={'date':'1992','approx':True}
r['evidence']=[e for e in r['evidence'] if e['source']!='wp-giusy-vitale']+[ev('wp-giusy-vitale',note='End date: the Vitale clan took over the mandamento from Geraci in 1991–92 (cites Principato, Narcomafie, October 2005).')]
rel(ds,S,'succeeded','nene-geraci','vito-vitale','corroborated',[ev('wp-giusy-vitale',note='Cites Principato, Narcomafie, October 2005.')],'1992',sa=True,notes='The Vitale clan took over the Partinico mandamento from Geraci in 1991–92.')
ds.save()
print('ok')
