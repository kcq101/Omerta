# Life stories, batch 7: those who fought them. Dalla Chiesa, Impastato, Puglisi, Chinnici, Mattarella, La Torre.
import sys; sys.path.insert(0, '/home/user/omerta/scripts/profiles')
from _prof import *
def dc(n): return ev('wp-dalla-chiesa', note=n)
def im(n): return ev('wp-impastato', note=n)
def pu(n): return ev('wp-puglisi', note=n)
def ch(n): return ev('wp-chinnici', note=n)
def ma(n): return ev('wp-mattarella', note=n)
def lt(n): return ev('wp-la-torre', note=n)

save_bio('carlo-alberto-dalla-chiesa', "The Carabinieri general who beat the Red Brigades, was sent to Palermo to stop a Mafia war, and lasted four months.", [
S('terror', 'The Years of Lead',
 P("Carlo Alberto dalla Chiesa was born in {{saluzzo|Saluzzo}}, in Piedmont, on 27 September 1920, and became a general of the Carabinieri, known above all for his campaign against terrorism. In 1974, commanding the Piedmont region, he built an anti-terrorism unit in Turin that in September captured the Red Brigades leaders Renato Curcio and Alberto Franceschini, with the help of an infiltrator known as \"Frate Mitra\". When some urged torture during the hunt for Aldo Moro's kidnappers in 1978, he refused: \"Italy can survive the loss of Aldo Moro. It would not survive the introduction of torture.\"",
   dc('The quote cites ref [1]; the rest has no footnote.')),
),
S('palermo', 'Prefect of Palermo',
 P("On 1 May 1982, at the height of the {{second-mafia-war|Second Mafia War}}, he was appointed prefect of Palermo, the day after the {{murder-la-torre|murder of Pio La Torre}}. He was also looking into the disappearance of the journalist Mauro De Mauro. In 1982 he had married Emanuela Setti Carraro; his first wife, Dora Fabbo, had died in 1978.",
   dc('No footnote; the appointment date follows La Torre\'s murder on 30 April as stated in the La Torre article.')),
 P("On the evening of 3 September 1982 he and {{emanuela-setti-carraro|Emanuela}} were driving to dinner in Mondello when a car pulled alongside. {{antonino-madonia|Antonino Madonia}}, in the passenger seat beside {{calogero-ganci|Calogero Ganci}}, killed them both with an AK-47. From a motorcycle ridden by {{giuseppe-lucchese|Giuseppe Lucchese}}, {{giuseppe-greco-scarpuzzedda|Giuseppe \"Pino\" Greco}} shot their police escort {{domenico-russo|Domenico Russo}}, who died on 15 September. The {{murder-dalla-chiesa|murder}} was ordered by {{salvatore-riina|Riina}}.",
   dc('Cites ref [2]; the order from Riina has no footnote.'), c='judicial',
   note='Madonia, Ganci and Lucchese received life sentences (ref [4]).'),
),
S('after', 'After',
 P("Greco, Madonia, Lucchese and Ganci were sentenced; Ganci turned state's witness in 1996. In 1995 Riina, {{bernardo-provenzano|Provenzano}}, {{giuseppe-calo|Calò}}, Bernardo Brusca, {{francesco-madonia|Francesco Madonia}}, {{nene-geraci|Nenè Geraci}} and Francesco Spadaro received life sentences for ordering it. The killing pushed Parliament to pass {{pio-la-torre|La Torre}}'s anti-Mafia law at last. His son Nando became a sociologist, a member of Parliament and honorary president of the anti-Mafia association Libera; his daughters Rita and Simona became a television presenter and a journalist.",
   dc('Cites refs [3]–[5]; the children have no footnote.'), lt('The law\'s passage after the murder: refs [6], [14], [15].'), c='judicial'),
),
])

