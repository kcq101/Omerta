# Life stories, batch 14: American Mafia (Profaci, Magaddino, Galante, Frank Cali).
import sys; sys.path.insert(0, '/home/user/omerta/scripts/profiles')
from _prof import *
src('wp-joseph-profaci', 'Joseph Profaci', 'Joseph_Profaci')
src('wp-stefano-magaddino', 'Stefano Magaddino', 'Stefano_Magaddino')
src('wp-carmine-galante', 'Carmine Galante', 'Carmine_Galante')
src('wp-frank-cali', 'Frank Cali', 'Frank_Cali')
def pf(n): return ev('wp-joseph-profaci', note=n)
def mg(n): return ev('wp-stefano-magaddino', note=n)
def gl(n): return ev('wp-carmine-galante', note=n)
def fc(n): return ev('wp-frank-cali', note=n)

save_bio('joseph-profaci', "The \"Olive Oil King\" of Brooklyn: founder of what became the Colombo family, devout, miserly, and the target of the Gallo revolt.", [
S('start', 'From Villabate to Brooklyn',
 P("Giuseppe \"Joe\" Profaci was born in {{villabate|Villabate}}, near Palermo, on 2 October 1897. In 1920 he spent a year in a Palermo prison for theft. He reached New York on 4 September 1921, tried a grocery and bakery in Chicago that failed, and in 1925 moved to New York and into olive oil imports. He became a US citizen in 1927.",
   pf('Cites refs [1], [2]; birth and arrival have no footnote.')),
 P("On 5 December 1928 he attended a mob meeting in Cleveland that recognised the Profaci family in Brooklyn; police raided it, but the business was already done. Why the New York gangs gave power to a newcomer is unclear: his family's Sicilian ties, perhaps to the Villabate Mafia, or his olive oil contacts have been suggested. By 1930 he ran numbers, prostitution, loansharking and narcotics in Brooklyn. Sources disagree on whether he stayed neutral in the {{castellammarese-war|Castellammarese War}} or backed {{salvatore-maranzano|Maranzano}}; when {{lucky-luciano|Luciano}} reorganised New York into five families in 1931, Profaci was a boss with a seat on the {{american-commission|Commission}}, allied for some thirty years with {{joseph-bonanno|Joseph Bonanno}} and with {{stefano-magaddino|Stefano Magaddino}}.",
   pf('Cites refs [1], [2]; the Cleveland meeting, the rackets and the alliances have no footnote.')),
),
S('king', 'The Olive Oil King',
 P("Most of his money came from protection and extortion, but he kept his olive oil firm, Mamma Mia Importing, as cover against tax charges, and was called the \"Olive Oil King\". He owned some 20 other businesses, a house in Bensonhurst, a home in Miami Beach and a 328-acre estate in New Jersey with its own airstrip and a chapel copying an altar in St Peter's. A devout Catholic and Knight of Columbus, he was the subject of a 1949 petition asking the Vatican to knight him, refused after the Brooklyn District Attorney objected. His niece Rosalie remembered \"a flamboyant man who smoked big cigars\".",
   pf('Cites refs [4]–[6], [9]; the houses and his Catholic charity have no footnote.')),
 P("The IRS sued him in 1953 for over $1.5 million in back taxes, still unpaid when he died. In 1959 customs intercepted 90 wax oranges filled with 110 pounds of heroin, after police had recorded him discussing orange exports with the Sicilian mafioso Antonio Cottone in 1956; he was never prosecuted for it. Arrested at {{apalachin-meeting|Apalachin}} in 1957, he was convicted of conspiracy with 21 others in January 1960, and the verdicts were overturned that November.",
   pf('Cites refs [4], [6], [11], [12]; the Cottone call has no footnote.'), c='alleged'),
),
S('gallo', 'The Gallo revolt',
 P("His men found him miserly: each paid a $25 monthly tithe, meant for the families of imprisoned members, which mostly stayed with Profaci, and dissenters were killed. On 27 February 1961 the Gallo brothers kidnapped four of his top men, his brother Frank and underboss Joseph Magliocco among them. Profaci fled to Florida, negotiated, got the hostages back and then broke the deal: in August 1961 one Gallo man was murdered and Larry Gallo was nearly strangled in a Brooklyn club until a policeman walked in. The war cost nine murders and three disappearances.",
   pf('Cites refs [2], [13]–[16]; the tithe has no footnote.'), c='alleged'),
 P("In early 1962 {{carlo-gambino|Carlo Gambino}} and Tommy Lucchese urged him to step down; he refused, suspecting they backed the Gallos. He died of liver cancer on 6 June 1962. Magliocco succeeded him; in 1963 the Commission replaced Magliocco with {{joseph-colombo|Joseph Colombo}}, and the family became the {{colombo-family|Colombo family}}.",
   pf('Cites refs [6], [18], [20].')),
),
])

