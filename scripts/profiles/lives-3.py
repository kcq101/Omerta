# Life stories, batch 3: Buscetta, Leggio, Messina Denaro.
import sys; sys.path.insert(0, '/home/user/omerta/scripts/profiles')
from _prof import *
def bu(n): return ev('wp-buscetta', note=n)
def le(n): return ev('wp-leggio', note=n)
def md(n): return ev('wp-messina-denaro', note=n)

save_bio('tommaso-buscetta', "\"The boss of two worlds\" who lost his sons and his faith in Cosa Nostra, and then explained it to Giovanni Falcone.", [
S('youth', 'The seventeenth child',
 P("Tommaso Buscetta was born in Palermo on 13 July 1928, the youngest of 17 children of a glazier, and grew up in the poor Kalsa district, which he escaped through crime. He became involved with the Mafia in 1945 and in the following years became a full member of the {{porta-nuova|Porta Nuova}} family, working mostly in cigarette smuggling. He married for the first time in 1944 and had three children. In 1949 he went to Argentina and then Brazil, where he opened a glassworks shop, before returning to Palermo in 1956 to smuggle cigarettes and drugs with {{angelo-la-barbera|Angelo La Barbera}} and {{salvatore-greco-ciaschiteddu|Salvatore \"Ciaschiteddu\" Greco}}.",
   bu('Cites refs [3]–[5].')),
),
S('two-worlds', 'The boss of two worlds',
 P("Wanted after the {{ciaculli-massacre|Ciaculli massacre}} of 1963, he fled through Switzerland, Mexico and Canada to the United States, and in 1968 an Italian court convicted him in his absence of two murders linked to the first Mafia war. Arrested in Brooklyn in 1970 and released, he moved to Brazil after plastic surgery and an operation on his vocal cords, and built a drug-trafficking network with the French trafficker Lucien Sarti; in February 1972 they met New York and French partners at the Copacabana Palace to set up a new route. He was known as \"Don Masino\" and \"the boss of two worlds\".",
   bu('Cites refs [1], [9]–[13].')),
 P("Brazil's military government arrested him in November 1972 and sent him to Italy, where he served a drug-trafficking sentence in the Ucciardone and in Turin. Granted partial freedom in February 1980, he fled straight back to Brazil, away from the {{second-mafia-war|war}} that {{salvatore-riina|Riina}} was starting.",
   bu('Cites refs [1], [11], [14].')),
),
S('losses', 'What the war took',
 P("On 11 September 1982 his two sons from his first marriage, Benedetto and Antonio, {{disappearance-buscetta-sons|disappeared}}; they were never found. His brother, his son-in-law, a brother-in-law and four nephews were killed, along with many allies, among them {{stefano-bontade|Stefano Bontade}}. Brazilian police arrested him in São Paulo in October 1983, and he was extradited to Italy in June 1984. There he tried to kill himself with barbiturates. When he survived, he decided he was finished with the Mafia.",
   bu('Cites refs [15]–[21].')),
),
S('falcone', 'Forty-five days with Falcone',
 P("He asked to speak to {{giovanni-falcone|Giovanni Falcone}}, and over 45 days {{buscetta-cooperation|explained}} how Cosa Nostra worked: the families, the hierarchy and the {{commission|Commission}} that governed them, all hidden until then behind omertà. His account became the \"Buscetta theorem\", and the {{maxi-trial-opens|Maxi Trial}} was built on it: 475 indicted and 338 convicted. He refused to talk to Falcone about the Mafia's politicians, saying the state was not ready for statements of that size. He also testified in New York at the {{pizza-connection-trial|Pizza Connection}} trial and lived under a new identity in the American witness protection programme.",
   bu('Cites refs [3], [22]–[31].'), c='testimony'),
 P("In 1993, in court, {{salvatore-cancemi|Salvatore Cancemi}} confessed to Buscetta that he had strangled two of his sons. Buscetta embraced him: \"You could not refuse the order. I forgive you because I know what it means to be in Cosa Nostra.\"",
   bu('Cites ref [37].'), c='testimony'),
),
S('politics', 'After Capaci',
 P("Only after Falcone and {{paolo-borsellino|Borsellino}} were killed in 1992 did he speak about politics. He named {{salvo-lima|Salvo Lima}} and Giulio Andreotti as the organisation's main political contacts and said the 1979 murder of the journalist Mino Pecorelli had been carried out in Andreotti's interest. He explained that a mafioso claimed a politician as his own, and the politician understood what he owed. Andreotti was acquitted of the Pecorelli murder in 1999.",
   bu('Cites refs [32]–[36].'), c='alleged'),
 P("Buscetta died of cancer on 2 April 2000, aged 71, in Florida, where he had lived for years under false names, and was buried under a false name in North Miami. His third wife and surviving children still live anonymously for fear of reprisal. Pierfrancesco Favino played him in Marco Bellocchio's The Traitor (2019).",
   bu('Cites refs [3], [38]–[41].')),
),
])

