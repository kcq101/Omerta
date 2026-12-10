# American Connection, wave 3: Genovese, Castellano, Gotti, Magaddino (Buffalo family).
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
for sid,t,pg in [('wp-genovese','Vito Genovese','Vito_Genovese'),('wp-castellano','Paul Castellano','Paul_Castellano'),('wp-gotti','John Gotti','John_Gotti'),('wp-magaddino','Stefano Magaddino','Stefano_Magaddino')]: src(sid,t,pg,'en')
L('buffalo','Buffalo',-78.8784,42.8864); L('springfield-missouri','Springfield, Missouri',-93.2923,37.2090); L('lewiston-ny','Lewiston, New York',-79.0434,43.1726)
ds.upsert('organizations',{'id':'buffalo-family','name':'Buffalo family','nativeName':'Buffalo crime family','kind':'family','parent':'american-mafia','region':'international','seat':'buffalo',
 'summary':'Mafia family of Buffalo, New York, led from 1922 until 1974 by Stefano Magaddino of Castellammare del Golfo, a charter member of the Commission and the longest-serving boss in American Mafia history.',
 'evidence':[ev('wp-magaddino',note='Cites refs [3], [19] and [20] of the article.')],'research':'in-progress'})
event(ds,'murder-castellano','Murder of Paul Castellano','1985-12-16','new-york','murder',
 'Paul Castellano, boss of the Gambino family and a defendant in the Commission case, was shot dead outside Sparks Steak House in Manhattan. John Gotti, who watched from a car across the street, was elected boss two weeks later; his 1992 conviction included the murder.',
 'judicial',[ev('wp-castellano',note='Cites The Day (AP), 17 December 1985; The New York Times, 4 March 1992.'),ev('wp-gotti',note='Cites refs [67], [68] and [163]–[165] of the article.')],
 [part('paul-castellano','killed','corroborated'),part('john-gotti','ordered the ambush; convicted 1992','judicial')],['gambino-family'],
 finding='John Gotti was convicted on all counts of an indictment that included this murder (US District Court, E.D.N.Y., 2 April 1992).')
event(ds,'gotti-verdict','John Gotti convicted','1992-04-02','new-york','verdict',
 'A jury in the Eastern District of New York (Judge I. Leo Glasser) convicted John Gotti on all counts, including five murders, racketeering, loansharking, gambling, obstruction of justice and tax evasion, after testimony by his underboss Sammy Gravano. He was sentenced on 23 June 1992 to life without parole.',
 'judicial',[ev('wp-gotti',note='Cites refs [131], [132], [148]–[150] and [163]–[165] of the article.')],[part('john-gotti','convicted; life without parole','judicial')],['gambino-family'],
 finding='Guilty on all counts (US District Court, E.D.N.Y., 2 April 1992); life imprisonment without parole and a $250,000 fine (23 June 1992).')

s='wp-genovese'
person('vito-genovese','Vito Genovese','Boss of the Genovese family (1957–1969)',['american-mafia','genovese-family','american-commission'],
 'Born near Naples, he emigrated in 1913 and became Luciano\'s underboss in 1931. He fled to Italy in 1937 to avoid prosecution for the 1934 Boccia murder and returned in 1945. He became boss in 1957 after Frank Costello was shot and wounded, was stopped at Apalachin, and in 1959 was convicted of narcotics conspiracy and sentenced to 15 years. He died in a federal prison hospital in 1969; the family is named after him.',
 [fact('1931','Became underboss when Luciano took over the family.','corroborated',[ev(s,note=NF)]),
  fact('1937-01-10','Fled to Italy, fearing prosecution for the 1934 Boccia murder.','corroborated',[ev(s,note='Cites refs [15] and [31] of the article.')]),
  fact('1957-05-02','Frank Costello was shot and wounded by Vincent Gigante; Genovese then became boss.','corroborated',[ev(s,note='Cites ref [58] of the article.')]),
  fact('1957-11-14','Stopped at a police roadblock after the Apalachin meeting and released.','corroborated',[ev(s,note='Cites refs [67]–[71] of the article.')],event='apalachin-meeting'),
  fact('1959-04-17','Sentenced to 15 years after his conviction on 4 April 1959 for conspiracy to violate federal narcotics laws.','judicial',[ev(s,note='Cites refs [74]–[76] of the article.')],finding='Convicted 4 April 1959 (New York); 15 years\' imprisonment.'),
  fact('1969-02-14','Died of a heart attack at the US Medical Center for Federal Prisoners, Springfield, Missouri.','corroborated',[ev(s,note='Cites refs [88] and [4] of the article.')])],
 born=B('1897-11-21',None,s,'Born in Risigliano, Tufino, province of Naples (cites refs [2] and [3]).'),died=B('1969-02-14','springfield-missouri',s))