save_bio('stefano-magaddino', "\"The Undertaker\" of Buffalo, a Castellammarese who ran a funeral home and a criminal territory from Ohio to Montreal for about fifty years.", [
S('good-killers', 'The Good Killers',
 P("Stefano Magaddino was born in {{castellammare-del-golfo|Castellammare del Golfo}} on 10 October 1891; his father was the brother of {{joseph-bonanno|Joseph Bonanno}}'s maternal grandmother, and the family clans had fought the Buccellatos back home. He reached New York in 1902 and rose in the Castellammarese clan there. He is said to have orchestrated the murder of the Detroit gangster Felice Buccellato in 1917.",
   mg('Cites refs [1]–[3], [7].'), c='alleged'),
 P("In August 1921 a barber, Bartolo Fontana, confessed to killing Camillo Caiozzo in New Jersey on behalf of the \"Good Killers\", Castellammare-born mafiosi, in revenge for the 1916 murder of Magaddino's brother Pietro in Sicily. Fontana helped police set a trap: Magaddino met him at Grand Central Station to give him $30 to flee, and was arrested. The charges against him were dropped, and he left New York for Buffalo.",
   mg('Cites refs [8]–[10]; the details of the sting have no footnote.')),
),
S('buffalo', 'Buffalo',
 P("When the Buffalo boss Joseph DiCarlo died in 1922, Magaddino succeeded him, and he became a citizen in 1924. His legitimate business was the Magaddino Memorial Chapel, a funeral home in Niagara Falls; in Prohibition his real income was liquor run across the Niagara River. Later came loansharking, gambling, extortion and labour racketeering, along with linen and taxi firms. The {{buffalo-family|Buffalo family}}'s territory ran across upstate New York, west to Youngstown, Ohio, and into Canada from Fort Erie to Toronto and east to Montreal.",
   mg('Cites refs [1], [3], [12]–[17].')),
 P("He was a charter member of the {{american-commission|Commission}}, attended the Havana conference of 1946 and {{apalachin-meeting|Apalachin}} in 1957, and was sometimes asked to arbitrate between the New York families. He survived a 1936 bomb that killed his sister instead, and in 1958 a grenade thrown through his kitchen window that failed to explode. He is described as the longest-serving boss in American Mafia history.",
   mg('Cites refs [18]–[20], [24]; the 1936 bomb and his tenure have no footnote.')),
),
S('end', 'Bugged',
 P("From 1962 to 1965 the FBI bugged his funeral home, producing 76,000 pages of transcripts, later ruled illegal; on them he said \"They should kill the whole Kennedy family.\" In 1963 Bonanno plotted to kill him and other bosses; {{joseph-colombo|Joseph Colombo}}, given the contract, revealed the plot instead. In October 1964 Bonanno's lawyers said he had been kidnapped in Manhattan, allegedly by Magaddino's men. Magaddino's hold weakened after 1968, when police found $500,000 at the funeral home and in his son's attic, at a time he had told his men money was too tight for Christmas bonuses. He died of a heart attack on 19 July 1974, aged 82.",
   mg('Cites refs [1], [25]–[30].'), c='alleged'),
),
])

