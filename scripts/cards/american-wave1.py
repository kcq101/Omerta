# American Connection, wave 1: the American Mafia, its Commission, the Five Families, and the
# Sicilian links (Castellammare, Gambino–Inzerillo, Sindona's fake kidnapping, Frank Cali).
import sys,json; sys.path.insert(0,'/home/user/omerta/scripts/cards')
from lib import *
exec(open('/home/user/omerta/scripts/cards/_common.py').read())
def L(id,name,lon,lat):
    if not any(x['id']==id for x in ds.d['locations']): ds.d['locations'].append({'id':id,'name':name,'coords':[lon,lat],'region':'international','kind':'city','coordsNote':'Approximate centre point for display; not a historical boundary.'})
def O(id,name,native,kind,parent,seat,summary,evs,**kw):
    o={'id':id,'name':name,'nativeName':native,'kind':kind,'region':'international','seat':seat,'summary':summary,'evidence':evs,'research':'in-progress',**kw}
    if parent: o['parent']=parent
    ds.upsert('organizations',o)
def person(id,name,role,orgs,summary,facts,born=None,died=None,gaps=None,category='mafia',aliases=None,fullName=None):
    if id not in P:
        p={'id':id,'name':name,'category':category,'image':None,'born':born,'died':died,'aliases':aliases or [],'facts':[]}; ds.d['people'].append(p); P[id]=p
    p=P[id]; p.update(name=name,role=role,orgs=orgs,summary=summary,facts=facts,born=born or p.get('born'),died=died or p.get('died'),research={'status':'tertiary-index','gaps':gaps or []})
    if aliases: p['aliases']=aliases
    if fullName: p['fullName']=fullName
def B(date,place,s,note=None): return {'date':date,'place':place,'evidence':[ev(s,note=note)]}
for sid,t,pg in [('wp-luciano','Lucky Luciano','Lucky_Luciano'),('wp-maranzano','Salvatore Maranzano','Salvatore_Maranzano'),('wp-bonanno','Joseph Bonanno','Joseph_Bonanno'),
  ('wp-carlo-gambino','Carlo Gambino','Carlo_Gambino'),('wp-cali','Frank Cali','Frank_Cali'),('wp-john-gambino','John Gambino','John_Gambino')]: src(sid,t,pg,'en')
L('tucson','Tucson',-110.9747,32.2226); L('staten-island','Staten Island',-74.1502,40.5795); L('havana','Havana',-82.3666,23.1136); L('apalachin','Apalachin, New York',-76.1547,42.0695)

O('american-mafia','American Mafia','Cosa Nostra (United States)','organization',None,'new-york',
 'The Italian-American Mafia, organised after the Castellammarese War of 1930–31 into families, five of them in New York, under a Commission of bosses that Lucky Luciano set up in 1931. Many of its founders came from western Sicily, and its ties with Sicilian Cosa Nostra ran through kinship (the Gambino and Inzerillo families of Passo di Rigano), meetings (Palermo, 1957) and the heroin trade.',
 [ev('wp-luciano',note='Cites The New York Times, 20 November 1986 ("The Commission\'s Origins").'),ev('wp-maranzano',note='Cites Raab, Five Families (2005).')],color='#2f4a6d',structure='families-commission')
O('american-commission','The Commission (United States)','The Commission','body','american-mafia','new-york',
 'Governing body of the American Mafia, proposed by Lucky Luciano at a meeting in Chicago in 1931 after Maranzano\'s murder, with the boss of each family represented.',[ev('wp-luciano',note='Cites The New York Times, 20 November 1986.')])
