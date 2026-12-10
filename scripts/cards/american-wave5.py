import sys,json; sys.path.insert(0,'/home/user/omerta/scripts/cards')
from lib import *
exec(open('/home/user/omerta/scripts/cards/_common.py').read())
def L(id,name,lon,lat):
    if not any(x['id']==id for x in ds.d['locations']): ds.d['locations'].append({'id':id,'name':name,'coords':[lon,lat],'region':'international','kind':'city','coordsNote':'Approximate centre point for display; not a historical boundary.'})
def person(id,name,role,orgs,summary,facts,born=None,died=None,gaps=None,aliases=None):
    if id not in P:
        p={'id':id,'name':name,'category':'mafia','image':None,'born':born,'died':died,'aliases':aliases or [],'facts':[]}; ds.d['people'].append(p); P[id]=p
    P[id].update(name=name,role=role,orgs=orgs,summary=summary,facts=facts,born=born,died=died,research={'status':'tertiary-index','gaps':gaps or []})
    if aliases: P[id]['aliases']=aliases
def B(date,place,s,note=None): return {'date':date,'place':place,'evidence':[ev(s,note=note)]}
for sid,t,pg in [('wp-galante','Carmine Galante','Carmine_Galante'),('wp-colombo','Joseph Colombo','Joseph_Colombo')]: src(sid,t,pg,'en')
L('newburgh-ny','Newburgh, New York',-74.0104,41.5034); L('montreal','Montreal',-73.5674,45.5019)
event(ds,'palermo-meeting-1957','Bonanno–Galante meeting at the Grand Hotel et des Palmes','1957-10','palermo','meeting',
 'In October 1957 Joseph Bonanno and Carmine Galante, then his consigliere, held a meeting at the Grand Hotel et des Palmes in Palermo with Sicilian mafiosi. The article on Galante gives no list of the Sicilian participants.',
 'corroborated',[ev('wp-galante',note='Cites ref [12] of the article.')],[part('joseph-bonanno','attended','corroborated'),part('carmine-galante','attended','corroborated')],['bonanno-family','cosa-nostra'])
event(ds,'murder-galante','Murder of Carmine Galante','1979-07-12','new-york','murder',
 'Carmine Galante, de facto boss of the Bonanno family, was shot dead on the patio of Joe and Mary\'s restaurant in Bushwick, Brooklyn. The killing is described as ordered by the Commission; Anthony Indelicato received forty years in the Commission Trial in January 1987.',
 'corroborated',[ev('wp-galante',note='Cites refs [2], [28], [29] and [32] of the article; the description of the scene is partly uncited.')],[part('carmine-galante','killed','corroborated')],['bonanno-family'])
event(ds,'shooting-colombo','Joseph Colombo shot at a Columbus Circle rally','1971-06-28','new-york','attack',
 'Joseph Colombo, boss of the Colombo family and founder of the Italian-American Civil Rights League, was shot three times in the head and neck by Jerome A. Johnson. He never recovered and died in 1978.',
 'corroborated',[ev('wp-colombo',note='Cites ref [1] of the article.')],[part('joseph-colombo','shot','corroborated')],['colombo-family'])

s='wp-galante'
person('carmine-galante','Carmine Galante','De facto boss of the Bonanno family (1976–1979)',['american-mafia','bonanno-family'],
 'Bonanno family figure born in East Harlem to parents from Castellammare del Golfo. As Joseph Bonanno\'s consigliere he went with him to a meeting at the Grand Hotel et des Palmes in Palermo in October 1957. Deported from Canada in 1956 after organising rackets in Montreal, he was sentenced in 1962 to twenty years for narcotics. After Philip Rastelli was imprisoned he became de facto boss, relying on Sicilian-born "zips", and was shot dead in a Brooklyn restaurant in July 1979.',
 [fact('1956-04','Deported from Canada after organising rackets in Montreal.','official',[ev(s,note='Cites refs [10] and [11] of the article.')]),
  fact('1957-10','As consigliere, held a meeting with Joseph Bonanno at the Grand Hotel et des Palmes in Palermo.','corroborated',[ev(s,note='Cites ref [12] of the article.')],event='palermo-meeting-1957'),
  fact('1962-07-10','Sentenced to twenty years and a $20,000 fine after conviction at his second narcotics trial.','judicial',[ev(s,note='Cites refs [17] and [18] of the article.')],finding='Twenty years and $20,000 fine (federal narcotics case).'),
  fact('1976','Became acting and then de facto boss after Philip Rastelli was imprisoned.','corroborated',[ev(s,note='Cites ref [23] of the article.')]),
  fact('1979-07-12','Shot dead at Joe and Mary\'s restaurant, Bushwick, Brooklyn.','corroborated',[ev(s,note='Cites refs [28] and [29] of the article.')],event='murder-galante')],
 born=B('1910-02-21','new-york',s,'Born in East Harlem; no footnote.'),died=B('1979-07-12','new-york',s,'Cites refs [28] and [29].'),
 gaps=['His use of Sicilian "zips" from Castellammare del Golfo has no inline footnote','The Commission order for his murder is cited only in the lead'])
hr('consigliere','carmine-galante','bonanno-family','corroborated',[ev(s,note='Cites ref [12] of the article.')],'1957',role='Consigliere',rank='consigliere',sa=True)
hr('boss','carmine-galante','bonanno-family','corroborated',[ev(s,note='Cites ref [23] of the article.')],'1976','1979-07-12',role='Acting, then de facto boss',rank='regent')
rel(ds,A,'associate','joseph-bonanno','carmine-galante','corroborated',[ev(s,note='Cites ref [12] of the article.')],'1957')
addpart('palermo-meeting-1957','joseph-bonanno','attended','corroborated')

s='wp-colombo'
person('joseph-colombo','Joseph Colombo','Boss of the Colombo family (1964–1971)',['american-mafia','colombo-family','american-commission'],
 'Brooklyn-born member of the Profaci family who was given the family as a reward after he revealed the 1963 Bonanno–Magliocco plot against other Commission bosses; the family is named after him. In 1970 he founded the Italian-American Civil Rights League. On 28 June 1971 he was shot three times by Jerome A. Johnson and died of his injuries in 1978.',
 [fact('1963','Revealed the Bonanno–Magliocco plot and was awarded the Profaci family.','corroborated',[ev(s,note='Cites refs [12] and [13] of the article.')]),
  fact('1970-04','Founded the Italian-American Civil Rights League.','corroborated',[ev(s,note=NF)]),
  fact('1971-06-28','Shot three times in the head and neck by Jerome A. Johnson.','corroborated',[ev(s,note='Cites ref [1] of the article.')],event='shooting-colombo'),
  fact('1978-05-22','Died of cardiac arrest resulting from his injuries at St Luke\'s Hospital, Newburgh, New York.','corroborated',[ev(s,note='Cites ref [1] of the article.')])],
 born=B('1923-06-16','new-york',s,'Born in Brooklyn (cites ref [1]).'),died=B('1978-05-22','newburgh-ny',s,'Cites ref [1].'),
 gaps=['His start as boss (1964) comes from an uncited succession table'])
hr('boss','joseph-colombo','colombo-family','corroborated',[ev(s,note='Cites ref [13]; the 1964–1971 range is uncited.')],'1964','1971-06-28',role='Boss',rank='boss',sa=True)
rel(ds,A,'betrayal','joseph-colombo','joseph-bonanno','corroborated',[ev(s,note='Cites refs [12] and [13] of the article.')],'1963',notes='Colombo revealed the Bonanno–Magliocco plot.')
ds.save(); print('ok')
