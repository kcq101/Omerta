import sys,json; sys.path.insert(0,'/home/user/omerta/scripts/cards')
from lib import *
exec(open('/home/user/omerta/scripts/cards/_common.py').read())
src('wp-la-rocca','Francesco La Rocca','Francesco_La_Rocca'); src('wp-sorci','Antonino Sorci','Antonino_Sorci'); src('wp-mancino','Rosario Mancino','Rosario_Mancino'); src('wp-zuccaro','Maurizio Zuccaro','Maurizio_Zuccaro')
loc(ds,'caltagirone','Caltagirone',14.512,37.237,within='catania')
org(ds,'caltagirone-family','Caltagirone family','Famiglia di Caltagirone','caltagirone','Cosa Nostra family founded in 1982 by Francesco La Rocca as an autonomous family in Caltagirone, province of Catania, closely aligned with the Catania family of Benedetto Santapaola.',[ev('wp-la-rocca',note='Cites ref [2] of the article.')])

s='wp-la-rocca'
promote('francesco-la-rocca','Founder and boss of the Caltagirone family; mediator',['cosa-nostra','caltagirone-family'],
 'Livestock breeder from San Michele di Ganzaria who started as a soldier of the Mazzarino family and in 1982 founded an autonomous family in Caltagirone, close to Santapaola\'s Catania family. Known as a mediator between the Catania and Palermo mafias, he reportedly sheltered Bernardo Provenzano during his time in hiding, mentored Maurizio Di Gati, and after the 1998 war tried to reorganise the factions of Enna, Agrigento and Caltanissetta. He died in custody in Bari in December 2020, aged 82.',
 [fact('1955','Initiated at eighteen by Calogero Conti, head of the Ramacca family.','corroborated',[ev(s,note=NF)],approx=True),
  fact('1982','Founded an autonomous family in Caltagirone, closely aligned with the Catania family under Benedetto Santapaola.','corroborated',[ev(s,note='Cites ref [2] of the article.')]),
  fact('1998','After a mafia war, tried with his nephew Gesualdo to reorganise the factions of Enna, Agrigento and Caltanissetta.','corroborated',[ev(s,note='Cites ref [2] of the article.')]),
  fact(None,'Reportedly hosted Bernardo Provenzano during his years in hiding.','corroborated',[ev(s,note='Cites refs [2] and [3] of the article.')]),
  fact('2020-12-22','Died in Bari, aged 82, while in custody.','corroborated',[ev(s,note='Cites refs [1] and [3] of the article.')])],
 ['Birth year (1938) and initiation date have no footnote','The article gives no arrest or sentencing dates for him'])
hr('founder','francesco-la-rocca','caltagirone-family','corroborated',[ev(s,note='Cites ref [2] of the article.')],'1982',role='Founder')
hr('boss','francesco-la-rocca','caltagirone-family','corroborated',[ev(s,note='Cites ref [2] of the article.')],'1982',role='Boss of the family',rank='boss')
rel(ds,A,'mentor','calogero-conti','francesco-la-rocca','corroborated',[ev(s,note=NF)],notes='Conti initiated him.')
rel(ds,A,'mentor','francesco-la-rocca','maurizio-di-gati','corroborated',[ev(s,note='Cites refs [2], [4] and [5] of the article.')])
rel(ds,A,'associate','francesco-la-rocca','bernardo-provenzano','corroborated',[ev(s,note='Cites refs [2] and [3] of the article.')],notes='Reportedly sheltered Provenzano.')
rel(ds,A,'ally','francesco-la-rocca','benedetto-santapaola','corroborated',[ev(s,note='Cites ref [2] of the article.')])

s='wp-sorci'
event(ds,'murder-sorci','Murder of Antonino Sorci and his son','1983-04-12','palermo','murder','Antonino "Nino" Sorci, an old Palermo mafioso once regarded as Lucky Luciano\'s lieutenant, was shot dead at about 8:15 pm at his estate in Villagrazia, Palermo, together with his son Carlo, 32.','corroborated',[ev(s,note='Cites refs [8] and [9] of the article.')],[part('antonino-sorci','victim','corroborated')],['cosa-nostra'])
promote('antonino-sorci','Palermo mafioso, "u riccu"; Luciano\'s lieutenant',['cosa-nostra'],
 'Wealthy Palermo mafioso, nicknamed "u riccu" (the rich one), with a police record for criminal association. In the mid-1950s he was regarded as Lucky Luciano\'s lieutenant in Palermo, and with Rosario Mancino he bought land on the D\'Orleans estate. He and his son Carlo were shot dead at his estate in Villagrazia in April 1983, after the fall of Stefano Bontade.',
 [fact(None,'Police records described him as having a record for criminal association.','official',[ev(s,note='Cites ref [1] of the article.')]),
  fact('1950-09','Bought two plots of land with Rosario Mancino; further D\'Orleans estate transactions followed in 1954 and 1959.','corroborated',[ev(s,note='Cites refs [1] and [5] of the article.')]),
  fact('1955','Regarded as Luciano\'s "lieutenant" in Palermo in the mid-1950s.','corroborated',[ev(s,note='Cites ref [4] of the article.')],approx=True),
  fact('1983-04-12','Shot dead with his son Carlo at his estate in Villagrazia, Palermo.','corroborated',[ev(s,note='Cites refs [8] and [9] of the article.')],event='murder-sorci')],
 ['Birth year (1904) and his role as head of the Villagrazia family have no footnote','Drug trafficking claims are uncited'],aliases=[{'name':'Nino Sorci','evidence':[ev(s)]},{'name':'u riccu','evidence':[ev(s)]}])