fam=[('genovese-family','Genovese family','Luciano\'s family (later named after Vito Genovese); Luciano was its first official boss, 1931–1946.'),
     ('bonanno-family','Bonanno family','Maranzano\'s family, taken over by Joseph Bonanno after Maranzano\'s murder in September 1931; Castellammarese in origin, with strong ties to western Sicily.'),
     ('gambino-family','Gambino family','The Mangano family until Albert Anastasia\'s murder in October 1957, when Carlo Gambino took it over and it took his name. Through Gambino relatives from Passo di Rigano it was tied to the Inzerillo family of Palermo.'),
     ('lucchese-family','Lucchese family','The Gagliano family of 1931, later named after Tommy Lucchese.'),
     ('colombo-family','Colombo family','The Profaci family of 1931, later named after Joseph Colombo.')]
for id,name,summ in fam:
    O(id,name,name,'family','american-mafia','new-york','One of the five New York families created in 1931. '+summ,[ev('wp-maranzano',note='Cites Raab, Five Families (2005).')])

event(ds,'castellammarese-war','Castellammarese War','1930-02-26','new-york','war',
 'War for control of the New York Mafia between Joe Masseria and Salvatore Maranzano, leader of the Castellammare del Golfo faction, which escalated after the murder of Gaetano Reina on 26 February 1930. It ended when Luciano, Masseria\'s lieutenant, secretly sided with Maranzano and had Masseria killed in a Coney Island restaurant on 15 April 1931.',
 'corroborated',[ev('wp-luciano',note='Cites Casillo, Gangster Priest (2006); The New York Times, 29 June 2012; Raab, Five Families (2006), p. 31.')],
 [part('salvatore-maranzano','leader of the Castellammarese faction','corroborated'),part('lucky-luciano','Masseria\'s lieutenant; switched sides','corroborated')],['american-mafia'],endDate='1931-04-15')
event(ds,'murder-maranzano','Murder of Salvatore Maranzano','1931-09-10','new-york','murder',
 'Four gunmen posing as government agents stabbed and shot Salvatore Maranzano in his office in the New York Central Building, 230 Park Avenue, Manhattan, on Luciano\'s orders. Luciano then created the Commission; Joseph Bonanno took over most of Maranzano\'s family.',
 'corroborated',[ev('wp-maranzano',note='Cites Time, 7 December 1998; Crime Library.'),ev('wp-luciano',note='Cites Cohen, Tough Jews (1999), pp. 65–66.')],
 [part('salvatore-maranzano','killed','corroborated'),part('lucky-luciano','ordered the murder','corroborated')],['american-mafia','bonanno-family'])
event(ds,'apalachin-meeting','Apalachin meeting','1957-11-14','apalachin','meeting',
 'Police broke up a gathering of mafiosi at Joseph Barbara\'s home in Apalachin, New York, a month after the Palermo meetings of October 1957. Carlo Gambino is thought to have attended but was not apprehended; Joseph Bonanno was reported there but denied it. Convictions from the raid were overturned on appeal in 1960.',
 'corroborated',[ev('wp-carlo-gambino',note='Cites refs [40] and [7] of the article.'),ev('wp-bonanno',note='Cites refs [20]–[25] of the article.')],
 [part('carlo-gambino','thought to have attended; not apprehended','alleged'),part('joseph-bonanno','reported present; he denied it','alleged')],['american-mafia'])
event(ds,'sindona-fake-kidnapping','Sindona\'s staged kidnapping','1979-08','new-york','attack',
 'The banker Michele Sindona disappeared from New York in August 1979 in a staged kidnapping, organised with John Gambino\'s help, that covered an 11-week secret trip to Sicily before his fraud trial.',
 'corroborated',[ev('wp-john-gambino',note='Cites ref [4] of the article.')],[part('michele-sindona','staged his own kidnapping','corroborated'),part('john-gambino','obtained a false passport and helped stage it','corroborated')],['american-mafia','cosa-nostra'])
