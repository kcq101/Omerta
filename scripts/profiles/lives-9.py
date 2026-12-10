# Life stories, batch 9: Camorra (Bardellino, Alfieri, Luigi Giuliano, Maria Licciardi) and the bandit Salvatore Giuliano.
import sys; sys.path.insert(0, '/home/user/omerta/scripts/profiles')
from _prof import *
src('wp-antonio-bardellino', 'Antonio Bardellino', 'Antonio_Bardellino')
src('wp-carmine-alfieri', 'Carmine Alfieri', 'Carmine_Alfieri')
src('wp-luigi-giuliano', 'Luigi Giuliano', 'Luigi_Giuliano')
src('wp-maria-licciardi', 'Maria Licciardi', 'Maria_Licciardi')
def bl(n): return ev('wp-antonio-bardellino', note=n)
def al(n): return ev('wp-carmine-alfieri', note=n)
def lg(n): return ev('wp-luigi-giuliano', note=n)
def ml(n): return ev('wp-maria-licciardi', note=n)
def sg(n): return ev('wp-giuliano', note=n)

save_bio('antonio-bardellino', "The founder of the Casalesi, sworn into Cosa Nostra, who beat Cutolo and the Nuvolettas and vanished in Brazil, perhaps.", [
S('rise', 'The reference point',
 P("Antonio Bardellino was born in San Cipriano d'Aversa on 4 May 1945, and is described as one of the last old-style Camorra godfathers. He founded the {{casalesi|Casalesi}}, for a decade a confederation of families (Schiavone, Bidognetti, Zagaria, Iovine, Venosa) whose territory ran from southern Lazio to Naples. The pentito {{pasquale-galasso|Pasquale Galasso}} called him \"the reference point of all Camorra clans\". Close to {{giuseppe-calo|Pippo Calò}}'s {{porta-nuova|Porta Nuova}} family, he was one of the few camorristi sworn into Cosa Nostra: in 1975, with {{lorenzo-nuvoletta|Lorenzo Nuvoletta}} and {{michele-zaza|Michele Zaza}}, to seal a cigarette-smuggling pact. He sided with the Palermo families of {{stefano-bontade|Bontade}}, {{gaetano-badalamenti|Badalamenti}} and {{tommaso-buscetta|Buscetta}}.",
   bl('Cites refs [1]–[4]; the confederation and alliances have no footnote.')),
 P("After the 1980 earthquake the Casalesi formed a consortium of earth-moving and building firms. A fish-flour import business hid cocaine from Brazil; heroin for the {{gambino-family|Gambino family}} went in espresso filters, and when one shipment was seized he reportedly told {{john-gotti|John Gotti}}: \"Don't worry, now we're sending twice as much the other way.\"",
   bl('The Gotti remark cites ref [6]; the rest has no footnote.'), c='alleged'),
),
S('wars', 'Two wars',
 P("He was the main figure of the {{nuova-famiglia|Nuova Famiglia}} that defeated {{raffaele-cutolo|Cutolo}}'s NCO. Then he fell out with the Nuvolettas: when Riina, through them, ordered him to kill his friend Buscetta, with whom he had shared a house in Brazil, he did not. In 1984 {{ciro-nuvoletta|Ciro Nuvoletta}} was {{murder-ciro-nuvoletta|killed}} at the family farm in Marano, and two months later gunmen killed eight men of the Gionta clan at {{torre-annunziata-massacre|Torre Annunziata}}. The victory gave him almost all of Caserta and Naples. Arrested in Barcelona in November 1983, he was released on bail and vanished.",
   bl('Cites refs [7]–[10]; the Buscetta order and the 1984 attacks have no footnote.'), c='alleged'),
),
S('end', 'Búzios',
 P("According to the official account, his lieutenant {{mario-iovine|Mario Iovine}} killed him on 26 May 1988 at his home in Búzios, Brazil. The body was never found. \"I do not know, but I do not believe that he is dead,\" Buscetta told the Antimafia Commission, and in 2010 a former ally claimed he was alive. Iovine was shot in a Portuguese phone box in 1991. Five families divided the clan, among them {{francesco-schiavone|Schiavone}}'s.",
   bl('Cites refs [11]–[15].'), c='unknown',
   note='Whether and how Bardellino died has never been established.'),
),
])

