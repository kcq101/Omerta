# Clan/family profiles, batch 2: American families.
import sys; sys.path.insert(0, '/home/user/omerta/scripts/profiles')
from _prof import *
src('wp-gambino-family', 'Gambino crime family', 'Gambino_crime_family')
src('wp-genovese-family', 'Genovese crime family', 'Genovese_crime_family')
src('wp-bonanno-family', 'Bonanno crime family', 'Bonanno_crime_family')
src('wp-lucchese-family', 'Lucchese crime family', 'Lucchese_crime_family')
src('wp-colombo-family', 'Colombo crime family', 'Colombo_crime_family')
src('wp-buffalo-family', 'Buffalo crime family', 'Buffalo_crime_family')
def f(s):
    return lambda n: ev(s, note=n)
g, n, b, l, co, bu = (f('wp-'+x+'-family') for x in ['gambino','genovese','bonanno','lucchese','colombo','buffalo'])

save_profile('gambino-family', "Once the most powerful Mafia family in America: concrete, the waterfront, and the Dapper Don.", [
S('roots', 'From East Harlem to the top',
 P("The family descends from the Palermitani of East Harlem under Ignazio Lupo, partner of Giuseppe Morello, and then from the gang of Salvatore \"Toto\" D'Aquila, the largest Italian gang in New York until D'Aquila was killed in 1928 on Joe Masseria's orders. After the {{castellammarese-war|Castellammarese War}}, {{lucky-luciano|Lucky Luciano}} put Vincent Mangano in charge of the D'Aquila–Mineo gang. With Prohibition over, the family moved into extortion, union racketeering and gambling, and {{albert-anastasia|Albert Anastasia}}, the operating head of Murder, Inc., built power on the Brooklyn and Manhattan docks through the longshoremen's union.",
   g('Origins cite refs [19]–[32]; the post-Prohibition rackets and Anastasia on the waterfront have no footnote.')),
 P("Mangano vanished in 1951 and Anastasia, generally believed to have killed him, became boss. On 25 October 1957 Anastasia was {{murder-anastasia|shot dead}} in a hotel barbershop; many historians believe {{carlo-gambino|Carlo Gambino}} ordered it. Gambino then made the family the most powerful in the United States, helped by Meyer Lansky's offshore casinos, and extended his influence over the Lucchese and Genovese families and the Teamsters' Local 282.",
   g('Cites refs [33]–[44]; Local 282 has no footnote.')),
),
S('money', 'Concrete, airports and the "white-collar" rackets',
 P("When Gambino died in 1976 he chose his brother-in-law {{paul-castellano|Paul Castellano}} over the underboss Aniello Dellacroce, splitting the family. Castellano took the white-collar rackets and Dellacroce the traditional ones. The family profited from concrete through the firm Scara-Mix and a \"Concrete Club\" that paid a two per cent cut to the Commission, while the DeMeo crew, accused of 74 to 200 murders, served Castellano.",
   g('Cites refs [50]–[58]; the DeMeo crew figure is an allegation.')),
),
S('gotti', 'The Dapper Don',
 P("{{john-gotti|John Gotti}}, Dellacroce's protégé, objected to Castellano's leadership and to the split of a Kennedy Airport hijacking. On 16 December 1985 Castellano and his driver were {{murder-castellano|shot outside Sparks Steak House}} in Manhattan, and Gotti was acclaimed boss a month later. At his peak he reportedly led a family taking $500 million a year. His tailored suits and taste for cameras made him \"the Dapper Don\"; after an acquittal in 1987, later shown to have involved a bribed juror, the press called him \"the Teflon Don\".",
   g('Cites refs [66]–[104]; "Dapper Don" has no footnote.')),
 P("The other bosses were furious at the unsanctioned killing, and a car bomb, forbidden by Mafia tradition, killed Gotti's underboss Frank DeCicco in 1986. Gotti was arrested at the Ravenite Social Club in December 1990. His underboss Sammy Gravano agreed to testify, and in 1992 Gotti {{gotti-verdict|received life without parole}}. He died in prison in 2002.",
   g('Cites refs [88]–[137].'), c='judicial'),
),
S('after', 'After Gotti',
 P("Gotti's son and brother followed him into prison. Operation Old Bridge in 2008 hit the family's ties to the Sicilian Mafia, and Sicilian-born members, the \"Zips\", gained control. The 2019 {{murder-frank-cali|killing}} of the acting boss {{frank-cali|Frank Cali}} was the first murder of a boss since Sparks. The family still had influence over Brooklyn and Staten Island piers through unions in 2012 and was linked to a 2014 cocaine plot with the 'Ndrangheta. It was estimated to have 165 made members in 2021.",
   g('Cites refs [136]–[154]; the membership figure is from the infobox.')),
),
])

