import sys,json; sys.path.insert(0,'/home/user/omerta/scripts/cards')
from lib import *
exec(open('/home/user/omerta/scripts/cards/_common.py').read())
src('wp-g-messina','Gerlandino Messina','Gerlandino_Messina'); src('wp-rancadore','Domenico Rancadore','Domenico_Rancadore')
org(ds,'porto-empedocle-family','Porto Empedocle family','Famiglia di Porto Empedocle','porto-empedocle','Cosa Nostra family of Porto Empedocle, province of Agrigento, which fought the Stidda-aligned Grassonelli clan in the 1980s.',[ev('wp-g-messina',note='Cites ref [2] of the article; the 1986 massacre has no footnote.')])
event(ds,'arrest-gerlandino-messina','Gerlandino Messina arrested in Favara','2010-10-23','favara','arrest',
 'Gerlandino Messina, considered one of the bosses of Cosa Nostra in Agrigento province and on the most-wanted list since 1999, was captured by a Carabinieri special unit at a house in Favara.',
 'corroborated',[ev('wp-g-messina',note='Cites refs [1] and [5] of the article.')],[part('gerlandino-messina','arrested','corroborated')],['cosa-nostra','porto-empedocle-family'])

s='wp-g-messina'
promote('gerlandino-messina','Porto Empedocle boss; co-leader of Agrigento province',['cosa-nostra','porto-empedocle-family'],
 'Mafioso from Porto Empedocle whose father Giuseppe was killed by the Grassonelli clan in July 1986. Considered one of the Cosa Nostra bosses of Agrigento province jointly with Giuseppe Falsone, he was on the Interior Ministry\'s most-wanted list from 1999, wanted for mafia association and several murders, including that of police officer Giuliano Guazzelli in 1992. He was captured in Favara in October 2010.',
 [fact('1986-07-08','His father Giuseppe Messina was killed by the Grassonelli clan.','corroborated',[ev(s,note='Cites ref [2] of the article, whose title concerns a different arrest.')]),
  fact('1999','Placed on the Interior Ministry\'s most-wanted list, wanted for mafia association and several murders.','official',[ev(s,note='Cites ref [1] of the article.')]),
  fact('1992-04','Named among the killings he was wanted for: the murder of police officer Giuliano Guazzelli.','official',[ev(s,note='Cites ref [6] of the article (La Repubblica, 23 October 2010). An accusation, not a verdict.')]),
  fact('2007','Considered one of the bosses of Cosa Nostra in Agrigento province, jointly with Giuseppe Falsone.','official',[ev(s,note='Cites refs [3] and [4] of the article (incl. DIA report, first half of 2007).')]),
  fact('2010-10-23','Captured by a Carabinieri special unit at a house in Favara.','corroborated',[ev(s,note='Cites ref [5] of the article.')],event='arrest-gerlandino-messina')],
 ['A 2012 sentence for illegal firearms possession has no footnote','His part in the 1986 Porto Empedocle massacre is not stated'],aliases=[{'name':"Zi' Nicola",'evidence':[ev('wpit-gerlandino-messina')]}])
hr('boss','gerlandino-messina','porto-empedocle-family','official',[ev(s,note='Cites refs [3] and [4] of the article.')],end='2010-10-23',role='Considered a provincial boss of Agrigento',rank='boss')
rel(ds,A,'investigated','gerlandino-messina','giuliano-guazzelli','official',[ev(s,note='Cites ref [6] of the article.')],'1992-04',notes='Wanted for the murder; not a verdict.')

s='wp-rancadore'
promote('domenico-rancadore','Alleged former boss in Trabia who lived in London as "Marc Skinner"',['cosa-nostra'],
 'Described in the Italian press as a one-time Cosa Nostra boss in Trabia, province of Palermo, and nicknamed "the teacher". Acquitted of mafia crimes in Italy in 1993, he moved to England the same year; in 1999 he was convicted in absentia of membership of a criminal organisation and sentenced to seven years. Arrested in Uxbridge, London, in August 2013 on a European arrest warrant, he was not extradited: in March 2014 the judge ruled against sending him back to Italy.',
 [fact('1993','Acquitted of mafia-related crimes by Italian courts; moved to England the same year.','judicial',[ev(s,note='Cites ref [2] of the article.')],finding='Acquitted.'),
  fact('1999','Convicted in absentia of being part of a criminal organisation; seven years.','judicial',[ev(s,note='Cites ref [2] of the article.')],finding='Seven years, in absentia.'),
  fact('2012-01','Italy asked for his extradition; the British authorities did not act on it.','corroborated',[ev(s,note='Cites refs [4] and [5] of the article.')]),
  fact('2013-08-07','Arrested at his home in Uxbridge, London, on a European arrest warrant after trying to flee through a back door.','corroborated',[ev(s,note='Cites refs [1], [2], [7] and [8] of the article.')]),
  fact('2014-03-17','Westminster Magistrates\' Court (Judge Howard Riddle) ruled that he would not be extradited, following a recent Administrative Court decision.','judicial',[ev(s,note='Cites ref [11] of the article.')],finding='Extradition refused.')],
 ['Birth year is tagged "citation needed"','The accusation that he was a boss has no direct footnote; the Trabia role rests on Italian press reports'],aliases=[{'name':'Marc Skinner','evidence':[ev(s)]},{'name':'"the teacher"','evidence':[ev(s)]}])
hr('member','domenico-rancadore','cosa-nostra','alleged',[ev(s,note='Cites refs [4] and [5] (Italian press).')],role='Described as a one-time boss in Trabia',rank='member')
ds.save(); print('ok')