save_bio('carmine-galante', "\"The Cigar\": Genovese's enforcer, Bonanno's man in Montreal, a heroin trafficker who took over the family, and was shot on a Brooklyn restaurant patio in 1979.", [
S('young', 'East Harlem',
 P("Carmine Galante was born in an East Harlem tenement on 21 February 1910 to parents from {{castellammare-del-golfo|Castellammare del Golfo}}; his father had been a fisherman. He was sent to reform school at ten and had left school by fifteen. He pleaded guilty to assault in 1925 and went to state prison in 1926. In 1931, after a gunfight in which a policeman and a six-year-old were wounded during a truck hijacking, he pleaded guilty to attempted robbery and received twelve and a half years; a prison report that year called him psychopathic. He was paroled in 1939.",
   gl('Cites refs [4], [6]; the reform school and the hijacking have no footnote.')),
),
S('enforcer', 'Enforcer',
 P("By 1940 he was carrying out killings for {{vito-genovese|Vito Genovese}}; the NYPD suspected him in more than eighty murders. On 11 January 1943 he allegedly shot the anti-fascist publisher Carlo Tresca in Manhattan, a killing Genovese is said to have offered as a favour to Mussolini. He was arrested as a suspect, but no one was charged.",
   gl('Cites refs [7]–[9].'), c='alleged'),
 P("In 1953 {{joseph-bonanno|Joseph Bonanno}} sent him to Montreal to run the family's rackets and drug business, importing heroin by ship and smuggling it into the US; Canada deported him in 1956. In October 1957, by then consigliere, he and Bonanno met Sicilian mafiosi in {{palermo-meetings-1957|Palermo}} about heroin. He brought young men from Castellammare, the \"zips\", as bodyguards, killers and traffickers. Indicted for drug trafficking, he was arrested in 1959 and in 1962 sentenced to twenty years.",
   gl('Cites refs [10]–[18]; the zips and the Montreal role have no footnote.'), c='alleged'),
),
S('end', 'The patio',
 P("Paroled in January 1974, he took control of the {{bonanno-family|Bonanno family}} after its boss, Philip Rastelli, went to prison in 1976. His push into narcotics alarmed the other families. The Genovese boss Frank Tieri gathered support for killing him, the retired Bonanno agreed, and the {{american-commission|Commission}} approved a contract on Rastelli's request.",
   gl('Cites refs [22]–[27].'), c='alleged'),
 P("On 12 July 1979, at 2:45 pm, three masked gunmen walked onto the patio of Joe and Mary's restaurant in Bushwick and {{murder-galante|killed him}}, his cousin Giuseppe Turano and Leonardo Coppola; his two bodyguards were unhurt. The Archdiocese of New York refused him a funeral mass. In 1987 Anthony Indelicato received forty years in the Commission trial for the three murders.",
   gl('Cites refs [28]–[32].')),
),
])

save_bio('frank-cali', "\"Franky Boy\": the Gambino family's bridge to Palermo and the Inzerillos, acting boss when he was shot outside his Staten Island home in 2019.", [
S('bridge', 'The bridge to Palermo',
 P("Frank Cali was born in New York on 26 March 1965 to parents from Palermo; his father kept a household goods shop there and a video store in Bensonhurst. He had no US police record, but was linked to the Pizza Connection investigation as a partner of Domenico Adamita, an ally of {{gaetano-badalamenti|Gaetano Badalamenti}}. He married Rosaria Inzerillo, from the family of {{salvatore-inzerillo|Salvatore Inzerillo}}, and was the nephew-in-law of {{john-gambino|John Gambino}}.",
   fc('Cites refs [1], [8], [9]; the Gambino tie has no footnote.')),
 P("In January 1997 the FBI told Italian authorities he had been absorbed into the {{gambino-family|Gambino family}}. Investigators saw him as its link to Sicily: Italian police said he was also a member of Cosa Nostra and the contact for Sicilian mafiosi visiting New York, and he reportedly backed the return to Palermo of the Inzerillos, who had fled after losing the {{second-mafia-war|Second Mafia War}}.",
   fc('Cites refs [1], [7], [10], [11].'), c='alleged'),
),
S('rise', 'Underboss and acting boss',
 P("In February 2008 he was one of 62 people arrested in {{operation-old-bridge|Operation Old Bridge}}, where prosecutors called him the Gambino \"ambassador\" to Sicilian mobsters. In June he pleaded guilty to conspiring to extort a contractor building a Staten Island speedway, and he was released in April 2009. In 2012 he was identified as underboss, and from about 2015 he was reported as acting boss; a 2018 report said he brought in Sicilian newcomers and expanded heroin and OxyContin dealing.",
   fc('Cites refs [7], [13]–[22]; the guilty plea has no footnote.'), c='alleged',
   note='The plea is reported by the article without a footnote; court records have not been consulted.'),
),
S('death', 'Todt Hill',
 P("At about 9:20 pm on 13 March 2019 a pickup truck hit his Cadillac outside his home in Todt Hill, Staten Island; after an argument the driver shot him ten times. It was reportedly the first killing of a New York boss since {{paul-castellano|Paul Castellano}}'s in 1985. Anthony Comello, 24, was arrested three days later. His lawyer said he had become obsessed with QAnon and believed Cali was part of a \"deep state\". Comello was found unfit to stand trial in 2020, and in January 2025 it emerged that he had pleaded guilty to manslaughter.",
   fc('Cites refs [22]–[35]; the Castellano comparison has no footnote.')),
),
])