save_profile('genovese-family', "\"The Ivy League of the underworld\": the oldest, richest and most secretive of the Five Families.", [
S('roots', 'The first family',
 P("The Genovese family grew out of the Morello gang of East Harlem, described as the first Mafia family in New York. Giuseppe Morello came from Corleone in 1892; with Ignazio \"the Wolf\" Lupo he ran a counterfeiting ring until both were jailed in 1910. Under Joe Masseria the family built a Prohibition bootlegging business and recruited {{lucky-luciano|Lucky Luciano}}, {{frank-costello|Frank Costello}}, {{vito-genovese|Vito Genovese}} and {{albert-anastasia|Albert Anastasia}}. In 1931 Luciano had Masseria killed and then {{murder-maranzano|Salvatore Maranzano}}, and set up the Commission to settle disputes between families.",
   n('Cites refs [19]–[37].')),
 P("Luciano was jailed in 1936 for compulsory prostitution and deported in 1946. Costello survived a {{shooting-costello|1957 shooting}} and handed over to Genovese, who hosted the disastrous {{apalachin-meeting|Apalachin meeting}} later that year and was jailed in 1959 on drug charges, in a scheme Gambino is said to have helped set up.",
   n('Cites refs [46]–[61].')),
),
S('valachi', 'Breaking the silence',
 P("In 1963 Joe Valachi, a Genovese soldier, told a Senate subcommittee about the organisation's rituals and families. He was the first member to admit publicly that it existed, and he popularised the name \"Cosa Nostra\". His testimony convicted no boss, but it gave the Five Families the names they still carry.",
   n('Cites refs [44], [69]–[71].'), c='testimony'),
),
S('secrecy', 'Front bosses and the bathrobe',
 P("After Genovese the family hid its real leaders. From 1969 Philip Lombardo ruled behind a series of front bosses meant to mislead investigators; the ruse lasted until an informant revealed it in 1986. Vincent \"Chin\" Gigante, who took real control in the 1980s, ran bookmaking and loansharking and extorted garbage, shipping, trucking, construction and union businesses, traders at the Fulton Fish Market and the Javits Center, and the Feast of San Gennaro until a 1995 crackdown. Members could not say his name; they pointed to their chin or made a \"C\" with their fingers. He appeared in pyjamas and a bathrobe, and his lawyers arguing he was mentally incompetent. In 1997 a jury convicted him of racketeering, and in 2003 he admitted the act.",
   n('Cites refs [72]–[97].')),
),
S('reputation', 'Reputation',
 P("The FBI considers the Genovese the most powerful of the Five Families, and it has been called the most secretive and wealthiest Mafia family in the United States. It held on to construction and labour racketeering while other families were pushed back to the street. Only eleven members and associates have ever turned state's evidence. A New York detective, Joseph Coffey, called it \"the Ivy League of the underworld\".",
   n('Cites refs [3], [13]–[17].')),
),
])

