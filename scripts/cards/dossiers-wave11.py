import sys,json; sys.path.insert(0,'/home/user/omerta/scripts/cards')
from lib import *
exec(open('/home/user/omerta/scripts/cards/_common.py').read())
src('wp-di-maggio','Baldassare Di Maggio','Baldassare_Di_Maggio'); src('wp-falsone','Giuseppe Falsone','Giuseppe_Falsone'); src('wp-caruana','Alfonso Caruana','Alfonso_Caruana')
loc(ds,'siculiana','Siculiana',13.42,37.335,within='agrigento')
org(ds,'campobello-di-licata-family','Campobello di Licata family','Famiglia di Campobello di Licata','campobello-di-licata','Cosa Nostra family of Campobello di Licata, province of Agrigento, led for years by Vincenzo Falsone and, after his murder in 1991, by his son Giuseppe.',[ev('wp-falsone',note='Cites refs [4] and [5] of the article.')])
org(ds,'cuntrera-caruana-clan','Cuntrera-Caruana clan','Clan Cuntrera-Caruana','siculiana','Clan of related Caruana and Cuntrera families from Siculiana that moved to Montreal, Caracas and elsewhere and ran international heroin and cocaine trafficking and money laundering.',[ev('wp-caruana',note='Family origins uncited in the article; trafficking cites refs [1] and [5].')],kind='clan')
event(ds,'arrest-falsone','Giuseppe Falsone arrested in Marseille','2010-06-25',None,'arrest',
 'Giuseppe Falsone, considered by investigators the Cosa Nostra boss of Agrigento province and a fugitive since January 1999, was arrested in Marseille, France. He had had plastic surgery and carried a false French identity card, but was identified by his fingerprints.',
 'corroborated',[ev('wp-falsone',note='Cites refs [1] and [12] of the article.')],[part('giuseppe-falsone','arrested','corroborated')],['cosa-nostra','campobello-di-licata-family'])

s='wp-di-maggio'
promote('baldassare-di-maggio','San Giuseppe Jato mafioso; pentito who led police to Riina',['cosa-nostra','san-giuseppe-jato'],
 'Member of the San Giuseppe Jato family who fell out with the Brusca family and fled Sicily in 1992. Arrested in Novara in January 1993, he became a collaborator and identified Salvatore Riina, who was arrested in Palermo on 15 January 1993. He later testified to a kiss between Riina and Giulio Andreotti, testimony the appeal judges rejected. Back in San Giuseppe Jato in 1995 he waged a vendetta against Giovanni Brusca while under state protection; he was rearrested in 1997 and received life sentences for the 1985 Pizzolungo bombing and for killings committed while a protected witness.',
 [fact('1981','Initiated into the San Giuseppe Jato family, then described as headed by Bernardo Brusca.','corroborated',[ev(s,note=NF)]),
  fact('1982-11-30','Described as involved in the killing of Rosario Riccobono and fourteen others.','corroborated',[ev(s,note=NF)],event='riccobono-massacre'),
  fact('1985','Organised the Pizzolungo bomb attack (three dead) with Vincenzo Virga and Salvatore Riina; sentenced to life in 2002, confirmed in 2004.','judicial',[ev(s,note='Cites ref [2] of the article.')],finding='Life imprisonment (2002), confirmed 2004.'),
  fact('1993-01-08','Arrested in Novara; became a collaborator.','corroborated',[ev(s,note=NF)]),
  fact('1993-01-15','Recognised Riina leaving the via Bernini complex in Palermo, leading to the arrest of Riina and his driver Salvatore Biondino.','corroborated',[ev(s,note='Cites refs [3], [4] and [5] of the article.')],event='arrest-riina'),
  fact('1987-09','Testified that he saw Riina and Giulio Andreotti exchange a kiss of respect at Ignazio Salvo\'s Palermo home. Andreotti called it slander, and the appeal judges rejected this testimony.','testimony',[ev(s,note='Cites refs [6]–[9] and [12] of the article.')]),
  fact('1997-10-14','Rearrested after returning to San Giuseppe Jato in 1995 and waging a vendetta against Giovanni Brusca while under state protection.','corroborated',[ev(s,note='Cites ref [13] of the article; the vendetta itself has no footnote.')]),
  fact('2002-04','Life sentence for killings committed while in the witness protection programme.','judicial',[ev(s,note='Cites ref [14] of the article.')],finding='Life imprisonment.')],
 ['His role as acting head of San Giuseppe Jato has no footnote','An 11-year sentence in 2001 is mentioned without footnote or charge','The 1982 involvement has no footnote'])
