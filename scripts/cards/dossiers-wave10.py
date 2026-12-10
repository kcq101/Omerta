import sys,json; sys.path.insert(0,'/home/user/omerta/scripts/cards')
from lib import *
exec(open('/home/user/omerta/scripts/cards/_common.py').read())
for sid,t,pg in [('wp-raccuglia','Domenico Raccuglia','Domenico_Raccuglia'),('wp-nicchi','Gianni Nicchi','Gianni_Nicchi'),('wp-mandala','Antonino Mandalà','Antonino_Mandal%C3%A0'),('wp-lo-piccolo','Salvatore Lo Piccolo','Salvatore_Lo_Piccolo')]: src(sid,t,pg,'en')
event(ds,'arrest-raccuglia','Domenico Raccuglia arrested','2009-11-15',None,'arrest',
 'Domenico Raccuglia, boss of Altofonte and on the most-wanted list since 1996, was arrested in Calatafimi, province of Trapani, after about fifteen years on the run.',
 'corroborated',[ev('wp-raccuglia',note='Cites refs [2], [16] and [17] of the article.')],[part('domenico-raccuglia','arrested','corroborated')],['cosa-nostra','altofonte-family'])
event(ds,'arrest-nicchi','Gianni Nicchi arrested','2009-12-05','palermo','arrest',
 'Gianni Nicchi, regent of the Pagliarelli mandamento and a fugitive since escaping Operation Gotha in 2006, was arrested in Palermo.',
 'corroborated',[ev('wp-nicchi',note='Cites La Repubblica and BBC News, 5 December 2009.')],[part('giovanni-nicchi','arrested','corroborated')],['cosa-nostra','pagliarelli-family'])

s='wp-raccuglia'
promote('domenico-raccuglia','Boss of Altofonte; Brusca\'s heir',['cosa-nostra','altofonte-family','san-giuseppe-jato'],
 'Boss of the Altofonte family in the San Giuseppe Jato–Partinico mandamento, nicknamed "u vitirinariu" and considered Giovanni Brusca\'s heir. In 1998 he was among the younger bosses who wanted to act without Provenzano, and he backed the Vitales in Partinico. He received life sentences for the 1994 murder of Girolamo La Barbera, father of the pentito Gioacchino La Barbera, for a series of 1990s murders and for the Di Matteo kidnapping and murder. A fugitive from 1996, he was arrested in Calatafimi in November 2009.',
 [fact('1998','Named, with Brusca, Vito Vitale and Messina Denaro, among younger bosses who wanted to act without Provenzano\'s consent.','testimony',[ev(s,note='Cites refs [8] and [9] of the article.')]),
  fact('2004','Second life sentence, for a series of 1990s murders.','judicial',[ev(s,note='Cites ref [6] of the article.')],finding='Life imprisonment.'),
  fact(None,'Life sentence for the kidnapping and murder of Giuseppe Di Matteo.','judicial',[ev(s,note='Cites ref [7] of the article.')],finding='Life imprisonment.',event='murder-di-matteo'),
  fact('2009-11-15','Arrested in Calatafimi after about fifteen years on the run.','corroborated',[ev(s,note='Cites refs [2], [16] and [17] of the article.')],event='arrest-raccuglia')],
 ['The life sentence for the Girolamo La Barbera murder has no footnote','Dates of the Di Matteo sentence not given'],aliases=[{'name':"'u vitirinariu",'evidence':[ev(s)]}])
hr('boss','domenico-raccuglia','altofonte-family','corroborated',[ev(s,note=NF)],end='2009-11-15',role='Boss of the family',rank='boss')
rel(ds,S,'succeeded','giovanni-brusca','domenico-raccuglia','corroborated',[ev(s,note=NF)],notes='Considered Brusca\'s heir.')
rel(ds,A,'rival','domenico-raccuglia','bernardo-provenzano','testimony',[ev(s,note='Cites refs [8] and [9] of the article.')],'1998')
addpart('murder-di-matteo','domenico-raccuglia','sentenced to life','judicial')