rel(ds,A,'associate','antonino-sorci','lucky-luciano','corroborated',[ev(s,note='Cites ref [4] of the article.')],notes='Regarded as Luciano\'s lieutenant in Palermo, mid-1950s.')
rel(ds,A,'associate','antonino-sorci','rosario-mancino','corroborated',[ev(s,note='Cites refs [1] and [5] of the article.')],'1950-09',notes='Joint land purchases.')

s='wp-mancino'
promote('rosario-mancino','Palermo heroin trafficker of the 1950s–60s, Luciano associate',['cosa-nostra','brancaccio-family'],
 'Palermo port labourer turned shipping agent, considered one of the leading Mafia heroin traffickers of the 1950s and 1960s and one of Lucky Luciano\'s trusted Sicilian associates in arranging narcotics shipments. He set up a food factory in Beirut suspected of hiding a heroin laboratory, was detained in Mexico City in 1960 with Angelo La Barbera, and was charged with criminal association in 1963. Arrested by chance in Naples in 1967, he was sentenced to four years by the Catanzaro court of assizes in 1970.',
 [fact('1933','Convicted of theft by the Palermo court of assizes (after a 1932 suspended sentence for forgery) and again by the Court of Appeal of Tripoli in 1938; later rehabilitated.','judicial',[ev(s,note='Cites ref [2] (parliamentary antimafia commission report, 1971).')],finding='Theft convictions (1933, 1938); later rehabilitated.'),
  fact('1952','Set up a food-processing factory in Beirut that authorities suspected of hiding a heroin laboratory.','official',[ev(s,note='Cites refs [2] and [7] of the article.')]),
  fact('1960','Detained in Mexico City with Angelo La Barbera and Giovanni Mira on suspicion of organising narcotics trafficking.','official',[ev(s,note='Cites refs [2] and [11] of the article.')]),
  fact('1963-06','A Palermo investigating magistrate issued a warrant charging him with criminal association; he became a fugitive.','official',[ev(s,note='Cites refs [2], [12] and [13] of the article.')]),
  fact('1967-10-20','Recognised and arrested by chance in Naples.','corroborated',[ev(s,note='Cites refs [2] and [13] of the article.')]),
  fact('1970-12','Sentenced by the Catanzaro court of assizes to four years for criminal association.','judicial',[ev(s,note='Cites refs [2] and [13] of the article.')],finding='Four years for criminal association (Catanzaro).')],
 ['Birth date and parents have no footnote','His attendance at the 1957 Grand Hotel des Palmes meeting is uncited','Date of death unknown'])
hr('member','rosario-mancino','brancaccio-family','corroborated',[ev(s,note='Cites ref [1] of the article.')],role='Affiliated with the Brancaccio family',rank='member')
rel(ds,A,'associate','rosario-mancino','lucky-luciano','corroborated',[ev(s,note='Cites refs [8]–[10] of the article.')],notes='Narcotics shipments.')
rel(ds,A,'associate','rosario-mancino','angelo-la-barbera','corroborated',[ev(s,note='Cites refs [2], [11] and [12] of the article.')],'1960')

s='wp-zuccaro'
promote('maurizio-zuccaro','Catania mafioso of the Santapaola orbit; life for murder',['cosa-nostra','catania-family'],
 'Catania mafioso, born in 1961, who according to the collaborator Santo La Causa commanded a loyal group of associates and relatives. He received a life sentence for the 1996 murder of Salvatore Vittorio, whose body was found in 2010 after an anonymous letter, and remains under investigation for the 1996 murder of Luigi Ilardo. In 2023 he received a further 20 years for mafia association in the "Zeta" investigation.',
 [fact('1996','Salvatore Vittorio disappeared (lupara bianca); the case was reopened in 2010 after an anonymous letter led to the body. Zuccaro was given life for the murder.','judicial',[ev(s,note='Cites refs [3]–[5] of the article (paragraph-level).')],finding='Life imprisonment for the murder of Salvatore Vittorio (date not given).'),
  fact(None,'Under investigation for the 1996 murder of Luigi Ilardo.','official',[ev(s,note='Cites refs [3]–[5]; none of their titles mention Ilardo.')]),
  fact('2013','Harmed his own health by bloodletting while in Ferrarotto Hospital; custody was reinstated.','corroborated',[ev(s,note='Cites refs [6] and [7] of the article.')]),
  fact('2023','Further 20 years for mafia association in the "Zeta" investigation (2016–17).','judicial',[ev(s,note='Cites refs [9]–[11] of the article.')],finding='20 years for mafia association.')],
 ['Birth year and family background (father Saro, capodecina; brother-in-law Enzo Santapaola) have no footnote','Other murder allegations rest on paragraph-level citations'])
hr('member','maurizio-zuccaro','catania-family','corroborated',[ev(s,note='Cites ref [8] (Santo La Causa\'s testimony).')],role='Commanded his own group',rank='member')
rel(ds,A,'investigated','maurizio-zuccaro','luigi-ilardo','official',[ev(s,note='Cites refs [3]–[5] of the article.')],'1996',notes='Under investigation for Ilardo\'s murder; not a verdict.')
ds.save(); print('ok')