save_profile('bonanno-family', "The Castellammarese family: small, brutal, infiltrated by \"Donnie Brasco\", and the first to see its boss turn witness.", [
S('roots', 'Castellammare in Brooklyn',
 P("The family's roots are in {{castellammare-del-golfo|Castellammare del Golfo}}, where the Bonanno brothers led a clan. Its first New York boss was {{salvatore-maranzano|Salvatore Maranzano}}, who won the {{castellammarese-war|Castellammarese War}} and was killed in 1931. Luciano gave most of his operations to {{joseph-bonanno|Joseph Bonanno}}, at 26 the youngest Mafia leader in the country. Bonanno moved the family into gambling, loansharking and narcotics, extended it into California, Arizona and Canada, and limited membership to Castellammarese Sicilians, which made it one of the most tightly knit families. By the 1960s it had interests in the Fulton Fish Market, the Garment District and Kennedy Airport, and it worked with the Sicilian Mafia to import heroin.",
   b('Cites refs [2], [14], [15], [21]–[32].')),
),
S('banana', 'The Banana War',
 P("In 1963 Bonanno, with Joseph Magliocco, plotted to kill rival members of the Commission. {{joseph-colombo|Joseph Colombo}} betrayed the plan. Bonanno disappeared in October 1964, on the day he was due before a grand jury, and the family split in the \"Banana War\" until he retired to Arizona in 1968.",
   b('Cites refs [26], [33]–[39].')),
 P("In the 1970s {{carmine-galante|Carmine Galante}} took control and challenged the Gambinos for the drug trade. The Commission approved his death, and he was {{murder-galante|shot dead}} in Bushwick on 12 July 1979.",
   b('Cites refs [48]–[53].')),
),
S('brasco', 'Donnie Brasco',
 P("From September 1976 the FBI agent Joseph Pistone, under the alias \"Donnie Brasco\", lived inside the family. When his operation ended in July 1981 it produced more than 200 indictments and over 100 convictions. The family was thrown off the Commission and became the weakest of the five. The capo who had brought Pistone in was murdered.",
   b('Cites refs [17], [18], [54], [64].')),
),
S('massino', 'The last don',
 P("Joseph Massino, boss from 1991, rebuilt the family in secret: he closed social clubs, simplified the chain of command and required recruits to be vouched for over eight years. By 2000 the Bonannos were again second only to the Genovese. Forensic accountants then found tax evasion by a family associate, and made men began to cooperate for the first time. Massino was arrested in 2003 and convicted in 2004; Time called him \"the Last Don\". He then became the first sitting boss of a New York family to turn state's evidence.",
   b('Cites refs [19], [74]–[110].'), c='judicial'),
),
])

save_profile('lucchese-family', "The garment district, the airport and Goodfellas: a quiet family until the Amuso–Casso years.", [
S('roots', 'Ice boxes to the Garment District',
 P("The family began under Gaetano \"Tommy\" Reina, who by 1920 ran rackets in the Bronx and East Harlem and held a monopoly on ice-box distribution. Reina was killed in 1930 during the {{castellammarese-war|Castellammarese War}}, and Tommy Gagliano took over with Tommy Lucchese as his underboss. When Lucchese became boss in 1951 he took control of Teamsters locals, trade associations and the rackets at Idlewild (later Kennedy) Airport, and pushed into the Garment District and trucking. He cultivated New York mayors William O'Dwyer and Vincent Impellitteri and ran a narcotics network with Santo Trafficante Jr. When he died in 1967 he had spent no day in jail in 44 years.",
   l('Cites refs [13], [19]–[26].')),
),
S('corallo', 'Tony Ducks',
 P("Lucchese's chosen heir, Anthony \"Tony Ducks\" Corallo, was in prison when he died, so Carmine Tramunti ran the family until he was jailed in 1973 for financing a heroin operation tied to the French Connection. Corallo took over in 1974. He was close to the unions, the Teamsters above all, and the family's New Jersey crew ran much of the loansharking and gambling in Newark. The FBI bugged his car, and in the 1985–86 Commission trial he was convicted and given 100 years.",
   l('Cites refs [15], [27], [28]; the 1974 date has no footnote.'), c='judicial'),
),
S('violence', 'Amuso and Casso',
 P("Long seen as one of the more peaceful families, the Lucchese changed under Victor Amuso and Anthony Casso from 1986. Their reign is considered one of the most violent in Mafia history. Casso paid two New York police detectives, Louis Eppolito and Stephen Caracappa, $375,000 for their part in eight murders. Botched hits on suspected informants drove members to the government, among them the acting boss Alphonse D'Arco, the first boss of a New York family to testify. Casso himself cooperated in 1994 and admitted 15 murders; as many as half of the family's members ended up in prison.",
   l('Cites refs [16]–[17], [28]–[43]; the detectives\' role has no footnote but their 2006 convictions cite [42][43].')),
),
S('later', 'Gambling, loans and Goodfellas',
 P("In later decades the family's New Jersey faction was linked to a $2.2 billion gambling and money-laundering ring, and its gambling, loansharking and bribery were said to gross nearly $400 million. Other families call its members \"Lukes\". Its associate Henry Hill, whose life became the film Goodfellas, was tied to the 1978 Lufthansa heist at JFK airport, which took $5.875 million.",
   l('Cites refs [12], [50]–[54], [189]–[192].')),
),
])

