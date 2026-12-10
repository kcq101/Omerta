import sys,json; sys.path.insert(0,'/home/user/omerta/scripts/cards')
from lib import *
exec(open('/home/user/omerta/scripts/cards/_common.py').read())
src('wp-manciaracina','Andrea Manciaracina','Andrea_Manciaracina'); src('wp-mazzei','Santo Mazzei','Santo_Mazzei'); src('wp-naimo','Rosario Naimo','Rosario_Naimo'); src('wp-tagliavia','Pietro Tagliavia','Pietro_Tagliavia'); src('wp-cottone','Antonio Cottone','Antonio_Cottone')

s='wp-manciaracina'
promote('andrea-manciaracina','Regent of the Mazara del Vallo mandamento',['cosa-nostra','mazara-family'],
 'Mazara del Vallo mafioso who, after Mariano Agate\'s arrest in 1992, became regent of the mandamento jointly with Vincenzo Sinacori. He is named among the small directorate Bernardo Provenzano set up after Riina\'s arrest. A meeting with Giulio Andreotti in 1985 at a Mazara hotel became an issue in Andreotti\'s trial; Andreotti said he did not know who Manciaracina was, and was definitively cleared in 2004. Manciaracina, on the list of the 30 most dangerous fugitives, was arrested in January 2003.',
 [fact('1985-08-19','Met Giulio Andreotti, then Foreign Minister, at the Hotel Hopps in Mazara del Vallo. Andreotti first denied the meeting, then said he did not know Manciaracina\'s position.','corroborated',[ev(s,note='Cites refs [1] and [2] of the article.')]),
  fact('1992','Became regent of the Mazara del Vallo mandamento after Mariano Agate\'s arrest, sharing the post with Vincenzo Sinacori (who turned pentito in 1996).','corroborated',[ev(s,note='Cites ref [1] of the article.')]),
  fact('1995','Named as a member of the directorate of about four to seven bosses that Provenzano set up after Riina\'s arrest.','corroborated',[ev(s,note='Cites refs [4] (Reuters, 2006) and [5] (Oliva & Palazzolo) of the article.')]),
  fact('2003-01-31','Arrested with Natale Bonafede; he was on the Interior Ministry\'s list of the 30 most dangerous fugitives.','corroborated',[ev(s,note='Cites ref [6] of the article (La Repubblica).')])],
 ['Birth date, initiation (1985 or 1986) and fugitive status since 1991 have no footnote','The article reports no conviction'])
hr('boss','andrea-manciaracina','mazara-family','corroborated',[ev(s,note='Cites ref [1] of the article.')],'1992','2003-01-31',role='Regent of the mandamento (jointly with Vincenzo Sinacori)',rank='regent')
rel(ds,S,'succeeded','mariano-agate','andrea-manciaracina','corroborated',[ev(s,note='Cites ref [1] of the article.')],'1992',notes='Regent after Agate\'s arrest.')
rel(ds,A,'associate','bernardo-provenzano','andrea-manciaracina','corroborated',[ev(s,note='Cites refs [4] and [5] of the article.')],'1995',notes='Member of Provenzano\'s directorate.')

s='wp-mazzei'
promote('santo-mazzei','Catania boss allied with the Corleonesi ("\'u carcagnusu")',['cosa-nostra','catania-family'],
 'Catania mafioso, born in 1953 and first affiliated with the Cursoti clan, who allied himself with the Corleonesi against Nitto Santapaola\'s leadership in Catania. He was reportedly initiated as a man of honour in the early 1990s, while a fugitive, at a ceremony attended by Leoluca Bagarella, Giovanni Brusca and Antonino Gioè. Captured in November 1992, he is serving a life sentence under the 41-bis regime.',
 [fact('1990','Reportedly initiated into Cosa Nostra in the early 1990s while a fugitive, at a ceremony said to have been attended by Leoluca Bagarella, Giovanni Brusca and Antonino Gioè.','testimony',[ev(s,note='Cites refs [3]–[6] of the article; "allegedly".')],approx=True),
  fact('1992-11','Captured at a checkpoint on the roads of Etna, armed and with an associate.','corroborated',[ev(s,note='Cites refs [7] and [8] of the article.')]),
  fact(None,'Serving a life sentence under the 41-bis regime.','judicial',[ev(s,note='Cites refs [1], [7] and [8] of the article.')],finding='Life imprisonment (the article does not name the trial).'),
  fact('2020-04','His request for release on health grounds during COVID-19 was refused by the Reggio Emilia court.','official',[ev(s,note='Cites refs [3] and [7] of the article.')])],
 ['Birthplace not given; nickname and the "failed coup" against Santapaola have no inline footnote'],aliases=[{'name':"'u carcagnusu",'evidence':[ev(s)]}])
