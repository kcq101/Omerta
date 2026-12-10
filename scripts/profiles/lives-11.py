# Life stories, batch 11: Sicily. Ciancimino, Contorno, Inzerillo, Giovanni Brusca.
import sys; sys.path.insert(0, '/home/user/omerta/scripts/profiles')
from _prof import *
def vc(n): return ev('wp-ciancimino', note=n)
def sc(n): return ev('wp-contorno', note=n)
def si(n): return ev('wp-inzerillo', note=n)
def gb(n): return ev('wp-giovanni-brusca', note=n)

save_bio('vito-ciancimino', "\"The most political of the mafiosi and the most mafioso of the politicians\": the Corleone-born councillor who presided over the Sack of Palermo.", [
S('rise', 'From Corleone to City Hall',
 P("Vito Ciancimino was born in {{corleone|Corleone}} on 2 April 1924; his father had lived in America and worked as an interpreter for the US forces after the war. As a young man he was hired to teach mathematics to {{bernardo-provenzano|Bernardo Provenzano}}. He studied engineering in Palermo without finishing, joined the Christian Democrats as a protégé of Bernardo Mattarella, and in 1950 won the concession for all railway haulage inside Palermo, after rival bidders were excluded in favour of the bid that came with a letter from Mattarella, then transport minister.",
   vc('Cites refs [2], [3]; the tutoring and family background have no footnote.')),
 P("In 1959, when {{salvo-lima|Salvo Lima}} became mayor, Ciancimino took charge of public works and building permits, at the height of the \"Sack of Palermo\", the boom that destroyed the city's green belt and villas for shoddy apartment blocks. {{tommaso-buscetta|Buscetta}} called him \"a pushy Corleonese embezzler\". Ciancimino defended bribes openly: if the party had 40% of the vote it needed 40% of the contracts, and Italy without bribes was a car with one wheel missing.",
   vc('Cites refs [2], [5], [6].')),
),
S('fall', 'Mayor, defendant',
 P("His election as mayor in 1970 caused an uproar, and he resigned in April 1971 under investigation. Arrested in 1984 after Buscetta's testimony, accused over $400 million of public works and of hiding a fortune in false-name accounts and Canadian banks, he was sentenced in 1992 to 13 years for Mafia association and money laundering: the first politician found guilty of working with the Mafia. Appeals delayed the sentence until 2001.",
   vc('Cites refs [2], [6]–[8].'), c='judicial'),
 P("After the murders of Lima, {{giovanni-falcone|Falcone}} and {{paolo-borsellino|Borsellino}} in 1992, the Carabinieri colonel Mario Mori met him secretly several times. What passed between them is disputed: one account says Provenzano passed through him a list of {{salvatore-riina|Riina}}'s demands; Mori and the minister he reported to were acquitted of negotiating with the Mafia. Ciancimino died in Rome on 19 November 2002. Asked to pay Palermo €150 million in damages that year, he replied: \"Do they want it all in cash?\" Falcone called him \"the most political of the mafiosi and the most mafioso of the politicians\".",
   vc('Cites refs [1], [2], [9]–[16]; the Mori meetings themselves have no footnote.'), c='alleged'),
),
])