save_bio('peppino-impastato', "The son of a Cinisi Mafia family who mocked the local boss on the radio, and was blown up on a railway line for it.", [
S('youth', '"If this is Mafia"',
 P("Giuseppe \"Peppino\" Impastato was born in {{cinisi|Cinisi}} on 5 January 1948 into a Mafia family. His father, {{luigi-impastato|Luigi}}, was a close friend of the boss {{gaetano-badalamenti|Gaetano Badalamenti}}; his uncle by marriage, {{cesare-manzella|Cesare Manzella}}, was a boss blown to pieces by a {{murder-manzella|car bomb}} in April 1963, when Peppino was fifteen. \"Is this really Mafia?\" he reportedly asked. \"If this is Mafia I will fight it for the rest of my life.\" As a teenager he broke with his father, who threw him out of the house.",
   im('Cites refs [1]–[3]; the family ties have no footnote.')),
 P("In 1965 he founded a socialist newsletter and joined the PSIUP. He was a leader in the movements of 1968, and stood with the peasants of Cinisi whose land was taken for a new runway at Punta Raisi airport. In 1976 his group started a self-financed station, Radio Aut.",
   im('Radio Aut cites ref [1]; the rest has no footnote.')),
),
S('radio', 'Tano Seduto',
 P("On his daily programme Onda pazza he mocked politicians and mafiosi alike, and above all \"Tano Seduto\", a thinly disguised Badalamenti. His brother Giovanni later told the Antimafia Commission: \"You can't have faith in the institutions when you see the police arm in arm with mafiosi.\" His father tried to protect him, but died in a car accident in 1977 that may have been arranged; Badalamenti reportedly waited until then.",
   im('Cites refs [4], [5].'), c='testimony'),
),
S('murder', 'The railway line',
 P("In 1978 he stood for the Cinisi council for Proletarian Democracy. On the night of 8–9 May 1978 he was {{murder-impastato|killed}} by a TNT charge placed under his body, which was laid across the railway line. That same day Aldo Moro's body was found in Rome. Two days later the voters of Cinisi elected him to the council. Press, police and magistrates first treated him as a left-wing terrorist who had blown himself up, then spoke of suicide.",
   im('Cites refs [1], [6].')),
 P("His brother, his mother Felicia, who broke publicly with her Mafia relatives, his friends and the Centro siciliano di documentazione fought for years for the truth. The case was reopened in 1996, after a former Cinisi mafioso, Salvatore Palazzolo, named Badalamenti. A parliamentary report in 2000 described how state officials had led the inquiry astray. On 11 April 2002 Badalamenti was sentenced to life. \"I never have had any feelings of revenge,\" Felicia said. His grave reads: \"Revolutionary and Communist militant – Murdered by the Christian-Democratic mafia.\" The film I cento passi (2000) is named after the hundred steps between his house and Badalamenti's.",
   im('Cites refs [1], [2], [7]–[9]; the film has no footnote.'), c='judicial'),
),
])

save_bio('pino-puglisi', "The Brancaccio priest who refused Mafia money and processions, was shot on his 56th birthday, and became the first Mafia victim beatified as a martyr.", [
S('priest', 'A priest of Brancaccio',
 P("Giuseppe \"Pino\" Puglisi was born on 15 September 1937 in {{brancaccio|Brancaccio}}, a working-class district of Palermo, the son of a shoemaker and a dressmaker. He entered the seminary at sixteen and was ordained in 1960 by Cardinal Ernesto Ruffini, who thought communism a greater danger than the Mafia and once suggested the Mafia \"could be a brand of detergent\". Puglisi concluded that the Church had to be challenged, \"like a mother, never a mother-in-law\".",
   pu('Cites refs [2], [3]; the ordination date has no footnote.')),
),
S('parish', 'San Gaetano',
 P("In 1990, turning down quieter parishes, he went back to Brancaccio as pastor of San Gaetano, with little support from the archdiocese. He opened a shelter for poor children, tried to keep children in school and away from theft and drug dealing, and urged his congregation to tell the authorities what they knew. He refused Mafia money for the feast days, would not let \"men of honour\" lead processions, and turned down a building firm the Mafia proposed to repair the church roof. Parishioners who backed him had their homes set on fire. His motto, still painted on Brancaccio's walls: \"If everyone does something, then we can do a lot.\"",
   pu('Cites refs [2], [4], [5], [10].')),
),
S('death', '"I\'ve been expecting you"',
 P("On 15 September 1993, his 56th birthday, he was {{murder-puglisi|shot}} once at point-blank range outside his home. The killing was ordered by the Brancaccio bosses {{filippo-graviano|Filippo}} and {{giuseppe-graviano|Giuseppe Graviano}}. One of the gunmen, {{salvatore-grigoli|Salvatore Grigoli}}, confessed and recalled Puglisi's last words as they approached: \"I've been expecting you.\" In 1998 {{gaspare-spatuzza|Gaspare Spatuzza}} and three others received life sentences for the murder, and the Graviano brothers for ordering it.",
   pu('Cites refs [3], [6], [7], [9].'), c='judicial'),
),
S('martyr', 'Martyr',
 P("At his funeral Cardinal Salvatore Pappalardo condemned the Mafia. In 1994 Pope John Paul II called him a \"courageous exponent of the Gospel\" and said silence about the Mafia amounted to complicity. In 2012 Benedict XVI recognised that he was killed \"in hatred of the faith\", and on 25 May 2013 he was beatified before some 50,000 people in Palermo, the first Mafia victim beatified by the Church. Pope Francis called him \"an exemplary priest and a martyr\".",
   pu('Cites refs [1], [5], [8], [12]–[16].')),
),
])