hr('member','santo-mazzei','catania-family','corroborated',[ev(s,note='Cites refs [3]–[6] of the article.')],'1990',role='Head of his own Catania group allied with the Corleonesi',rank='member',sa=True)
rel(ds,A,'ally','santo-mazzei','leoluca-bagarella','corroborated',[ev(s,note='Cites refs [2], [7] and [8] of the article.')],notes='Alliance with the Corleonesi against the Santapaola-Ercolano family.')
rel(ds,A,'rival','santo-mazzei','benedetto-santapaola','corroborated',[ev(s,note='Cites refs [7] and [8] of the article.')])

s='wp-naimo'
promote('rosario-naimo','Palermo man of honour who led the Sicilian Mafia in the US',['cosa-nostra','san-lorenzo-family'],
 'Man of honour of the Tommaso Natale-Cardillo family (later part of San Lorenzo) who moved to the United States in 1968. A 2006 New Jersey State Commission of Investigation report described him as head of the Sicilian Mafia in the US; Riina reportedly called him "more powerful than the President of the United States". He was named as guarantor of the agreement that let the exiled Inzerillos return to Sicily. Arrested in Palermo in October 2010, he reportedly revealed where and how journalist Mauro De Mauro was killed in 1970.',
 [fact('1968','Moved to the United States (Detroit).','corroborated',[ev(s,note='Cites ref [2] of the article (La Repubblica, 14 January 2011).')]),
  fact('1988-01','His name was mentioned in connection with the seizure of 600 kg of cocaine from the ship "Big John" off Castellammare del Golfo.','corroborated',[ev(s,note='Cites refs [1] and [8] of the article.')]),
  fact('2006','A New Jersey State Commission of Investigation report described him as head of the Sicilian Mafia in the US, succeeding Francesco Gambino.','official',[ev(s,note='Cites ref [3] of the article.')]),
  fact(None,'Appointed guarantor of the agreement allowing the Inzerillos, exiled to the US after the Second Mafia War, to return to Sicily.','corroborated',[ev(s,note='Cites ref [7] of the article (La Repubblica, 12 July 2007).')]),
  fact('2010-10-27','Arrested in Palermo.','corroborated',[ev(s,note='Cites ref [9] of the article.')]),
  fact('2011','Reportedly revealed where and how Mauro De Mauro was killed in September 1970.','testimony',[ev(s,note='Cites ref [2] of the article.')],event='disappearance-de-mauro')],
 ['Birth date, 1965 initiation and his collaboration after arrest have no footnote','No convictions are given in the article'])
hr('member','rosario-naimo','san-lorenzo-family','corroborated',[ev(s,note='Cites ref [1] of the article.')],role='Man of honour of the Tommaso Natale-Cardillo family',rank='member')
rel(ds,A,'associate','salvatore-riina','rosario-naimo','corroborated',[ev(s,note='Cites ref [4] of the article.')])
addpart('disappearance-de-mauro','rosario-naimo','reportedly described the killing','testimony')