hr('deputy','vito-genovese','genovese-family','corroborated',[ev(s,note=NF)],'1931','1937-01-10',role='Underboss to Luciano',rank='underboss')
hr('boss','vito-genovese','genovese-family','corroborated',[ev(s,note=NF)],'1957','1969-02-14',role='Boss',rank='boss')
rel(ds,A,'associate','lucky-luciano','vito-genovese','corroborated',[ev('wp-luciano',note='Cites Sifakis (2005), p. 277.')],'1931')
addpart('apalachin-meeting','vito-genovese','stopped at a roadblock and released','corroborated')

s='wp-castellano'
person('paul-castellano','Paul Castellano','Boss of the Gambino family (1976–1985)',['american-mafia','gambino-family','american-commission'],
 'Brooklyn-born cousin and brother-in-law of Carlo Gambino, who chose him as successor over underboss Aniello Dellacroce. He ran the Gambino family from 1976 until he was indicted in the Commission case in 1985 and shot dead outside Sparks Steak House that December, in an ambush ordered by John Gotti.',
 [fact('1976-10','Succeeded Carlo Gambino as boss.','corroborated',[ev(s,note='Cites The New York Times, 16 October 1976; O\'Brien & Kurins, Boss of Bosses, pp. 104–105.')]),
  fact('1985-02','Arrested in the case that became the Mafia Commission Trial; released on $3 million bail.','corroborated',[ev(s,note='Cites The New York Times, 27 February 1985; Daily News, 26 February 1985.')]),
  fact('1985-12-16','Shot dead outside Sparks Steak House, Manhattan.','corroborated',[ev(s,note='Cites The Day (AP) and Eugene Register-Guard (AP), 17 December 1985.')],event='murder-castellano')],
 born=B('1915-06-26','new-york',s,NF),died=B('1985-12-16','new-york',s))
hr('boss','paul-castellano','gambino-family','corroborated',[ev(s,note='Cites The New York Times, 16 October 1976.')],'1976-10','1985-12-16',role='Boss',rank='boss')
rel(ds,S,'succeeded','carlo-gambino','paul-castellano','corroborated',[ev(s,note='Cites O\'Brien & Kurins, pp. 104–105.')],'1976-10')
rel(ds,F,'in-law','carlo-gambino','paul-castellano','corroborated',[ev(s,note=NF)],notes='Cousins; Gambino married Castellano\'s sister Catherine in 1932.')

s='wp-gotti'
person('john-gotti','John Gotti','Boss of the Gambino family (1986–1992)',['american-mafia','gambino-family'],
 'Bronx-born Gambino capo who ordered the murder of Paul Castellano in December 1985 and was named boss in January 1986. His underboss Sammy Gravano testified against him, and in April 1992 he was convicted on all counts, including five murders, and sentenced to life without parole. He died in a federal prison hospital in 2002. His family came from the province of Naples, not Sicily.',
 [fact('1986-01-15','Named boss of the Gambino family at a meeting of twenty captains.','corroborated',[ev(s,note='Cites ref [70] of the article.')]),
  fact('1992-04-02','Convicted on all counts, including the murder of Paul Castellano.','judicial',[ev(s,note='Cites refs [163] and [164] of the article.')],finding='Guilty on all counts (US District Court, E.D.N.Y.).',event='gotti-verdict'),
  fact('1992-06-23','Sentenced to life imprisonment without parole and a $250,000 fine.','judicial',[ev(s,note='Cites refs [132], [164] and [165] of the article.')],finding='Life imprisonment without parole.',event='gotti-verdict'),
  fact('2002-06-10','Died of throat cancer at the US Medical Center for Federal Prisoners, Springfield, Missouri.','corroborated',[ev(s,note='Cites refs [6] and [181] of the article.')])],
 born=B('1940-10-27','new-york',s,NF),died=B('2002-06-10','springfield-missouri',s))