hr('member','baldassare-di-maggio','san-giuseppe-jato','corroborated',[ev(s,note=NF)],'1981',role='Member; described (uncited) as acting head while the Bruscas were away',rank='member')
rel(ds,A,'betrayal','baldassare-di-maggio','salvatore-riina','corroborated',[ev(s,note='Cites refs [3]–[5] of the article.')],'1993-01-15',notes='Identified Riina for the Carabinieri.')
rel(ds,A,'rival','baldassare-di-maggio','giovanni-brusca','corroborated',[ev(s,note=NF)],'1995',notes='Vendetta after Di Maggio\'s return to San Giuseppe Jato.')
rel(ds,A,'co-conspirator','baldassare-di-maggio','vincenzo-virga','judicial',[ev(s,note='Cites ref [2] of the article.')],'1985',notes='Pizzolungo bombing.',finding='Di Maggio sentenced to life (2002), confirmed 2004.')
addpart('arrest-riina','baldassare-di-maggio','identified Riina (collaborator)','corroborated')
addpart('riccobono-massacre','baldassare-di-maggio','described as involved','corroborated')

s='wp-falsone'
promote('giuseppe-falsone','Boss of Campobello di Licata and of Agrigento province',['cosa-nostra','campobello-di-licata-family'],
 'Son of Vincenzo Falsone, long the boss of Campobello di Licata. After his father and elder brother were killed by the Stidda in June 1991 he took over the family before turning 21. Backed by Provenzano against Maurizio Di Gati in the 2002 contest for the Agrigento province, he was considered the provincial boss, jointly with Gerlandino Messina. A fugitive from January 1999, he was arrested in Marseille in June 2010 after plastic surgery and with a false French identity.',
 [fact('1991-06-24','His father Vincenzo and elder brother Angelo were killed by the Stidda; he took over the family before he was 21.','corroborated',[ev(s,note='Cites ref [5] of the article.')]),
  fact('1999-01','Became a fugitive; on the Interior Ministry\'s most-wanted list until his arrest.','official',[ev(s,note='Cites refs [1] and [5] of the article.')]),
  fact('2000','Convicted of mafia association (2000) and of murder (2001).','judicial',[ev(s,note='Cites ref [5] of the article.')],finding='Convicted; sentence lengths not given in the source.'),
  fact('2002-07-14','A meeting in Santa Margherita di Belice to choose a new Agrigento provincial boss was interrupted by police. Provenzano backed Falsone; Antonino Giuffrè backed Maurizio Di Gati.','corroborated',[ev(s,note='Cites refs [6] and [7] of the article.')]),
  fact('2010-03','Assets worth €30 million seized; investigators considered him the boss of Agrigento province.','official',[ev(s,note='Cites ref [12] of the article.')]),
  fact('2010-06-25','Arrested in Marseille.','corroborated',[ev(s,note='Cites refs [1] and [12] of the article.')],event='arrest-falsone')],
 ['Birth date has no footnote in the article','The murder of Salvatore Ingaglio is undated'])
hr('boss','giuseppe-falsone','campobello-di-licata-family','corroborated',[ev(s,note='Cites ref [5] of the article.')],'1991','2010-06-25',role='Boss of the family',rank='boss')
rel(ds,A,'rival','giuseppe-falsone','maurizio-di-gati','corroborated',[ev(s,note='Cites ref [7] of the article.')],'2002',notes='Contest for the Agrigento province.')
rel(ds,A,'ally','bernardo-provenzano','giuseppe-falsone','corroborated',[ev(s,note='Cites ref [7] of the article.')],'2002',notes='Provenzano backed Falsone for the Agrigento province.')
rel(ds,A,'associate','giuseppe-falsone','gerlandino-messina','corroborated',[ev(s,note='Cites refs [2] and [3] of the article.')],notes='Described jointly as bosses of Agrigento province.')