s='wp-tagliavia'
promote('pietro-tagliavia','Young Brancaccio mafioso of the Corso dei Mille',['cosa-nostra','brancaccio-family'],
 'Son of Francesco Tagliavia, a Corso dei Mille mafioso serving life sentences, and grandson of another. Arrested with his grandfather in 1997 in an investigation that also caught his mother, Giuseppa Sansone, who carried messages between prison and the Graviano brothers\' Brancaccio. Rearrested in Rome in 2005 and described as "one of the colonels of Graviano", he received eight years for extortion, confirmed on appeal in 2008, and was named among the up-and-coming young bosses with Gianni Nicchi and Salvo Riina.',
 [fact('1997-07-01','Arrested with his grandfather; his mother was arrested on 19 July 1997.','corroborated',[ev(s,note='Cites refs [8] and [10] of the article.')]),
  fact('2005-02-22','Arrested again in Rome; described as "one of the colonels of Graviano".','corroborated',[ev(s,note='Cites refs [11]–[13] of the article.')]),
  fact('2008-01-23','Eight-year sentence for extortion confirmed on appeal.','judicial',[ev(s,note='Cites ref [14] of the article.')],finding='Eight years for extortion (appeal).'),
  fact(None,'Named, with Gianni Nicchi and Salvo Riina, among the up-and-coming young Mafia bosses; prosecutor Antonio Ingroia thought him still too young to lead.','corroborated',[ev(s,note='Cites refs [1], [15] and [17] of the article.')])],
 ['Birth year (1978) has no footnote','The 7 June 2000 sentencing has no footnote'])
hr('member','pietro-tagliavia','brancaccio-family','corroborated',[ev(s,note='Cites refs [11]–[13] of the article.')],role='Described as one of the Gravianos\' "colonels"',rank='member')
rel(ds,A,'associate','pietro-tagliavia','giovanni-nicchi','corroborated',[ev(s,note='Cites refs [1] and [15] of the article.')],notes='Named together among the young bosses.')

s='wp-cottone'
promote('antonio-cottone','Boss of Villabate, "U Patre Nostru"; killed in 1956',['cosa-nostra','villabate-family'],
 'Boss of Villabate, the town the Profaci family came from, known as "U Patre Nostru". Named as a Villabate boss as early as 1937 by the informant Melchiorre Allegra, he was made mayor of Villabate by the Allied military government after 1943, controlled the "Mafia of the Gardens" and Palermo\'s meat supply, and introduced Luciano Leggio to the market. His daughter married Salvatore "the Senator" Greco. He was machine-gunned outside his villa on 22 August 1956, during the struggle over the new Palermo wholesale market.',
 [fact('1937','The Cottone clan was named as the Mafia bosses of Villabate by the informant Melchiorre Allegra.','testimony',[ev(s,note='Cites ref [2] (Allegra\'s statement, published in L\'Ora in 1962).')]),
  fact('1943','Made mayor of Villabate by the Allied Military Government after Operation Husky.','corroborated',[ev(s,note='Cites ref [4] of the article (Dickie).')]),
  fact(None,'Boss of the "Mafia of the Gardens", which protected fruit traders and citrus growers; ran Palermo\'s meat supply, sourced from the cattle thief Luciano Leggio.','corroborated',[ev(s,note='Cites refs [6] (Time, 1956) and [7] (Oliva & Palazzolo) of the article.')]),
  fact('1956-08-22','Hit by six bullets from machine-gun fire as he returned to his summer villa in Villabate; motive unclear, probably the wholesale market struggle.','corroborated',[ev(s,note='Cites refs [13]–[15] of the article (Time; La Stampa, 23–24 August 1956).')],event='murder-cottone')],
 ['Birth year (1904 or 1905) has no footnote','His work for the Profacis in New York and deportation have no footnote','Heroin trafficking is speculative in the article'],aliases=[{'name':'U Patre Nostru','evidence':[ev(s)]},{'name':'Nino Cottone','evidence':[ev(s)]}])
hr('boss','antonio-cottone','villabate-family','corroborated',[ev(s,note='Cites refs [2] and [3] of the article.')],end='1956-08-22',role='Boss of Villabate',rank='boss')
rel(ds,A,'associate','antonio-cottone','luciano-leggio','corroborated',[ev(s,note='Cites ref [7] of the article.')],notes='Introduced Leggio to the Palermo meat market.')
event(ds,'murder-cottone','Murder of Antonio Cottone','1956-08-22','villabate','murder','Antonio Cottone, boss of Villabate, was hit by machine-gun fire as he returned to his summer villa. The next day Angelo Galatolo of Acquasanta was killed. The motive was probably the struggle over protection at Palermo\'s new wholesale market.','corroborated',[ev(s,note='Cites refs [13]–[15] of the article.')],[part('antonio-cottone','victim','corroborated')],['cosa-nostra','villabate-family'])
ds.save(); print('ok')
