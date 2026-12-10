# American Connection, wave 2: Pizza Connection defendants and sentences.
import sys,json; sys.path.insert(0,'/tmp/seed')
from lib import *
exec(open('/home/user/omerta/scripts/cards/_common.py').read())
def person(id,name,role,orgs,summary,facts,gaps=None):
    if id not in P:
        p={'id':id,'name':name,'category':'mafia','image':None,'born':None,'died':None,'aliases':[],'facts':[]}; ds.d['people'].append(p); P[id]=p
    P[id].update(name=name,role=role,orgs=orgs,summary=summary,facts=facts,research={'status':'tertiary-index','gaps':(gaps or [])+['Birth date and place not yet taken from a source']})
src('wp-pizza','Pizza Connection Trial','Pizza_Connection_Trial','en')
s='wp-pizza'
UPI=[ev(s,note='Cites UPI, 22 June 1987.')]
e=[x for x in ds.d['events'] if x['id']=='pizza-connection-trial'][0]
e['notes']=(e.get('notes','')+' ' if e.get('notes') else '')+'English Wikipedia\'s trial article gives 30 September 1985 as the start of the trial (citing The New York Times, 3 May 2004, and La Repubblica, 4 March 1987); the date shown here comes from the earlier source. To be checked against court records.'
v=[x for x in ds.d['events'] if x['id']=='pizza-connection-verdict'][0]
v['summary']='After about 17 months, then the longest federal trial in US history, the jury in the Southern District of New York (Judge Pierre N. Leval) convicted 18 of the 19 remaining defendants of running a heroin and money-laundering network that used pizzerias as fronts; two others had pleaded guilty to lesser currency charges and Vito Badalamenti was the only one acquitted.'
v['evidence']=v['evidence']+[ev(s,note='Cites The New York Times and The Washington Post, 3 March 1987.')]
event(ds,'pizza-connection-sentencing','Pizza Connection sentences','1987-06-22','new-york','verdict',
 'Judge Pierre N. Leval sentenced the convicted Pizza Connection defendants: five received 45 years, including Gaetano Badalamenti and Salvatore Catalano, and the other thirteen terms of 15 to 40 years. During the trial Gaetano Mazzara had been murdered and Pietro Alfano seriously wounded.',
 'judicial',UPI,[part('gaetano-badalamenti','45 years and a $125,000 fine','judicial'),part('salvatore-catalano','45 years','judicial'),part('salvatore-mazzurco','35 years','judicial'),
  part('giuseppe-lamberti','35 years','judicial'),part('salvatore-lamberti','20 years','judicial')],['american-mafia','bonanno-family','cosa-nostra'],
 finding='Sentences imposed by Judge Pierre N. Leval, US District Court, Southern District of New York, 22 June 1987.')
person('salvatore-catalano','Salvatore Catalano','Pizza Connection defendant; Sicilian faction of the Bonanno family',['american-mafia','bonanno-family'],
 'Sicilian-born Pizza Connection defendant. The undercover FBI agent Joseph Pistone testified that a Bonanno faction was allied with a Sicilian faction involving Catalano, and Salvatore Contorno placed him at a 1980 meeting in Bagheria about heroin. Convicted in March 1987, he received 45 years, a $1.15 million fine and $1 million restitution.',
 [fact('1980','Attended a meeting in Bagheria about heroin, according to Salvatore Contorno.','testimony',[ev(s,note='Cites The New York Times, 3 January 1986.')]),
  fact('1987-03-02','Convicted at the Pizza Connection trial.','judicial',[ev(s,note='Cites The New York Times, 3 March 1987.')],finding='Jury verdict, US District Court (S.D.N.Y.).',event='pizza-connection-verdict'),
  fact('1987-06-22','Sentenced to 45 years, a $1.15 million fine and $1 million restitution.','judicial',UPI,finding='45 years\' imprisonment.',event='pizza-connection-sentencing')])