event(ds,'operation-old-bridge','Operation Old Bridge','2008-02-07','new-york','arrest',
 'Joint US–Italian operation against the Gambino family and its Sicilian partners: Frank Cali and 61 others were arrested in New York and charged with federal racketeering offences.',
 'corroborated',[ev('wp-cali',note='Cites ref [7] of the article.')],[part('frank-cali','arrested','corroborated')],['gambino-family','cosa-nostra'],notes='The article dates the arrests to 8 February 2008; most sources give 7 February. Date to be checked against the indictment.')
event(ds,'murder-frank-cali','Murder of Frank Cali','2019-03-13','staten-island','murder',
 'Frank Cali, acting boss of the Gambino family, was shot outside his home on Hilltop Terrace, Todt Hill, Staten Island, and died in hospital. Anthony Comello, 24, was arrested three days later; found unfit for trial in 2020, he later pleaded guilty to manslaughter.',
 'corroborated',[ev('wp-cali',note='Cites refs [23], [25], [31] and [35] of the article.')],[part('frank-cali','killed','corroborated')],['gambino-family'])

s='wp-luciano'
person('lucky-luciano','Charles "Lucky" Luciano','First boss of the Genovese family; founder of the Commission',['american-mafia','genovese-family','american-commission'],
 'Born Salvatore Lucania in Lercara Friddi, Sicily, he emigrated to New York at eight. A gunman for Joe Masseria, he switched sides in the Castellammarese War, arranged Masseria\'s murder in April 1931 and Maranzano\'s in September, and then created the Commission. He headed what became the Genovese family until 1946. Convicted in 1936 of compulsory prostitution and sentenced to 30–50 years, he had his sentence commuted on condition of deportation and was sent to Italy in 1946. He died at Naples airport in 1962.',
 [fact('1906','Emigrated with his family to New York\'s Lower East Side.','corroborated',[ev(s,note='Cites Biography.com.')]),
  fact('1931-04-15','Arranged the murder of Joe Masseria in a Coney Island restaurant.','corroborated',[ev(s,note='Cites The New York Times, 29 June 2012; Raab (2006), p. 31.')],event='castellammarese-war'),
  fact('1931-09-10','Ordered the murder of Salvatore Maranzano.','corroborated',[ev(s,note='Cites Cohen, Tough Jews (1999), pp. 65–66.')],event='murder-maranzano'),
  fact('1931','Proposed the Commission at a meeting in Chicago.','corroborated',[ev(s,note='Cites The New York Times, 20 November 1986.')]),
  fact('1936-06-18','Sentenced to 30 to 50 years after his conviction on 62 counts of compulsory prostitution in a case prosecuted by Thomas E. Dewey.','judicial',[ev(s,note='Cites The New York Times, 8 and 19 June 1936.')],finding='Convicted 7 June 1936 (New York state court); 30–50 years.'),
  fact('1946-01-03','Sentence commuted by Governor Dewey on condition of deportation; he sailed for Italy on 10 February 1946.','official',[ev(s,note='Cites The New York Times, 4 January and 11 February 1946.')]),
  fact('1946-10','Moved secretly to Havana, where the Havana Conference followed in December.','corroborated',[ev(s,note='Cites English, Havana Nocturne (2008), p. 3.')]),
  fact('1962-01-26','Died of a heart attack at Naples airport.','corroborated',[ev(s,note='Cites The New York Times, 27 January 1962.')])],
 born=B('1897-11-24','lercara-friddi',s,'Cites Encyclopaedia Britannica.'),died=B('1962-01-26','naples',s),fullName='Salvatore Lucania',
 aliases=[{'name':'Salvatore Lucania','evidence':[ev(s)]},{'name':'Lucky Luciano','evidence':[ev(s)]}],gaps=['Court records of the 1936 case not consulted'])
hr('boss','lucky-luciano','genovese-family','corroborated',[ev(s,note=NF)],'1931','1946',role='First official boss',rank='boss')
hr('founder','lucky-luciano','american-commission','corroborated',[ev(s,note='Cites The New York Times, 20 November 1986.')],'1931',role='Proposed the Commission',rank='member')