save_profile('colombo-family', "The most unstable of the Five Families: three civil wars and a boss shot at his own rally.", [
S('roots', 'Olive oil and tribute',
 P("{{joseph-profaci|Joseph Profaci}}, an olive-oil importer from Sicily, formed a bootlegging gang in 1928 that the Commission recognised as a family in 1931. He demanded $25 a month from every soldier. A capo who refused was murdered in 1959, and the Gallo brothers rose against Profaci in the family's first war, with nine murders and three disappearances.",
   co('Cites refs [9]–[10], [21]–[27].')),
 P("When Profaci's successor joined Bonanno's plot against the Commission, the hitman given the job, {{joseph-colombo|Joseph Colombo}}, reported it and was given the family. At 41 he was the youngest boss in New York and the first born in the United States.",
   co('Cites refs [11], [29], [30].')),
),
S('league', 'The Civil Rights League',
 P("In April 1970 Colombo founded the Italian-American Civil Rights League. Officially it fought discrimination against Italian Americans; in practice it was used mainly to attack federal organised-crime investigations. The other bosses withdrew their support in 1971. On 28 June 1971 a gunman {{shooting-colombo|shot Colombo in the head}} at a League rally at Columbus Circle; he was paralysed until his death in 1978. Joe Gallo, who had refused peace, was shot dead at Umberto's Clam House in 1972.",
   co('Cites refs [22], [34]–[38].')),
),
S('rackets', 'What it did',
 P("The family's business, as listed in the record, ranged from gambling, loansharking, extortion and labour racketeering to drug trafficking, cigarette smuggling, truck hijacking, fraud and counterfeiting. Later cases involved union takeovers, lottery fraud and securities scams. After the second war the family lost rackets to the Gambinos, and the surviving Gallo crew was sent over to the Genovese in 1975.",
   co('Rackets list has no footnote; later cases cite [72], [78], [80]; the Gallo crew cites [3], [13], [32], [42].')),
),
S('persico', 'Persico and the third war',
 P("Carmine Persico dominated the family from the 1970s until his death in 2019, though from 1986 he was in prison with a 100-year term from the Commission trial. In 1991 his acting boss Victor Orena tried to take over, and the bloodiest war followed: twelve dead, among them three bystanders. The Commission considered dissolving the family and kept it out until 2002. By 2011 law enforcement thought it the weakest of the Five Families.",
   co('Cites refs [3], [14]–[18], [47]–[56].')),
),
])

save_profile('buffalo-family', "The Castellammarese outpost on the Canadian border, given Ontario by the Commission.", [
S('roots', 'Magaddino',
 P("{{stefano-magaddino|Stefano Magaddino}}, of the Castellammarese clan, reached New York from Sicily in 1902 and moved to Buffalo in 1921 to escape murder charges. He became boss the next year, grew rich on bootlegging during Prohibition, and in 1931 sat on the first Commission, which gave his family Ontario. His power faded in the 1960s; in 1968 the FBI found $500,000 hidden in his funeral home and his son's attic, and his men stopped trusting him. He died in 1974.",
   bu('Cites refs [14]–[20]; bootlegging has no footnote.')),
),
S('business', 'Unions, gambling and Canada',
 P("Under Joseph Todaro Sr. from the early 1980s, many members worked through the labourers' union Local 210. A 1989 FBI investigation counted 45 made members and tied the family to labour racketeering, bookmaking, loansharking and narcotics. Canadian police said organised crime in St. Catharines, Hamilton and Niagara Falls needed Buffalo's approval, and resentment of that tribute was later linked to the 1997 murder of the Hamilton boss Johnny Papalia.",
   bu('Cites refs [21]–[32]; Local 210 has no footnote.')),
 P("The Canadian side turned violent. Kenneth Murdock, who killed Papalia and his lieutenant Carmen Barillaro in 1997, later said the Musitano brothers had ordered it. In 2017 Domenico Violi of Hamilton was made underboss, a rare rank for a Canadian; he received eight years for drug trafficking in 2018. Pat Musitano was shot in 2019 and killed in 2020.",
   bu('Cites refs [12], [31], [32], [68], [78], [79].')),
 P("Several things weakened the family: an ageing membership, little interest among younger Italian Americans, an eleven-year federal case (1995–2006) that pushed it out of Local 210, and competition from the New York Lottery. Joseph Todaro Sr. retired in 2006.",
   bu('Cites refs [11], [39], [40].')),
 P("The family has been declared dead more than once: \"disorganized and all but penniless\" in 1998, \"all but dead\" in 2017. Arrests later in 2017 showed links stretching from New York to Buffalo and Toronto to Montreal.",
   bu('Cites refs [11], [33], [49]–[57].')),
),
])