save_bio('rocco-chinnici', "The investigating magistrate who created the antimafia pool, talked to schoolchildren about the Mafia, and was killed by a car bomb.", [
S('career', 'A magistrate in Palermo',
 P("Rocco Chinnici was born in {{misilmeri|Misilmeri}} on 19 January 1925 and graduated in law at Palermo in 1947. A magistrate in Trapani from 1952, he moved to Palermo in 1966 and took on sensitive Mafia trials, including the {{viale-lazio|Viale Lazio}} case in 1970. In November 1979, after {{cesare-terranova|Cesare Terranova}} was {{murder-terranova|murdered}}, he became head of the investigating office of the Palermo court.",
   ch('Cites refs [1], [2]; the early career has no footnote.')),
 P("He founded the {{antimafia-pool|antimafia pool}}, a group of investigating magistrates who shared everything, so that no single judge was the only memory of a case, or the only target. {{giovanni-falcone|Giovanni Falcone}} and {{paolo-borsellino|Paolo Borsellino}} were among them. The pool laid the ground for the Maxi Trial. At a time when many judges avoided the subject, he spoke publicly against the Mafia and in schools, to break omertà.",
   ch('Cites refs [2], [5], [6].')),
),
S('death', 'Semtex',
 P("On the morning of 29 July 1983 a car bomb {{murder-chinnici|exploded}} as he left home for work, killing him, two bodyguards, Mario Trapassi and Salvatore Bartolotta, and the building's porter, Stefano Li Sacchi. It was the Mafia's first use of Semtex. {{giuseppe-greco-scarpuzzedda|Pino Greco}} set it off on the instructions of his uncle, {{michele-greco|Michele Greco}}. Police had been warned by an informer that a Palermo magistrate would be bombed in revenge for the warrants that Chinnici and Falcone had signed over the {{murder-dalla-chiesa|dalla Chiesa murder}}; no extra protection was provided.",
   ch('Cites refs [7]–[12].'), c='testimony'),
 P("In 2002 {{salvatore-riina|Riina}}, {{bernardo-provenzano|Provenzano}}, {{giuseppe-calo|Calò}}, {{raffaele-ganci|Raffaele Ganci}}, {{antonino-madonia|Antonino Madonia}} and others received life sentences for ordering the murder. {{antonino-caponnetto|Antonino Caponnetto}} succeeded him.",
   ch('Cites refs [11], [13], [14].'), c='judicial'),
),
])