s='wp-maranzano'
person('salvatore-maranzano','Salvatore Maranzano','Castellammarese leader; self-declared "boss of all bosses" (1931)',['american-mafia','bonanno-family'],
 'Castellammare del Golfo mafioso sent to the United States, according to Sifakis, by Vito Cascio Ferro. He led the Castellammarese faction against Joe Masseria in 1930–31, then organised New York\'s gangs into five families and declared himself "boss of all bosses". Luciano had him killed in his Park Avenue office on 10 September 1931.',
 [fact('1925','Settled in Brooklyn (commonly cited year of arrival).','corroborated',[ev(s,note='Cites Raab (2005); Critchley (2008).')],approx=True),
  fact('1930','Went to war with Joe Masseria for control of the American Mafia.','corroborated',[ev(s,note='Cites Raab (2005); Sifakis (1987).')],event='castellammarese-war'),
  fact('1931','Reorganised New York\'s gangs into five families and declared himself "boss of all bosses" at a meeting in Wappingers Falls.','corroborated',[ev(s,note='Cites Raab (2005).')]),
  fact('1931-09-10','Killed in his office at 230 Park Avenue by four gunmen posing as government agents.','corroborated',[ev(s,note='Cites Time, 7 December 1998.')],event='murder-maranzano')],
 born=B('1886-07-31','castellammare-del-golfo',s,NF),died=B('1931-09-10','new-york',s),gaps=['Birth date has no footnote'])
hr('boss','salvatore-maranzano','bonanno-family','corroborated',[ev(s,note='Cites Raab (2005).')],'1931','1931-09-10',role='Head of the Castellammarese family; "boss of all bosses"',rank='boss')
rel(ds,A,'betrayal','lucky-luciano','salvatore-maranzano','corroborated',[ev(s,note='Cites Raab (2005); Time, 7 December 1998.')],'1931-09-10',notes='Luciano had him killed months after their alliance against Masseria.')
rel(ds,A,'associate','vito-cascio-ferro','salvatore-maranzano','alleged',[ev(s,note='Cites Sifakis, The Mafia Encyclopedia (2005), p. 56.')],notes='Sifakis writes that Cascio Ferro sent Maranzano to take control of US Mafia operations; not corroborated by other sources consulted.')

s='wp-bonanno'
person('joseph-bonanno','Joseph Bonanno','Boss of the Bonanno family (1931–1968)',['american-mafia','bonanno-family','american-commission'],
 'Born in Castellammare del Golfo, he returned to the United States in 1924 and became the protégé of Salvatore Maranzano, whose family he took over after Maranzano\'s murder in 1931. He reportedly attended the October 1957 Palermo meetings at the Grand Hotel et des Palmes. His 1963 plot against rival Commission bosses, his claimed kidnapping in October 1964 and the "Banana War" ended with his retirement in 1968. He died in Tucson in 2002, aged 97.',
 [fact('1924','Entered the United States as a stowaway on a Cuban fishing boat to Tampa.','corroborated',[ev(s,note='Cites ref [8] of the article.')]),
  fact('1931-09','Took over most of Maranzano\'s family after his murder.','corroborated',[ev(s,note=NF)],event='murder-maranzano'),
  fact('1957-10','Allegedly attended the meetings at the Grand Hotel et des Palmes in Palermo.','alleged',[ev(s,note='Cites ref [19] of the article.')],event='palermo-meetings-1957'),
  fact('1964-10-21','Claimed to have been kidnapped in Manhattan, allegedly by Stefano Magaddino\'s men; reappeared on 17 May 1966.','corroborated',[ev(s,note='Cites refs [9] and [34] of the article.')]),
  fact('1968','Retired as boss after a heart attack and moved to Arizona.','corroborated',[ev(s,note='Cites refs [10] and [35] of the article.')]),
  fact('1985','Sentenced to 14 months for contempt of court for refusing to testify in a federal racketeering case.','judicial',[ev(s,note='Cites refs [41] and [42] of the article.')],finding='14 months for contempt of court.'),
  fact('2002-05-11','Died of heart failure in Tucson, aged 97.','corroborated',[ev(s,note='Cites ref [9] of the article.')])],
 born=B('1905-01-18','castellammare-del-golfo',s),died=B('2002-05-11','tucson',s),gaps=['The article gives his tenure as 1931–1968 in the text and 1931–1965 in a table'])
