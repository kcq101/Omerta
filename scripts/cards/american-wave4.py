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
for sid,t,pg in [('wp-profaci','Joseph Profaci','Joseph_Profaci'),('wp-anastasia','Albert Anastasia','Albert_Anastasia'),('wp-costello','Frank Costello','Frank_Costello')]: src(sid,t,pg,'en')
L('bay-shore-ny','Bay Shore, New York',-73.2454,40.7251)
event(ds,'shooting-costello','Frank Costello shot and wounded','1957-05-02','new-york','attack',
 'Frank Costello, acting boss of the Luciano family, was shot and wounded outside his Manhattan apartment building by Vincent Gigante. Costello then gave up power to Vito Genovese and retired. Gigante was acquitted of attempted murder.',
 'corroborated',[ev('wp-costello',note='Cites refs [40] and [41]; the retirement sentence has no footnote.'),ev('wp-genovese',note='Cites ref [58] of the article.')],
 [part('frank-costello','wounded','corroborated'),part('vito-genovese','took over as boss','corroborated')],['genovese-family'])
event(ds,'murder-anastasia','Murder of Albert Anastasia','1957-10-25','new-york','murder',
 'Albert Anastasia, boss of the family later called Gambino, was shot dead in the barber shop of the Park Sheraton Hotel in Manhattan. The article says he was killed on the orders of Vito Genovese and Carlo Gambino, but that claim has no footnote and the body treats it as speculation.',
 'corroborated',[ev('wp-anastasia',note='Cites ref [46] of the article for the shooting.')],[part('albert-anastasia','killed','corroborated')],['gambino-family'])

s='wp-profaci'
person('joseph-profaci','Joseph Profaci','Founder and boss of the family later called Colombo (1928–1962)',['american-mafia','colombo-family','american-commission'],
 'Born in Villabate, near Palermo, he served a year in a Palermo prison for theft in 1920 before emigrating to New York. He led the Brooklyn family later named after Joseph Colombo from its founding until his death in 1962, a reign marked at the end by the Gallo brothers\' revolt. He was among those stopped at the 1957 Apalachin meeting; his 1960 conspiracy conviction was overturned on appeal. His brother-in-law Joseph Magliocco succeeded him and was forced out by the Commission in 1963.',
 [fact('1920','One year in a Palermo prison for theft.','judicial',[ev(s,note='Cites refs [1] and [2] of the article.')],finding='One year for theft (Palermo).'),
  fact('1947','Returned to Villabate to visit Antonio Cottone.','corroborated',[ev('wp-cottone',note='Paragraph-level citation, ref [16] of the Cottone article.')]),
  fact('1957-11-14','Among the more than 60 men detained after the Apalachin meeting.','corroborated',[ev(s,note=NF)],event='apalachin-meeting'),
  fact('1960-11-28','The federal appeals court overturned the January 1960 conspiracy convictions of Profaci and 21 others.','judicial',[ev(s,note='Cites ref [12] of the article; the January conviction has no footnote.')],finding='Convictions overturned on appeal (28 November 1960).'),
  fact('1961-02-27','The Gallo brothers kidnapped four Profaci men, starting a war that cost nine murders and three disappearances.','corroborated',[ev(s,note='Cites refs [13] and [16] of the article.')]),
  fact('1962-06-06','Died of liver cancer at South Side Hospital, Bay Shore, New York.','corroborated',[ev(s,note='Cites ref [6] of the article.')])],
 born=B('1897-10-02','villabate',s,NF),died=B('1962-06-06','bay-shore-ny',s,'Cites ref [6] of the article.'),gaps=['Founding in 1928 and recognition in 1931 have no footnote','The order for the 1961 Gioielli killing is attributed to him without a footnote'],aliases=[{'name':'Giuseppe Profaci','evidence':[ev(s)]}])
hr('founder','joseph-profaci','colombo-family','corroborated',[ev(s,note=NF)],'1928',role='Founder')
hr('boss','joseph-profaci','colombo-family','corroborated',[ev(s,note=NF)],'1928','1962-06-06',role='Boss',rank='boss')
hr('member','joseph-profaci','american-commission','corroborated',[ev(s,note=NF)],'1931','1962-06-06',role='Member of the Commission',rank='member')
rel(ds,A,'associate','joseph-profaci','antonio-cottone','corroborated',[ev('wp-cottone',note='Paragraph-level citation, ref [16].')],'1947',notes='Profaci visited Cottone in Villabate in 1947; recorded talking with him about orange exports in 1956.')
addpart('apalachin-meeting','joseph-profaci','detained','corroborated')