save_bio('piersanti-mattarella', "The Christian Democrat president of Sicily who tried to clean up public contracts, and was shot in Palermo on the feast of the Epiphany.", [
S('career', 'A father\'s party',
 P("Piersanti Mattarella was born in {{castellammare-del-golfo|Castellammare del Golfo}} on 24 May 1935, the son of Bernardo Mattarella, a leading Christian Democrat of 1950s Sicily who was rumoured to have Mafia links. His father's network helped his early career. Educated by the Jesuits and a leader of Catholic Action, he followed Aldo Moro's progressive line, and from 1967 sat in the Sicilian regional parliament. His former adviser Leoluca Orlando thought the rumours about his father drove his wish to cleanse the party.",
   ma('Cites refs [1], [6], [12]; the career details have no footnote.')),
),
S('reform', 'President of Sicily',
 P("President of the Sicilian region from March 1978, he set out to renew the party morally, attacked the public contracts racket that fed Cosa Nostra, and imposed national building standards that made the Mafia's building schemes illegal. The inspector he sent into Palermo's contracts warned him: \"I told him to be careful because I ran the risk of ending up in a cement block.\"",
   ma('Cites refs [1], [2], [4], [5].')),
 P("According to {{francesco-marino-mannoia|Francesco Marino Mannoia}}, {{salvo-lima|Salvo Lima}} and the Salvo cousins complained about him to Giulio Andreotti, who tried in vain to talk {{stefano-bontade|Stefano Bontade}} out of killing him.",
   ma('Cites refs [4], [6], [7].'), c='testimony'),
),
S('murder', '6 January 1980',
 P("He was {{murder-mattarella|shot dead}} in Palermo on 6 January 1980, aged 44. At first the killing was blamed on neo-fascist terrorists. Marino Mannoia later named the gunmen, among them {{antonio-rotolo|Antonio Rotolo}}, and said the order came from the {{commission|Commission}}. On 12 April 1995 its members, including {{michele-greco|Michele Greco}}, {{salvatore-riina|Riina}}, {{bernardo-provenzano|Provenzano}} and {{giuseppe-calo|Calò}}, received life sentences. In Andreotti's trial the court found he had strong Mafia ties until 1980, but the charge had lapsed under the statute of limitations.",
   ma('Cites refs [2], [3], [9]–[11].'), c='judicial'),
 P("The prosecutor Piero Grasso called his project \"a true revolution\". His younger brother Sergio became President of the Italian Republic in 2015.",
   ma('Cites ref [13]; Sergio Mattarella\'s presidency has no footnote.')),
),
])

save_bio('pio-la-torre', "The Communist peasant leader who wrote the law that made Mafia membership a crime, and was killed before it passed.", [
S('peasants', 'Land and prison',
 P("Pio La Torre was born in Palermo on 24 December 1927 into a poor peasant family, in a house without water or electricity. He joined the Communist Party in 1945 and led Sicily's peasant movement, later as regional secretary of the CGIL union. In 1948, after the Mafia burned the family's stable doors, he left home rather than give up; that year peasant leaders including {{placido-rizzotto|Placido Rizzotto}} were killed. Arrested in March 1950 while leading land occupations at Bisacquino, he spent 18 months in custody, and his first son was born while he was in jail.",
   lt('Cites refs [1], [2]; the family details have no footnote.')),
),
S('parliament', 'The minority report',
 P("He became the party's regional secretary in 1962 and a deputy in 1972. On the parliamentary Antimafia Commission he wrote, with the judge {{cesare-terranova|Cesare Terranova}}, a minority report linking the Mafia to leading Christian Democrats, warning that it would be \"a grave error\" to accept that those links were gone. After the murders of {{boris-giuliano|Boris Giuliano}}, Terranova and {{piersanti-mattarella|Piersanti Mattarella}}, he introduced a bill on 31 March 1980 that made Mafia association a crime (Article 416-bis) and let courts seize Mafia assets.",
   lt('Cites refs [3]–[6].')),
),
S('death', '30 April 1982',
 P("Back in Sicily in 1981, he also campaigned with {{giuseppe-fava|Giuseppe Fava}} against American cruise missiles at Comiso. On 30 April 1982 he and his driver {{rosario-di-salvo|Rosario Di Salvo}} were {{murder-la-torre|shot}} near the party offices in Palermo; Di Salvo fired back before he died. The killers included {{giuseppe-greco-scarpuzzedda|Pino Greco}}, {{giuseppe-lucchese|Giuseppe Lucchese}}, {{antonino-madonia|Nino Madonia}} and {{mario-prestifilippo|Mario Prestifilippo}}. In 1995 the Commission bosses received life sentences for ordering it, and Madonia and Lucchese in 2004 for carrying it out.",
   lt('Cites refs [1], [7]–[13], [16]–[19].'), c='judicial'),
 P("Only after {{carlo-alberto-dalla-chiesa|dalla Chiesa}}'s murder in September did Parliament pass the law, merged with a proposal by minister Virginio Rognoni. The Rognoni–La Torre law armed the {{antimafia-pool|antimafia pool}} for the Maxi Trial. As the journalist Alexander Stille put it, La Torre \"achieved only in death what he had fought for in life\". Comiso airport now bears his name.",
   lt('Cites refs [6], [14], [15], [22], [23].')),
),
])