hr('boss','joseph-bonanno','bonanno-family','corroborated',[ev(s,note=NF)],'1931-09','1968',role='Boss',rank='boss',ea=True)
rel(ds,S,'succeeded','salvatore-maranzano','joseph-bonanno','corroborated',[ev(s,note=NF)],'1931-09',notes='Bonanno took over most of Maranzano\'s family.')
rel(ds,A,'mentor','salvatore-maranzano','joseph-bonanno','corroborated',[ev(s,note='Cites ref [8] of the article.')])
addpart('palermo-meetings-1957','joseph-bonanno','allegedly attended','alleged')

s='wp-carlo-gambino'
person('carlo-gambino','Carlo Gambino','Boss of the Gambino family (1957–1976)',['american-mafia','gambino-family','american-commission'],
 'Born in Palermo, he entered the United States as a stowaway in 1921. After Albert Anastasia\'s murder in October 1957 he took over the Mangano family, which took his name, and after Vito Genovese\'s imprisonment he became the dominant figure on the Commission. He is thought to have been at Apalachin in November 1957. He died of natural causes at his Massapequa home in 1976, naming his cousin and brother-in-law Paul Castellano as his successor.',
 [fact('1921-12-23','Entered the United States at Norfolk, Virginia, as a stowaway on the SS Vincenzo Florio.','corroborated',[ev(s,note='Cites ref [4] of the article.')]),
  fact('1957-10-25','Took over the Mangano family after Albert Anastasia\'s murder.','corroborated',[ev(s,note='Cites refs [28]–[30] of the article.')]),
  fact('1957-11-14','Thought to have attended the Apalachin meeting; not apprehended.','alleged',[ev(s,note='Cites refs [40] and [7] of the article.')],event='apalachin-meeting'),
  fact('1976-10-15','Died at his home in Massapequa, New York, aged 74.','corroborated',[ev(s,note='Cites refs [68]–[70] of the article.')])],
 born=B('1902-08-24','palermo',s),died=B('1976-10-15',None,s),gaps=['His kinship with the Gambinos of Passo di Rigano is described elsewhere only as "distant cousins"'])
hr('boss','carlo-gambino','gambino-family','corroborated',[ev(s,note='Cites refs [28]–[30] of the article.')],'1957-10-25','1976-10-15',role='Boss',rank='boss')
hr('member','carlo-gambino','american-commission','corroborated',[ev(s,note=NF)],'1957',role='Dominant figure after Genovese\'s imprisonment',rank='member',sa=True)