save_bio('salvatore-contorno', "\"Totuccio\", Bontade's hitman, who survived the Corleonesi's hunt, wrote anonymous letters to the police, and became the Maxi Trial's most damaging witness.", [
S('soldier', 'Bontade\'s man',
 P("Salvatore Contorno was born in Palermo on 28 May 1946, the son of a mafioso and the godson of {{salvatore-greco-ciaschiteddu|Salvatore \"Ciaschiteddu\" Greco}}. A butcher and hunting companion of {{stefano-bontade|Stefano Bontade}}, he was initiated into the {{santa-maria-di-gesu|Santa Maria di Gesù}} family in 1975 and, though only a soldier, reported straight to Bontade as one of his trusted killers. He smuggled cigarettes and, with his cousins the Grado brothers, trafficked heroin refined from Turkish morphine base.",
   sc('Cites refs [1]–[4].')),
),
S('hunted', 'Coriolano della Floresta',
 P("After Bontade's {{murder-bontade|murder}} in April 1981, Contorno sensed the trap at {{michele-greco|Michele Greco}}'s estate and stayed away. On 25 June 1981 he survived an ambush by {{giuseppe-greco-scarpuzzedda|Pino Greco}} and {{giuseppe-lucchese|Giuseppe Lucchese}}. The Corleonesi killed his relatives and friends to deny him shelter, but never found him; he was nicknamed after a Sicilian Robin Hood. From hiding he sent anonymous letters to the police, and {{antonino-cassara|Ninni Cassarà}} code-named him \"Source of First Light\"; his information produced the \"Greco + 161\" report of July 1982. Arrested in Rome in March 1982, he had gone there to kill {{giuseppe-calo|Pippo Calò}}. \"Too bad I didn't succeed,\" he said at the Maxi Trial.",
   sc('Cites refs [5]–[9].'), c='testimony'),
),
S('witness', 'The witness',
 P("He would not cooperate until {{tommaso-buscetta|Buscetta}} did. He knelt and kissed Buscetta's hand, and Buscetta told him: \"It's all right, Totuccio, you can talk.\" He {{contorno-cooperation|began collaborating}} in October 1984; a week later 127 warrants were issued. At the Maxi Trial he proved more effective than Buscetta, naming names in rapid Palermo dialect that had to be translated for the record, and calling the Mafia \"just a gang of bullies and murderers\". It had killed a dozen of his relatives. He also testified at the {{pizza-connection-trial|Pizza Connection trial}} in New York.",
   sc('Cites refs [2], [10]–[17].'), c='testimony'),
 P("He returned to Sicily in 1988 and was arrested near Palermo in May 1989 with a cache of weapons, which anonymous letters used to accuse Falcone of running a state vendetta; the letters were a hoax. In 1994 police found a bomb near his hideout outside Rome. In 1997 he received six years for heroin dealing. Leonardo Sciascia wrote that he lived inside the Mafia's world \"the way the rest of us live inside our own skin\".",
   sc('Cites refs [1], [9], [14], [18]–[22].')),
),
])

save_bio('salvatore-inzerillo', "The Passo di Rigano boss, cousin to the New York Gambinos, whose murder in May 1981 opened the Second Mafia War on his whole family.", [
S('life', 'Passo di Rigano',
 P("Salvatore Inzerillo was born in Palermo on 20 August 1944. He married his cousin, daughter of the {{passo-di-rigano|Passo di Rigano}} boss Rosario Di Maggio, and through a web of marriages the family was tied to the Spatolas of Palermo and to the {{gambino-family|Gambinos}} of New York. A heroin trafficker and ally of {{stefano-bontade|Bontade}} and {{gaetano-badalamenti|Badalamenti}}, he succeeded his uncle on the {{commission|Commission}} in 1978 and stood with Bontade against the {{corleonesi|Corleonesi}}.",
   si('Cites refs [1], [2]; much of this has no footnote.')),
 P("In May 1980 the prosecutor {{gaetano-costa-1916|Gaetano Costa}} signed 53 warrants against the Spatola–Inzerillo–Gambino network. On 6 August Costa was shot dead. Inzerillo had ordered it, the article says, without asking the Commission, to show he could kill in another family's territory just as the Corleonesi could.",
   si('Cites refs [3], [4].'), c='alleged'),
),
S('death', '11 May 1981',
 P("On 11 May 1981, three weeks after Bontade's death, he was {{murder-inzerillo|shot}} leaving his mistress's house, through the windscreen of his armoured Alfetta, by gunmen including {{giuseppe-greco-scarpuzzedda|Pino Greco}}, {{antonino-madonia|Antonino Madonia}}, {{giuseppe-marchese|Giuseppe Marchese}} and {{giuseppe-giacomo-gambino|Giuseppe Giacomo Gambino}}. The night before, the killers had tested an AK-47 on a jeweller's armoured window. The two murders opened the {{second-mafia-war|Second Mafia War}}.",
   si('Cites refs [5]–[8].'), c='testimony'),
 P("At the funeral his teenage son Giuseppe vowed revenge. According to informants including {{tommaso-buscetta|Buscetta}}, Pino Greco kidnapped him, cut off the arm he had sworn to shoot Riina with, and shot him. His brother Santo was strangled when he asked for an explanation; another brother, Pietro, was found dead in New Jersey in 1982.",
   si('Cites refs [9]–[12].'), c='testimony'),
),
])