s='wp-anastasia'
person('albert-anastasia','Albert Anastasia','Boss of the family later called Gambino (1951–1957)',['american-mafia','gambino-family','american-commission'],
 'Calabrian-born (as Umberto Anastasio) leader of the Murder, Inc. enforcers, nicknamed "the Mad Hatter". Nominal underboss of the Mangano family, he became boss in 1951 after Vincent Mangano disappeared, a disappearance widely assumed to be his doing but never proven. He served time for gun possession and, in 1955, for tax evasion. He was shot dead in the barber shop of the Park Sheraton Hotel on 25 October 1957.',
 [fact('1919','Entered the United States illegally after deserting a freighter.','corroborated',[ev(s,note='Cites ref [7] of the article.')]),
  fact('1923-06-06','Two years in prison for firearm possession.','judicial',[ev(s,note='Cites ref [7] of the article.')],finding='Two years for possession of a firearm.'),
  fact('1951-04-19','Vincent Mangano went missing; the Commission confirmed Anastasia as boss of the family.','corroborated',[ev(s,note='Cites refs [33]–[35]; that Anastasia had Mangano killed is only "widely assumed".')]),
  fact('1955-06-03','One year in federal prison and a $20,000 fine after pleading guilty to tax evasion.','judicial',[ev(s,note='Cites refs [40] and [41] of the article.')],finding='Guilty plea; one year and $20,000 fine.'),
  fact('1957-10-25','Shot dead in the barber shop of the Park Sheraton Hotel, Manhattan.','corroborated',[ev(s,note='Cites ref [46] of the article.')],event='murder-anastasia')],
 born=B('1902-09-26',None,s,'Born in Parghelia, Calabria, per the body (refs [4], [5]); the infobox says Tropea.'),died=B('1957-10-25','new-york',s,'Cites ref [46].'),
 gaps=['The 1921 murder conviction (later retried) has no inline footnote','That Genovese and Carlo Gambino ordered his murder has no footnote'],aliases=[{'name':'Umberto Anastasio (birth name)','evidence':[ev(s)]},{'name':'The Mad Hatter','evidence':[ev(s)]}])
hr('deputy','albert-anastasia','gambino-family','corroborated',[ev(s,note='Cites ref [32] of the article.')],end='1951-04-19',role='Nominal underboss of the Mangano family',rank='underboss')
hr('boss','albert-anastasia','gambino-family','corroborated',[ev(s,note='Cites ref [35] of the article.')],'1951','1957-10-25',role='Boss',rank='boss')

s='wp-costello'
person('frank-costello','Frank Costello','Acting boss of the Luciano family (1937–1957)',['american-mafia','genovese-family'],
 'Born Francesco Castiglia in Lauropoli, Calabria, he was brought to East Harlem as a child. Luciano made him acting boss in 1937 after Genovese fled to Italy. He was sentenced to 18 months for contempt after refusing to answer the Kefauver Committee, and to five years for tax evasion. Shot and wounded by Vincent Gigante in May 1957, he gave up power to Genovese and retired; he died in 1973.',
 [fact('1937','Appointed acting boss by Luciano after Genovese fled to Italy.','corroborated',[ev(s,note='Cites ref [33] of the article.')]),
  fact('1951','Sentenced to 18 months for contempt after refusing to answer the Senate (Kefauver) committee\'s questions.','judicial',[ev(s,note='Cites ref [6]; the year comes from the uncited infobox.')],finding='18 months for contempt of the Senate.'),
  fact('1952','Indicted for evading $73,417 in income tax; five years and a $20,000 fine.','judicial',[ev(s,note='Cites ref [6] of the article.')],finding='Five years and $20,000 fine for tax evasion.'),
  fact('1957-05-02','Shot and wounded by Vincent Gigante outside his apartment building; Gigante was acquitted of attempted murder.','corroborated',[ev(s,note='Cites refs [40] and [41] of the article.')],event='shooting-costello'),
  fact('1973-02-18','Died at Doctors Hospital, New York, after a heart attack.','corroborated',[ev(s,note='Cites ref [6] of the article.')])],
 born=B('1891-01-26',None,s,'Born in Lauropoli, Cassano allo Ionio, Calabria (cites ref [1]).'),died=B('1973-02-18','new-york',s,'Cites ref [6].'),
 gaps=['His retirement after the shooting has no footnote'],aliases=[{'name':'Francesco Castiglia (birth name)','evidence':[ev(s)]}])
hr('boss','frank-costello','genovese-family','corroborated',[ev(s,note='Cites ref [33] of the article.')],'1937','1957-05-02',role='Acting boss',rank='regent')
rel(ds,S,'succeeded','lucky-luciano','frank-costello','corroborated',[ev(s,note='Cites ref [33] of the article.')],'1937',notes='Acting boss while Luciano was imprisoned.')
rel(ds,S,'succeeded','frank-costello','vito-genovese','corroborated',[ev('wp-genovese',note='Cites ref [58] of the article.')],'1957',notes='Genovese took over after Costello was shot.')
P['vito-genovese']['facts']=[dict(f,event='shooting-costello') if f.get('date')=='1957-05-02' else f for f in P['vito-genovese']['facts']]
ds.save(); print('ok')