hr('boss','john-gotti','gambino-family','corroborated',[ev(s,note='Cites ref [70] of the article.')],'1986-01-15','1992-04-02',role='Boss',rank='boss')
rel(ds,S,'succeeded','paul-castellano','john-gotti','corroborated',[ev(s,note='Cites ref [70] of the article.')],'1986-01-15')
rel(ds,A,'betrayal','john-gotti','paul-castellano','judicial',[ev(s,note='Cites refs [163]–[165] of the article.')],'1985-12-16',finding='Murder among the counts on which Gotti was convicted (E.D.N.Y., 1992).')

s='wp-magaddino'
person('stefano-magaddino','Stefano Magaddino','Boss of the Buffalo family (1922–1974); Bonanno\'s relative',['american-mafia','buffalo-family','american-commission'],
 'Castellammare del Golfo-born mafioso who arrived in New York in 1902 and led the Buffalo family from 1922 until his death in 1974, the longest tenure in American Mafia history. A charter member of the Commission and an attendee at Apalachin, he was related to Joseph Bonanno, whose 1964 disappearance was allegedly carried out by Magaddino\'s men.',
 [fact('1902','Arrived in New York.','corroborated',[ev(s,note='Cites ref [3] of the article.')]),
  fact('1922','Succeeded Joseph DiCarlo as boss in Buffalo.','corroborated',[ev(s,note='Cites ref [3] of the article.')]),
  fact('1957-11-14','Attended the Apalachin meeting.','corroborated',[ev(s,note='Cites refs [19] and [20] of the article.')],event='apalachin-meeting'),
  fact('1964-10-20','His men allegedly seized Joseph Bonanno outside a Park Avenue building.','alleged',[ev(s,note='Cites ref [29] of the article.')]),
  fact('1974-07-19','Died of a heart attack in Lewiston, New York, aged 82.','corroborated',[ev(s,note='Cites ref [1] of the article.')])],
 born=B('1891-10-10','castellammare-del-golfo',s),died=B('1974-07-19','lewiston-ny',s),gaps=['Exact kinship with Bonanno differs between the infobox and the text'])
hr('boss','stefano-magaddino','buffalo-family','corroborated',[ev(s,note='Cites ref [3] of the article.')],'1922','1974-07-19',role='Boss',rank='boss')
hr('member','stefano-magaddino','american-commission','corroborated',[ev(s,note='Cites refs [19] and [20] of the article.')],'1931',role='Charter member',rank='member')
rel(ds,F,'relative','stefano-magaddino','joseph-bonanno','corroborated',[ev(s,note='Cites ref [2] of the article.')],notes='Magaddino\'s father was the brother of Bonanno\'s maternal grandmother.')
rel(ds,A,'rival','stefano-magaddino','joseph-bonanno','alleged',[ev(s,note='Cites ref [29] of the article.')],'1964-10-20',notes='Bonanno\'s 1964 disappearance was allegedly carried out by Magaddino\'s men.')
addpart('apalachin-meeting','stefano-magaddino','attended','corroborated')
t=json.load(open('/home/user/omerta/scripts/wiki-titles.json'))
for k,v in {'vito-genovese':'Vito Genovese','paul-castellano':'Paul Castellano','john-gotti':'John Gotti','stefano-magaddino':'Stefano Magaddino'}.items(): t.setdefault(k,{})['en']=v
json.dump(t,open('/home/user/omerta/scripts/wiki-titles.json','w'),ensure_ascii=False,indent=1)
ds.save(); print('ok')