hr('member','salvatore-catalano','bonanno-family','testimony',[ev(s,note='Cites The New York Times, 9 February 1986 (Pistone testimony).')],role='Linked to the Sicilian faction allied with the Bonannos')
for pid,name,yrs,fine in [('salvatore-mazzurco','Salvatore Mazzurco','35','a $50,000 fine and $500,000 restitution'),('giuseppe-lamberti','Giuseppe Lamberti','35','a $150,000 fine and $500,000 restitution'),('salvatore-lamberti','Salvatore Lamberti','20','a $50,000 fine and $500,000 restitution')]:
    person(pid,name,'Pizza Connection defendant',['american-mafia'],
     f'One of the 22 Sicilian-born defendants in the Pizza Connection trial. Convicted in March 1987, he was sentenced to {yrs} years, {fine}.',
     [fact('1987-03-02','Convicted at the Pizza Connection trial.','judicial',[ev(s,note='Cites The New York Times, 3 March 1987; 626 F. Supp. 658 (S.D.N.Y. 1986) for the defendant list.')],finding='Jury verdict, US District Court (S.D.N.Y.).',event='pizza-connection-verdict'),
      fact('1987-06-22',f'Sentenced to {yrs} years, {fine}.','judicial',UPI,finding=f'{yrs} years\' imprisonment.',event='pizza-connection-sentencing')])
    addpart('pizza-connection-verdict',pid,'convicted','judicial')
person('gaetano-mazzara','Gaetano Mazzara','Pizza Connection defendant; murdered during the trial',['american-mafia'],
 'Pizza Connection defendant whom Salvatore Contorno placed at the 1980 Bagheria heroin meeting. He was murdered while the trial was under way.',
 [fact('1980','Attended a meeting in Bagheria about heroin, according to Salvatore Contorno.','testimony',[ev(s,note='Cites The New York Times, 3 January 1986.')]),
  fact('1986','Murdered during the trial.','corroborated',[ev(s,note='Cites UPI, 22 June 1987.')],approx=True)],['Date and place of his murder not given in the source consulted'])
person('pietro-alfano','Pietro Alfano','Pizza Connection defendant; Badalamenti\'s relative',['american-mafia'],
 'Pizza Connection defendant arrested in Madrid with Gaetano and Vito Badalamenti in April 1984. He was seriously wounded in a shooting during the trial.',
 [fact('1984-04-08','Arrested in Madrid with the Badalamentis.','corroborated',[ev(s,note='Cites The New York Times, 3 May 2004.')]),
  fact('1987','Seriously wounded in a shooting during the trial.','corroborated',[ev(s,note='Cites UPI, 22 June 1987.')],approx=True)],['Kinship with Badalamenti not stated in the source consulted'])
P['pietro-alfano']['role']='Pizza Connection defendant; arrested with Badalamenti'
for x in ['salvatore-catalano','gaetano-mazzara']:
    rel(ds,A,'co-conspirator','gaetano-badalamenti',x,'corroborated',[ev(s)],notes='Co-defendants in the Pizza Connection trial.')
rel(ds,A,'co-conspirator','gaetano-badalamenti','pietro-alfano','corroborated',[ev(s)],'1984',notes='Arrested together in Madrid; co-defendants.')
addpart('pizza-connection-verdict','salvatore-catalano','convicted','judicial')
vb=[x for x in ds.d['events'] if x['id']=='pizza-connection-verdict'][0]
vb['participants']=[x for x in vb['participants'] if x['person']!='vito-badalamenti']+[part('vito-badalamenti','acquitted (the only defendant acquitted)','judicial')]
ds.save(); print('ok')
# Vito Badalamenti: acquittal at the Pizza Connection trial
ds=DS(); P={p['id']:p for p in ds.d['people']}
p=P['vito-badalamenti']
p['facts']=[f for f in p['facts'] if f.get('event')!='pizza-connection-verdict']+[fact('1987-03-02','Acquitted at the Pizza Connection trial, the only defendant acquitted.','judicial',[ev('wp-pizza',note='Cites The New York Times, 28 July 1988; La Repubblica, 23 June 1987.')],finding='Acquitted (jury verdict, US District Court, S.D.N.Y.).',event='pizza-connection-verdict')]
if 'american-mafia' not in p['orgs']: p['orgs'].append('american-mafia')
ds.save(); print('vb ok')