save_bio('carmine-alfieri', "\"'O 'ntufato\", the angry one: head of the \"political Camorra\", once reckoned Italy's richest criminal, who turned state's witness.", [
S('rise', 'An oath at seven',
 P("Carmine Alfieri was born in Saviano, near Naples, on 18 February 1943; his nickname, 'o 'ntufato, the angry one, came from his permanent sneer. In 1953 he and his brother Salvatore swore to avenge their father's killing, and in 1956 Salvatore killed the man responsible. Carmine was initiated into the Camorra in 1974 and charged with murder in 1978.",
   al('Cites refs [2]–[4].')),
 P("A founder of the {{nuova-famiglia|Nuova Famiglia}}, he fought {{raffaele-cutolo|Cutolo}}'s NCO in a war that also killed his brother Salvatore. Police estimated that his killers alone committed up to 500 murders between 1983 and 1993; his chief hitman confessed to more than 90. When Cutolo's political protectors turned to Alfieri after the Cirillo affair and {{vincenzo-casillo|Vincenzo Casillo}} was killed in January 1983, many gangs deserted to him.",
   al('Cites refs [5]–[7].'), c='alleged'),
),
S('political', 'The political Camorra',
 P("In the war between {{antonio-bardellino|Bardellino}} and the {{nuvoletta-clan|Nuvolettas}} he sided with Bardellino. He was sentenced to life for the {{torre-annunziata-massacre|Torre Annunziata massacre}} of 1984, then acquitted on appeal, which the article attributes to political intervention. His organisation was called the \"political Camorra\" because it won public contracts through politicians, in contrast with Cutolo's \"mass Camorra\" and the Nuvolettas' \"business Camorra\".",
   al('Cites refs [8]–[10].'), c='alleged'),
),
S('pentito', 'Arrested in his pyjamas',
 P("He was arrested in his pyjamas on 11 September 1992, with personal wealth estimated at $1.2 billion, which made him the richest criminal in Italy. In March 1994, after his lieutenant {{pasquale-galasso|Pasquale Galasso}}, he turned state's witness. Both men implicated the former Interior Minister Antonio Gava and dozens of other politicians. In reprisal the Camorra killed his son Antonio, his brother Francesco, a nephew and his son-in-law.",
   al('Cites refs [11]–[16].'), c='testimony'),
),
])

save_bio('luigi-giuliano', "\"'O rre\" of Forcella: a smuggler's son who ruled the old centre of Naples for nearly thirty years, then talked.", [
S('forcella', 'The king of Forcella',
 P("Luigi Giuliano was born in Naples on 3 November 1949, the son of the smuggler Pio Vittorio Giuliano, and was called \"'o rre\", the king, and \"Lovigino\". At 14 he stole a car with {{giuseppe-misso|Giuseppe Misso}}. In the mid-1970s he succeeded his father at the head of the {{giuliano-clan|Giuliano clan}}, which controlled Forcella, the \"Casbah\" of central Naples.",
   lg('Birth cites ref [1]; the rest has no footnote.')),
 P("In 1979 the clan fell out with {{raffaele-cutolo|Cutolo}} when he demanded a cut of their gambling and lottery business, and joined {{luigi-vollaro|Luigi Vollaro}} in a death squad against him. Just before Christmas 1980 NCO men demanded $400,000 at a cigarette landing and shot one of Giuliano's men; on Christmas Eve Giuliano himself was wounded. The {{nuova-famiglia|Nuova Famiglia}} grew out of that clash. He later helped found the {{secondigliano-alliance|Secondigliano Alliance}}.",
   lg('Cites ref [5].')),
),
S('end', 'Talking',
 P("He led the clan for nearly thirty years. After his arrest in 2000 his sister {{erminia-giuliano|Erminia}} took over. In September 2002 he became a state's witness, talking about corrupt police and judges, rigged auctions and his old ally Misso. His brothers Guglielmo and Raffaele had cooperated before him. His brother Nunzio, who had broken with the Camorra in the 1980s and campaigned against it, was shot dead in Naples in March 2005, and Luigi's son Giovanni in December 2006.",
   lg('Cites refs [3], [4], [6]–[9]; his cooperation has no footnote.'), c='testimony'),
),
])