save_bio('luciano-leggio', "The Corleone gunman who killed his boss, beat his trials, and set the Corleonesi on the road to ruling Cosa Nostra.", [
S('youth', 'A sack of corn',
 P("Luciano Leggio was born on 6 January 1925 in {{corleone|Corleone}}, one of ten children raised in extreme poverty on a small farm; court papers of the 1960s misspelled his name \"Liggio\", and it stuck. He suffered from Pott's disease, tuberculosis of the spine, for most of his life and wore a brace. At 18 he was convicted of stealing corn, and after his release he murdered the man who had reported him. In 1945 the Corleone boss {{michele-navarra|Michele Navarra}} took him on as an enforcer; that year he killed a farmhand to take his job and forced the owner at gunpoint to sign the farm over. In prison in the late 1940s he met the 19-year-old {{salvatore-riina|Salvatore Riina}}; Riina, {{calogero-bagarella|Calogero Bagarella}} and {{bernardo-provenzano|Bernardo Provenzano}} became his men.",
   le('Cites refs [1], [9]; the early crimes and the Riina meeting have no footnote.')),
),
S('rizzotto', 'Rizzotto and Navarra',
 P("On 10 March 1948 the trade unionist {{placido-rizzotto|Placido Rizzotto}} was {{murder-rizzotto|kidnapped and murdered}}. Two men later confessed to helping Leggio abduct him and said Leggio shot him and threw the body into a 15-metre cavern. Leggio was tried twice in his absence. In June 1958 Navarra tried to have him killed; the gunmen botched it. On 2 August 1958 Navarra and a fellow doctor with no criminal links were {{murder-navarra|machine-gunned}} on a country road. Navarra's friends were hunted down until 1963, and Leggio, wanted for the murder, went into hiding as boss of Corleone.",
   le('Cites refs [2]–[7].')),
),
S('trials', 'Acquittals',
 P("He was {{arrest-leggio-1964|captured}} on 14 May 1964 at the house of Rizzotto's former girlfriend. In December 1968 he was acquitted at the Catanzaro trial of the first Mafia war, and in 1969 a court in Bari acquitted him of the Corleone murders of 1958 in a trial seen as a farce: witnesses were intimidated, judges threatened, and a fragment of a car light linked to his Alfa Romeo was swapped for one from a different car. When the magistrate {{cesare-terranova|Cesare Terranova}} appealed, Leggio checked into a clinic in Rome and then moved to Milan, where in 1971 he ordered extortion kidnappings of two Palermo businessmen's sons. He was linked to the {{murder-scaglione|murder of Sicily's chief prosecutor Pietro Scaglione}} that May.",
   le('Cites refs [8]–[11]; the Catanzaro acquittal and the threats have no footnote.')),
),
S('prison', 'From a Sardinian cell',
 P("Leggio was {{arrest-leggio-1974|arrested in Milan}} on 16 May 1974 and sentenced to life in 1975. Prison did not end his influence: he is believed to have commissioned the 1977 murder of a Carabinieri officer, and he ordered the 1979 {{murder-terranova|killing of Terranova}} in revenge for an insult during an interrogation years earlier, with the Commission's approval. He was acquitted of it for lack of evidence, and at the {{maxi-trial-verdict|Maxi Trial}} the court rejected a further 15-year term and acquitted him of four murders said to have been ordered from his cell. By the late 1970s it was Riina who ran the Corleonesi. Leggio died of a heart attack in prison on 15 November 1993 and is buried in Corleone.",
   le('Cites refs [11]–[18].')),
),
])