save_bio('giovanni-brusca', "The man who pressed the button at Capaci and ordered a child dissolved in acid, then became a state witness and walked free in 2021.", [
S('family', 'San Giuseppe Jato',
 P("Giovanni Brusca was born in San Giuseppe Jato on 20 February 1957, the son, grandson and great-grandson of mafiosi. His father, {{bernardo-brusca|Bernardo}}, allied with the {{corleonesi|Corleonesi}} and replaced {{antonio-salamone|Antonio Salamone}} as head of the {{san-giuseppe-jato|San Giuseppe Jato}} mandamento; when Bernardo was jailed in 1985, Giovanni took over. His nicknames included 'u verru (the pig) and 'u scannacristiani (the people-slaughterer). Buscetta remembered him as \"a wild stallion but a great leader\". Brusca once said he had killed between 100 and 200 people.",
   gb('Cites refs [1]–[3]; birth and nicknames have no footnote.'), c='testimony'),
),
S('capaci', 'Capaci',
 P("In 1992 he helped plant about half a tonne of explosives under the A29 motorway at Capaci and set it off as {{giovanni-falcone|Giovanni Falcone}}'s car passed, killing Falcone, his wife and three bodyguards; he later admitted pressing the remote control while watching the convoy through binoculars. He took part in the {{bombings-1993|1993 bombings}} on the mainland.",
   gb('Cites refs [4], [14], [22], [23].'), c='judicial',
   note='Sentenced to 26 years for Capaci in 1997 (refs [22], [23]).'),
 P("When {{santino-di-matteo|Santino Di Matteo}}, one of the Capaci team, began cooperating in 1993, the Mafia {{kidnapping-di-matteo|kidnapped}} his 11-year-old son {{giuseppe-di-matteo|Giuseppe}}. On 11 January 1996, after 779 days in captivity, the boy was {{murder-di-matteo|strangled}} on Brusca's orders and his body dissolved in acid. Brusca had just learned he had been sentenced to life for another murder.",
   gb('Cites refs [5]–[13].'), c='judicial',
   note='Sentenced to 30 years for the murder in 1999 (ref [21]).'),
),
S('witness', 'Witness',
 P("He was {{arrest-brusca|arrested}} on 20 May 1996 near Agrigento, found when police heard a plainclothes officer's motorbike on a call they were intercepting. He began to cooperate, at first with much that was false or unverifiable. He claimed Provenzano had \"sold\" Riina in exchange for an archive of compromising papers. In court in 1997 Santino Di Matteo said: \"I guarantee my collaboration, but to this animal I guarantee nothing.\"",
   gb('Cites refs [2], [6], [12], [19]–[27].'), c='testimony'),
 P("He was released on 31 May 2021, at the end of a sentence reduced for his cooperation, to public outrage, and was discharged from parole in 2025. His family's land at San Giuseppe Jato was confiscated; the farmhouse became Sicily's first anti-Mafia agriturismo, making wine and pasta under the name of the cooperative Placido Rizzotto.",
   gb('Cites refs [1], [4], [8], [30]–[32].')),
),
])