save_bio('maria-licciardi', "\"La Madrina\" of Secondigliano, the first woman to lead the clan and the Alliance, who refused to sell heroin she knew would kill.", [
S('family', 'The Princess',
 P("Maria Licciardi was born in {{secondigliano|Secondigliano}} on 24 March 1951 into a Camorra family. Her brother {{gennaro-licciardi|Gennaro}}, \"'a Scigna\", led the clan and helped found the {{secondigliano-alliance|Secondigliano Alliance}}; he died in prison in 1994. When her brothers {{vincenzo-licciardi|Vincenzo}} and Pietro and her husband were arrested, she took over, the first woman to lead the clan and the Alliance. She was called La Madrina (the godmother), La Piccolina for her height, and La Principessa.",
   ml('Cites refs [2]–[5]; her leadership has no footnote.')),
 P("She pulled about twenty clans into a loose coalition over drugs, cigarettes, protection and prostitution, breaking an old rule by trading in women bought from Albanian gangs. Police called her practical, charming, intelligent and as ruthless as any man; a journalist wrote that she ran the clan \"just like the manager of a multinational\". The pentito Gaetano Guida said talking to her was \"the same as talking with Gennaro, the boss\".",
   ml('Cites refs [6]–[8].'), c='testimony'),
),
S('war', 'The heroin of 1999',
 P("In spring 1999 a shipment of very pure heroin arrived from Istanbul. She ordered that it not be sold because it would kill users; the {{lo-russo-clan|Lo Russo clan}} sold it anyway, and eleven addicts died in April alone. The Lo Russos left the Alliance, and the war that followed, with car bombs and bazookas, killed nearly 120 people.",
   ml('Cites refs [6], [9].'), c='alleged'),
),
S('arrests', 'Fugitive',
 P("On the run from 2000, she never left her district. Police raided an attic hideout with marble floors, a grand piano and a huge Jacuzzi, and the press called her \"the Scarlet Pimpernel of Italy\". She was arrested near Melito on 14 June 2001 and released in 2009. She slipped a police operation in 2019, was declared free by a court, and was arrested at Rome's Ciampino airport on 7 August 2021, about to fly to Spain, accused of running extortion rackets.",
   ml('Cites refs [3], [5], [11]–[15].')),
),
])

save_bio('salvatore-giuliano', "The bandit of Montelepre: Robin Hood to the press, separatist colonel, author of the Portella massacre, betrayed by his closest friend.", [
S('youth', 'Grain and a gun',
 P("Salvatore Giuliano was born in {{montelepre|Montelepre}} on 16 November 1922, the youngest of four children of peasants who had worked in America to buy their land. A good student, he left school to work the farm, then traded olive oil. After the Allied landings in 1943 he joined the black market. On 2 September 1943, stopped at a Carabinieri checkpoint with two sacks of grain, he shot an officer dead and fled with a bullet in his back; on Christmas Eve he killed another.",
   sg('Cites refs [2]–[6].')),
),
S('bandit', 'Robin Hood',
 P("From the mountains he turned to robbery, extortion and kidnapping of the rich, paying villagers up to ten times the going rate for food and silence. His core band never exceeded 20 men; they killed 87 Carabinieri and 33 policemen between 1943 and 1949. He executed informers, often letting them pray first. He robbed the Duchess of Pratameno of a diamond ring he wore for the rest of his life, and borrowed a Steinbeck novel from her. He photographed himself on horseback labelled \"Robin Hood\"; the historian Eric Hobsbawm called him the last of the \"people's bandits\" and the first covered in real time by the mass media.",
   sg('Cites refs [1], [8]–[21], [80].')),
 P("In 1945 he became a colonel in EVIS, the army of the Sicilian independence movement, with Gaspare Pisciotta as his second-in-command. When the Interior Minister offered 800,000 lire for his capture, Giuliano offered 2 million for the minister.",
   sg('Cites refs [22]–[29].')),
),
S('portella', 'Portella della Ginestra',
 P("On 1 May 1947 several thousand peasants gathered for May Day at {{portella-della-ginestra|Portella della Ginestra}}. Giuliano had told his band they would fire on \"the Communists\". Volleys from the mountainside hit the crowd: eleven people died, among them a woman and three children. He later claimed he had not meant to kill. In 1952 Pisciotta and eleven others were convicted; Pisciotta named the politicians Leone Marchesano and Prince Giuseppe Alliata as conspirators, and a plaque at the site blames \"landed barons and the Mafia\".",
   sg('Cites refs [35]–[40].'), c='judicial'),
 P("He delivered centre-right votes in the 1948 election, hoping for a pardon that never came. In August 1949 his men bombed a police convoy at Bellolampo, killing eight. Colonel Ugo Luca came with 500 more Carabinieri, and the Mafia, which had protected him, began helping the police.",
   sg('Cites refs [41]–[53].'), c='corroborated'),
),
S('death', 'Castelvetrano',
 P("Pisciotta was persuaded to betray him. In {{castelvetrano|Castelvetrano}}, on 5 July 1950, he {{death-giuliano|shot Giuliano}} twice as he slept. The Carabinieri then shot the body and staged a story of a gunfight, which the journalist Tommaso Besozzi exposed in L'Europeo. At the Viterbo trial Pisciotta admitted the killing and named politicians, including the Interior Minister Mario Scelba; on 10 February 1954 he was poisoned with strychnine in the Ucciardone prison.",
   sg('Cites refs [58]–[68].'), c='testimony'),
 P("Historians still argue about what he was: a Mafia tool, \"a tool of the landowners and conservatives\", or \"an outlaw who accommodated himself to the existing structure of power\". In 2010 his body was exhumed, and DNA gave a 90% likelihood that it was his. Francesco Rosi's film Salvatore Giuliano appeared in 1961.",
   sg('Cites refs [29], [72], [92], [97]–[100].')),
),
])
