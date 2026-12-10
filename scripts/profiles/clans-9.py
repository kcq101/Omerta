# Clan profiles, batch 9: Barbaro, Morabito, Lo Russo.
import sys; sys.path.insert(0, '/home/user/omerta/scripts/profiles')
from _prof import *
src('wp-barbaro-ndrina', "Barbaro 'ndrina", 'Barbaro_%27ndrina')
src('wp-morabito-ndrina', "Morabito 'ndrina", 'Morabito_%27ndrina')
src('wp-lo-russo-clan', 'Lo Russo clan', 'Lo_Russo_clan')
def ba(n): return ev('wp-barbaro-ndrina', note=n)
def mo(n): return ev('wp-morabito-ndrina', note=n)
def lr(n): return ev('wp-lo-russo-clan', note=n)

save_profile('barbaro-ndrina', "Platì's clan: kidnappers in the Aspromonte, then builders and cocaine brokers outside Milan and in Australia.", [
S('who', 'Platì',
 P("The Barbaro 'ndrina of {{plati|Platì}}, in the Aspromonte, is counted by the anti-mafia directorate among the most powerful in the 'Ndrangheta. It was founded in the late nineteenth century by a Francesco Barbaro born in 1873; the ten children of his marriage produced five family branches and eight 'ndrine that dominate Platì's 'Ndrangheta. Through marriage it gave rise to the Perre and Papalia 'ndrine, and three Papalia brothers, {{domenico-papalia|Domenico}}, Rocco and {{antonio-papalia|Antonio}}, became bosses in Milan. In the 1950s a feud with the Mammoliti of Castellace cost several Barbaro lives and lasted, in its last killing, until 1978.",
   ba('Cites refs [1], [5]–[7].')),
),
S('kidnap', 'The cradle of kidnapping',
 P("In the 1980s {{francesco-barbaro|Francesco Barbaro}}, \"'u Castanu\", was known as the king of kidnapping; 17 high-profile abductions have been attributed to the clan. He was arrested in 1989 and his son {{giuseppe-barbaro|Giuseppe}} took over. When Giuseppe was {{arrest-giuseppe-barbaro|arrested}} in December 2001, police found an underground complex in the hills of Platì: tunnels near the town sewers, some wide enough for a lorry, with remote-controlled trapdoors into houses. Platì has been called the cradle of kidnapping, and victims were suspected of being held there.",
   ba('Cites refs [10]–[14].')),
),
S('north', 'Buccinasco and Griffith',
 P("From the 1970s Platì's families moved into the Milan hinterland, to Buccinasco and Corsico. Kidnapping paid in the 1970s; in the 1980s and 1990s the business moved to heroin and cocaine, including a cartel with the Sicilian family of {{mariano-agate|Mariano Agate}}. After the big anti-mafia operations the clan stopped murders and spectacular crimes and invested in construction, clubs and restaurants. In 2010 a former mayor near Milan was accused of corruption and association with the clan, and in 2025 investigators said a Barbaro–Albanian network had imported more than 3.5 tonnes of cocaine in two years.",
   ba('Cites refs [15]–[26].')),
 P("In Australia, the Woodward Royal Commission that followed the 1977 disappearance of the anti-drugs campaigner Donald Mackay named a Francesco Barbaro of Griffith, New South Wales, as a member of the Calabrian mafia involved in cannabis growing. In 2008 Pasquale \"Pat\" Barbaro was linked to 15 million ecstasy pills imported through Melbourne, then the world's largest haul; he received life in 2012.",
   ba('Cites refs [27]–[30].'), c='official'),
),
])

save_profile('morabito-ndrina', "The clan of Africo: \"Tiradrittu\", the Milan fruit market and a cocaine broker who escaped through a prison roof.", [
S('who', 'Africo',
 P("The Morabito 'ndrina was founded in the 1950s by {{giuseppe-morabito|Giuseppe Morabito}} in {{africo|Africo}}, in the Locride, and runs operations in Lombardy, in Rome's Flaminio district and abroad. Morabito, \"u Tiradrittu\", the one who shoots straight, was accused of murder after the Locri massacre of 1967 and released for lack of evidence in 1971. The 2003 Armonia investigation described a \"crimine\" uniting the Ionian coast's clans under his leadership. He was arrested in Cardeto on 18 February 2004 after twelve years on the run; the parliamentary Antimafia Commission called him even more significant than {{bernardo-provenzano|Bernardo Provenzano}}.",
   mo('Cites refs [1]–[5], [18]–[21]; the founding has no footnote.')),
),
S('money', 'Cocaine and the Ortomercato',
 P("In the 1990s the clan moved into money laundering and cocaine with Colombian cartels, using intermediaries including a former priest. In May 2007 an operation in Milan against the Morabito, Bruzzaniti and Palamara clans seized 250 kilograms of cocaine brought from South America through Dakar and Genoa; press reports tied the trade to the Ortomercato, Milan's wholesale fruit and vegetable market. In 2013 Operation Metropolis led to 20 arrests and 450 million euros in confiscations.",
   mo('Cites refs [11], [12], [25]–[28], [32].')),
),
S('rocco', 'Two Roccos',
 P("Giuseppe's son {{rocco-morabito-1960|Rocco Morabito}} was arrested in 2010. A different {{rocco-morabito|Rocco Morabito}} of Africo, born in 1966 and accused of leading an international cocaine network, was captured in Montevideo in September 2017 after 23 years on the run, living under a false Brazilian passport. In June 2019 he escaped from the city's central prison with three other inmates through a hole in the roof. He was caught in Brazil in 2021 and extradited to Italy in 2022.",
   mo('Cites refs [30], [33]–[42]. The article treats both men under one name; the split follows the person records.')),
),
])

save_profile('lo-russo-clan', "\"The Captains\" of Miano: a northern Naples clan undone when its last boss turned witness.", [
S('who', 'The Capitoni',
 P("The Lo Russo clan of {{miano|Miano}}, in northern Naples, was formed in the late 1970s by the brothers {{salvatore-lo-russo|Salvatore}}, Giuseppe, Mario and Carlo Lo Russo, \"i Capitoni\", the Captains, and controlled northern neighbourhoods for more than three decades. It joined the {{nuova-famiglia|Nuova Famiglia}} against Cutolo and afterwards the {{secondigliano-alliance|Secondigliano Alliance}}. During the {{scampia-feud|Scampia feud}} it acted as an intermediary between the {{di-lauro-clan|Di Lauro}} and the breakaway Scissionisti.",
   lr('Cites refs [2]–[4]; the Alliance and Scampia roles have no footnote.')),
 P("According to the Secondigliano Alliance's history, its break with the Alliance came in 1999, when the Lo Russo cut and sold a batch of pure heroin that Maria Licciardi had ordered withheld because it would kill users. Many people died, and the split that followed led to a war that killed 120 people.",
   ev('wp-secondigliano-alliance', note='Cites refs [2], [5] of the Secondigliano Alliance article; the Lo Russo article does not mention it.')),
),
S('fall', 'The end',
 P("Salvatore Lo Russo was arrested at his home in Capodimonte in August 2007. In April 2014 the new boss Antonio Lo Russo and his cousin Carlo were arrested in a bar in Nice, an arrest the French interior minister called a hard blow to organised crime in France; in 2017 Swiss authorities seized 20 million euros linked to the clan in Lugano. When Carlo, the last Lo Russo to command, was arrested in 2016 and became a pentito, the clan was dismantled. By 2019 it had splintered into small groups with no common direction.",
   lr('Cites refs [5]–[10].')),
),
])