s='wp-caruana'
promote('alfonso-caruana','Cuntrera-Caruana clan trafficker in Canada, Venezuela and Europe',['cosa-nostra','cuntrera-caruana-clan'],
 'Member of the Siculiana-origin Cuntrera-Caruana clan, which moved between Montreal, Caracas, Switzerland and England running heroin and later cocaine trafficking and money laundering. Arrested in Ontario in Project Omertà in July 1998, he pleaded guilty in Canada and received 18 years, was extradited to Italy in January 2008 to serve a sentence of nearly 22 years imposed in absentia in 1997, and was convicted again in Italy in 2019.',
 [fact('1978','Acquired Canadian citizenship.','corroborated',[ev(s,note='Cites ref [3] of the article (National Post).')]),
  fact('1981-09-02','His brother Leonardo was killed, reportedly on Riina\'s order.','corroborated',[ev(s,note='Cites ref [4] of the article (W-FIVE).')]),
  fact(None,'Francesco Di Carlo, who became a collaborator in 1996, said the Commission had ordered Caruana\'s death early in the Second Mafia War.','testimony',[ev(s,note='Cites ref [4] of the article.')]),
  fact('1985','A heroin pipeline from Thailand through England to Canada, run with Francesco Di Carlo, was dismantled in England; Caruana escaped arrest and moved to Montreal.','corroborated',[ev(s,note='Cites ref [1] of the article (Blickman, TNI).')]),
  fact('1994-03','Police seized 5,497 kg of cocaine in Turin (Operation Cartagine) from the network, which had moved about eleven tonnes to Italy in 1991–94.','corroborated',[ev(s,note='Cites refs [1] and [5] of the article.')]),
  fact('1997-07-30','Sentenced in absentia by the Palermo Court of Appeal to 21 years and 10 months.','judicial',[ev(s,note='Cites refs [1] and [7] of the article.')],finding='21 years 10 months (appeal, Palermo, in absentia).'),
  fact('1998-07','Arrested by the RCMP at his home in Woodbridge, Ontario, in Project Omertà.','corroborated',[ev(s,note='Cites refs [8]–[10] of the article.')]),
  fact('2000','Pleaded guilty to importing and trafficking narcotics; 18 years from the Ontario Superior Court.','judicial',[ev(s,note='Cites ref [11] (CBC, 11 November 2000); the article text says February 2000.')],finding='18 years (guilty plea, Ontario Superior Court).'),
  fact('2008-01-29','Extradited to Italy after the Supreme Court of Canada ended his appeals on 20 December 2007.','official',[ev(s,note='Cites refs [7], [13]–[15] of the article.')]),
  fact('2020-11','The Court of Cassation dismissed his appeal against a 2019 conviction for running a cocaine-trafficking and money-laundering network between Italy and North America.','judicial',[ev(s,note='Cites ref [16] (Toronto Star); the article says 17 more years, the cited headline 18.')],finding='Conviction upheld by the Court of Cassation.')],
 ['Birth date, birthplace and family background have no footnote','His headship of the clan\'s Canadian branch has no footnote'],
 conflicts=['Length of the 2019 Italian sentence: 17 years in the article text, 18 years in the cited Toronto Star headline.'])
hr('member','alfonso-caruana','cuntrera-caruana-clan','corroborated',[ev(s,note=NF)],role='Described (uncited) as head of the Canadian branch',rank='member')
rel(ds,A,'co-conspirator','alfonso-caruana','francesco-di-carlo','corroborated',[ev(s,note='Cites ref [1] of the article.')],notes='Heroin pipeline through England, early 1980s.')
ds.save(); print('ok')