s='wp-john-gambino'
person('john-gambino','John Gambino','Cherry Hill Gambinos; heroin trafficker between Palermo and New York',['american-mafia','gambino-family','passo-di-rigano'],
 'Born in Palermo, from the Passo di Rigano district shared with the Inzerillos, with whom the Gambinos formed a transatlantic family. With his brothers Rosario and Giuseppe he led the "Cherry Hill Gambinos" of New Jersey, distant cousins of Carlo Gambino who did not owe him allegiance, and was the US end of a Sicilian heroin consortium. In 1979 he helped stage Michele Sindona\'s fake kidnapping. After the 1981 killing of Salvatore Inzerillo the Gambinos sheltered surviving Inzerillos in the US. He pleaded guilty to racketeering in 1994 and died in 2017.',
 [fact('1979-08','Obtained a false passport and helped stage Michele Sindona\'s kidnapping, covering a secret trip to Sicily.','corroborated',[ev(s,note='Cites ref [4] of the article.')],event='sindona-fake-kidnapping'),
  fact('1981','The Gambinos in New York helped surviving Inzerillos take refuge in the United States.','corroborated',[ev(s,note='Cites refs [5] and [6] of the article.')],event='second-mafia-war'),
  fact('1985','Italian Supreme Court confirmed his in-absentia sentence of six and a half years for heroin trafficking.','judicial',[ev(s,note='Cites ref [10] of the article.')],finding='Six years and six months (in absentia, Palermo); confirmed by the Court of Cassation, 1985.'),
  fact('1994-06','Pleaded guilty to racketeering covering 1975–1992; sentenced to 15 years.','judicial',[ev(s,note='Cites refs [16] and [18] of the article.')],finding='Guilty plea; 15 years\' imprisonment.'),
  fact('2017-11-16','Died of natural causes in New York, aged 77.','corroborated',[ev(s,note='Cites ref [24] of the article.')])],
 born=B('1940-08-22','palermo',s,NF),died=B('2017-11-16','new-york',s))
rel(ds,F,'relative','carlo-gambino','john-gambino','corroborated',[ev(s,note='Cites ref [3] of the article.')],notes='Distant cousins; John Gambino did not owe Carlo allegiance.')
rel(ds,A,'associate','john-gambino','michele-sindona','corroborated',[ev(s,note='Cites ref [4] of the article.')],'1979-08')
rel(ds,A,'ally','john-gambino','salvatore-inzerillo','corroborated',[ev(s,note='Cites ref [4] of the article.')],end='1981-05-11',notes='The Gambinos and Inzerillos of Passo di Rigano formed a transatlantic family.')

s='wp-cali'
person('frank-cali','Frank Cali','Acting boss of the Gambino family (2015–2019)',['american-mafia','gambino-family'],
 'New York-born Gambino mafioso married to Rosaria Inzerillo, of the Palermo Inzerillo family; Italian investigators said he supported the Inzerillos\' return to Palermo. The FBI told Italian authorities in 1997 that he had been made; he became underboss by 2012 and acting boss in 2015. Arrested in Operation Old Bridge in 2008, he pleaded guilty to extortion conspiracy. He was shot dead outside his Staten Island home in March 2019.',
 [fact('1997-01','The FBI reported to Italian authorities that he had been made a member of the Gambino family.','official',[ev(s,note='Cites ref [1] of the article.')]),
  fact('2008-02','Arrested in Operation Old Bridge and charged with racketeering.','corroborated',[ev(s,note='Cites ref [7] of the article.')],event='operation-old-bridge'),
  fact('2008-06-04','Pleaded guilty to conspiring to extort money from Joseph Vollaro; the article\'s infobox gives a 10-month sentence.','judicial',[ev(s,note=NF)],finding='Guilty plea to extortion conspiracy; 10 months (per the infobox; not footnoted).'),
  fact('2012-10','Identified as underboss of the Gambino family.','corroborated',[ev(s,note='Cites refs [16] and [17] of the article.')]),
  fact('2015-08','Reported to have become acting boss.','corroborated',[ev(s,note='Cites ref [20] of the article.')]),
  fact('2019-03-13','Shot dead outside his home in Todt Hill, Staten Island.','corroborated',[ev(s,note='Cites ref [23] of the article.')],event='murder-frank-cali')],
 born=B('1965-03-26','new-york',s),died=B('2019-03-13','staten-island',s),fullName='Francesco Paolo Augusto Cali')
hr('boss','frank-cali','gambino-family','corroborated',[ev(s,note='Cites ref [20] of the article.')],'2015-08','2019-03-13',role='Acting boss',rank='regent')
hr('deputy','frank-cali','gambino-family','corroborated',[ev(s,note='Cites refs [16] and [17] of the article.')],'2012-10','2015-08',role='Underboss',rank='underboss')

ds.save(); print('ok')