save_bio('matteo-messina-denaro', "Diabolik: the playboy heir of Castelvetrano who helped bomb Italy's museums and then lived thirty years in hiding.", [
S('youth', 'The overseer\'s son',
 P("Matteo Messina Denaro was born on 26 April 1962 in {{castelvetrano|Castelvetrano}}, in the province of Trapani. His father {{francesco-messina-denaro|Francesco}}, \"Don Ciccio\", was capo mandamento of Castelvetrano; he had begun as an armed guard for the D'Alì family, wealthy landowners and founders of a bank, and become their estate overseer. An estate the D'Alìs later handed to Matteo really belonged to {{salvatore-riina|Riina}}, his ally. Matteo reportedly learned to shoot at 14.",
   md('Cites refs [4], [5], [7].')),
),
S('image', 'Diabolik',
 P("He was known as \"Diabolik\", after the comic-book thief, and \"the Skinny\". He was portrayed as a playboy with a Porsche, a Rolex, Ray-Bans, Armani and Versace, and an avid computer gamer, a man who did not bother with the family values Riina and Provenzano preached. Reports claimed he killed a hotel owner who accused him of bringing young girls to his rooms. A 2001 L'Espresso cover, \"Here is the new head of the Mafia\", first made him known nationally.",
   md('Cites refs [1], [8], [9].'), c='alleged'),
),
S('bombs', 'The bombs',
 P("After the 1992 murders of {{giovanni-falcone|Falcone}} and {{paolo-borsellino|Borsellino}}, Cosa Nostra turned to terror on the mainland, and Messina Denaro played a prominent part. The {{bombings-1993|bombings of 1993}} in Florence, Milan and Rome killed 10 people and injured 93. In June 1993 he disappeared. He later received life sentences in his absence for those attacks and, in 2020, for {{capaci-bombing|Capaci}} and {{via-damelio-bombing|via D'Amelio}}.",
   md('Cites refs [17], [18], [22], [58].'), c='judicial'),
),
S('boss', 'Boss of Trapani',
 P("When his father died in 1998 he took over the mandamento, and after the arrest of {{vincenzo-virga|Vincenzo Virga}} in 2001 the whole province, said to have merged its 20 families into one. After {{arrest-provenzano|Provenzano}} and {{arrest-lo-piccolo|Lo Piccolo}} were caught he was widely seen as the leading boss of Cosa Nostra. His money ran through supermarkets, construction, wind and solar energy and olive groves; seizures from businessmen believed to front for him ran into billions of euros, and at his arrest his assets were estimated at at least 4 billion.",
   md('Cites refs [2], [10], [34], [37]–[43], [51], [54], [76], [77].')),
),
S('hiding', 'Thirty years',
 P("For about thirty years he lived largely undetected. In the mid-1990s he hid near Bagheria with a lover under a false name; she was later convicted of helping him. He gave orders by pizzini signed \"Alessio\". His brother and sister were convicted of running his correspondence and of mafia association. He had a daughter he reportedly never met. Searches around Castelvetrano in 2011 and 2017 found nothing, and in 2021 police in The Hague arrested an Englishman by mistake.",
   md('Cites refs [19]–[29], [46]–[52], [64], [66].')),
 P("On 16 January 2023 he was {{arrest-messina-denaro|arrested}} outside a private clinic in Palermo where he was having chemotherapy under a false name, in an operation involving more than a hundred officers. A prosecutor said part of the local middle class had helped him. Held under the 41-bis regime in L'Aquila, he fell into a coma and died of colon cancer on 25 September 2023, aged 61.",
   md('Cites refs [72]–[79].')),
),
])