s='wp-nicchi'
promote('giovanni-nicchi','Regent of the Pagliarelli mandamento; Rotolo\'s godson',['cosa-nostra','pagliarelli-family'],
 'Turin-born son of the mafioso Luigi Nicchi and godson of Antonino Rotolo, who called him "as if he was my son". After Rotolo\'s arrest in Operation Gotha in June 2006, which Nicchi escaped, he was considered regent of the Pagliarelli mandamento and one of the new powers of Palermo\'s Cosa Nostra. Sentenced in absentia to 18 years in 2008, he was arrested in Palermo in December 2009.',
 [fact('2006-06-20','Escaped arrest in Operation Gotha and became a fugitive.','corroborated',[ev(s,note='Cites the Operation Gotha indictment.')],event='operation-gotha'),
  fact('2008-01-21','Sentenced in absentia by the Palermo court to 18 years under the abbreviated procedure.','judicial',[ev(s,note='Cites La Repubblica, 21 January 2008; AP, 5 December 2009.')],finding='18 years (abbreviated procedure, Palermo).'),
  fact('2008-02-07','Indicted in Operation Old Bridge.','official',[ev(s,note='Cites La Repubblica, 7 February 2008.')],event='operation-old-bridge'),
  fact('2009-12-05','Arrested in Palermo.','corroborated',[ev(s,note='Cites La Repubblica and BBC News, 5 December 2009.')],event='arrest-nicchi')],[],aliases=[{'name':'Gianni Nicchi','evidence':[ev(s)]}])
hr('boss','giovanni-nicchi','pagliarelli-family','corroborated',[ev(s,note='Cites La Repubblica and Reuters, 6 November 2007.')],'2006-06-20','2009-12-05',role='Regent of the mandamento',rank='regent')
rel(ds,A,'mentor','antonio-rotolo','giovanni-nicchi','corroborated',[ev(s,note='Cites Agrigentoweb, 25 June 2007 (police recording).')],notes='Rotolo called Nicchi his godson.')
rel(ds,S,'succeeded','antonio-rotolo','giovanni-nicchi','corroborated',[ev(s,note='Cites La Repubblica and Reuters, 6 November 2007.')],'2006-06-20',notes='Regent of Pagliarelli after Rotolo\'s arrest.')
addpart('operation-gotha','giovanni-nicchi','escaped arrest','corroborated')

s='wp-mandala'
promote('antonino-mandala','Villabate mafioso and politician ("the Lawyer")',['cosa-nostra','villabate-family'],
 'Villabate law graduate and insurance broker, described as head of the Villabate district and a supporter of Provenzano. A Christian Democrat activist, he founded the first Forza Italia club in Villabate in 1994. Arrested for mafia association in 1998 and again in the 2005 "Grande Mandamento" operation against Provenzano\'s network, he received eight years, confirmed on appeal in 2011.',
 [fact('1998-06-06','Arrested for mafia association with the Forza Italia deputy Gaspare Giudice; released about two years later when custody terms expired.','corroborated',[ev(s,note='Cites ref [1] of the article.')]),
  fact('2005-01-25','Arrested in Operation "Grande Mandamento", in which 82 supporters of Provenzano were arrested.','corroborated',[ev(s,note=NF)]),
  fact('2007-04-27','Sentenced at first instance to eight years.','judicial',[ev(s,note='Cites ref [5] of the article.')],finding='Eight years (first instance).'),
  fact('2011-09-28','Palermo Court of Appeal sentenced him to eight years.','judicial',[ev(s,note='Cites ref [2] of the article.')],finding='Eight years (appeal, Palermo).')],
 ['His role as head of Villabate is tagged "citation needed" in the article','Political activity (DC, Forza Italia) is unsourced in the article'])
hr('member','antonino-mandala','villabate-family','corroborated',[ev(s,note='Tagged "citation needed" in the article.')],role='Described as head of the Villabate district',rank='member')
rel(ds,A,'ally','antonino-mandala','bernardo-provenzano','corroborated',[ev(s,note=NF)])

s='wp-lo-piccolo'
p=P['sandro-lo-piccolo']
p['facts']=[f for f in p['facts'] if f.get('event')!='arrest-lo-piccolo']+[fact('2007-11-05','Arrested with his father at a villa in Giardinello, with Gaspare Pulizzi and Andrea Adamo.','corroborated',[ev(s,note='Cites refs [19] and [20] of the article.')],event='arrest-lo-piccolo')]
if 'san-lorenzo-family' not in p['orgs']: p['orgs'].append('san-lorenzo-family')
rel(ds,F,'parent','salvatore-lo-piccolo','sandro-lo-piccolo','corroborated',[ev(s)])
rel(ds,A,'rival','antonio-rotolo','sandro-lo-piccolo','corroborated',[ev(s,note='Cites ref [15] of the article.')],'2006',notes='Rotolo reportedly passed a death sentence on Lo Piccolo and his son.')
addpart('arrest-lo-piccolo','sandro-lo-piccolo','arrested with his father','corroborated')
addpart('arrest-lo-piccolo','gaspare-pulizzi','arrested','corroborated')
ds.save(); print('ok')
