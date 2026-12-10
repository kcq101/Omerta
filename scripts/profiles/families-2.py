# Sicilian family profiles, batch 2: Porta Nuova, San Giuseppe Jato, Corleone family.
import sys; sys.path.insert(0, '/home/user/omerta/scripts/profiles')
from _prof import *
def ca(n): return ev('wp-calo', note=n)
def br(n): return ev('wp-giovanni-brusca', note=n)
def na(n): return ev('wp-navarra', note=n)

save_profile('porta-nuova', "The family of Pippo Calò, Cosa Nostra's cashier in Rome, and of a Christmas train bomb.", [
S('who', 'Pippo Calò',
 P("The Porta Nuova family of Palermo was led from about 1962–63 by {{giuseppe-calo|Giuseppe \"Pippo\" Calò}}, who had been initiated at 23 after killing a man to avenge his father, and who succeeded the respected elder Gaetano Filippone. From 1974 Calò sat on the {{commission|Commission}} as head of the Porta Nuova mandamento, strengthened ties with Camorra bosses in the mid-1970s, and in the {{second-mafia-war|Second Mafia War}} sided with {{salvatore-riina|Riina}}. He had been a close friend of {{tommaso-buscetta|Tommaso Buscetta}}, yet in September 1982 he took part in the murder of Buscetta's sons.",
   ca('Cites refs [1]–[4]. Family history is drawn from the article on Calò.')),
),
S('money', 'The cashier',
 P("Calò was known as the \"cassiere di Cosa Nostra\", the cashier, because he handled the organisation's money, above all its laundering. In the early 1970s he moved to Rome, posed as an antiques dealer under a false name and invested in property for many families. There he built links with the Banda della Magliana, neo-fascist groups and members of the intelligence services. Pentiti later accused him, with Licio Gelli, of ordering the 1982 death of Roberto Calvi, the banker of the Banco Ambrosiano; Calò and his co-defendants were acquitted for insufficient evidence in 2007, a verdict confirmed in 2011.",
   ca('The cashier role and the Rome network have no footnote; the Calvi case cites refs [11]–[22].'), c='alleged'),
),
S('train', 'The Christmas train',
 P("On 23 December 1984 Calò arranged the bombing of the 904 express between Florence and Bologna, which killed 16 people and injured 267. It was meant to draw attention away from the revelations of Buscetta and other informants, and his men worked with neo-fascist terrorists and a Camorra boss. He was convicted in 1989 and given life. Arrested in 1985, he was also convicted at the {{maxi-trial-verdict|Maxi Trial}}, and {{salvatore-cancemi|Salvatore Cancemi}} replaced him at the head of the family. In 2001, in court, Calò admitted that Cosa Nostra existed and that he had sat on its Commission, without turning witness: \"I am a mafioso but I don't want to be accused of bloodbaths.\"",
   ca('Cites refs [5]–[9], [38].'), c='judicial'),
),
])

save_profile('san-giuseppe-jato', "The Bruscas' mandamento: the hill above Capaci, a boy dissolved in acid, and a farmhouse turned anti-mafia guesthouse.", [
S('who', 'Four generations',
 P("In San Giuseppe Jato, south-west of Palermo, the Brusca family had been made members for generations; {{giovanni-brusca|Giovanni Brusca}}'s grandfather and great-grandfather were farmers and mafiosi. His father {{bernardo-brusca|Bernardo}} (1929–2000) replaced {{antonio-salamone|Antonio Salamone}} as capomandamento and tied the family to the Corleonesi of Riina, Provenzano and Bagarella. When Bernardo went to prison in 1985, Giovanni took over the district.",
   br('Cites refs [1], [3]. Family history is drawn from the article on Giovanni Brusca.')),
),
S('violence', 'Capaci and the boy',
 P("Giovanni Brusca detonated the {{capaci-bombing|Capaci bomb}} in 1992 by remote control, watching the convoy through binoculars from a hill. He later said he had committed between 100 and 200 murders. When {{santino-di-matteo|Santino Di Matteo}}, one of the Capaci killers, began cooperating in 1993, the Mafia {{kidnapping-di-matteo|kidnapped his 11-year-old son}} Giuseppe; the kidnappers posed as police officers and told the boy he was going to see his father. He was held for 779 days. On 11 January 1996, on Brusca's orders, {{murder-di-matteo|he was strangled}} and his body dissolved in acid.",
   br('Cites refs [1], [4]–[13], [23].'), c='judicial'),
),
S('after', 'Arrest, release and the land',
 P("Brusca was arrested in May 1996 near Agrigento, and officers at Palermo police headquarters celebrated openly when he arrived. He then cooperated, to widespread scepticism, and his sentences were reduced. His release in May 2021 provoked public anger and criticism from politicians across the spectrum.",
   br('Cites refs [1], [2], [4], [8], [19]–[25].')),
 P("The family's land was confiscated and in 2000 handed to a consortium that returns mafia property to the community. In 2004 the Brusca farmhouse became Sicily's first anti-mafia agriturismo, its pasta and wine produced by a cooperative named after {{placido-rizzotto|Placido Rizzotto}}, the union leader shot by the Mafia in 1948.",
   br('Cites refs [31], [32].')),
),
])

save_profile('corleone-family', "\"Our father\": the doctor who ran Corleone, and the young men who killed him.", [
S('doctor', 'U patri nostru',
 P("In 1943 the physician {{michele-navarra|Michele Navarra}} succeeded {{calogero-lo-bue|Calogero Lo Bue}} as boss of the Corleone family. His maternal uncle had belonged to the Fratuzzi, the town's old Mafia of gabellotti, the leaseholders who sublet land to peasants at extortionate rents. Navarra, known as \"u patri nostru\", our father, was of the old style: refined, well dressed, ruthless, and usually letting others do the killing. Between 1944 and 1948 Corleone recorded 57 murders.",
   na('Cites refs [1]–[3]. Family history is drawn from the article on Navarra.')),
),
S('power', 'Hospitals, trucks and votes',
 P("Navarra built his power through the Mafia's network of favours and through public posts. With abandoned Allied army vehicles he started a trucking company that served his cattle rustling. He became chief doctor of Corleone's hospital in 1946 after his predecessor was murdered, and medical adviser to the state railways after a competition in which he was the only candidate. A new hospital stood empty from 1952 until his death. He issued false certificates of blindness so his men could accompany \"blind\" voters into the polling booth. After a brief flirtation with separatism he joined the Christian Democrats in 1948. The Antimafia Commission later concluded from his modest estate that he had pursued power rather than money.",
   na('Cites refs [1], [3]–[8], [13].')),
),
S('rizzotto', 'Rizzotto and the shepherd boy',
 P("In March 1948 Navarra's protégé {{luciano-leggio|Luciano Leggio}} {{murder-rizzotto|murdered}} the Socialist trade unionist {{placido-rizzotto|Placido Rizzotto}}. The only witness, an 11-year-old shepherd, {{giuseppe-letizia|Giuseppe Letizia}}, died after an injection at Navarra's hospital, and the press blamed Navarra. He was arrested but never convicted, and was sent into internal exile in Calabria, where he grew close to the 'Ndrangheta boss {{antonio-macri|Antonio Macrì}}; his political friends had him home within a year.",
   na('Cites refs [3], [9], [10].')),
),
S('end', 'The end of the doctor',
 P("Leggio built rackets of his own, and the two fell out over a planned dam on the Belice river, which Navarra's landowners opposed and Leggio wanted for the haulage contracts. In June 1958 Navarra's gunmen failed to kill Leggio. On 2 August 1958 Navarra and a colleague with no criminal links were {{murder-navarra|machine-gunned}} in their car on a country road. Three of Navarra's friends were killed in September, and reprisals went on until 1963. Leggio became boss of Corleone; {{bernardo-provenzano|Provenzano}} and {{salvatore-riina|Riina}} were among the suspected killers, and with them the family became the core of the {{corleonesi|Corleonesi}}.",
   na('Cites refs [1], [9], [11], [12].')),
),
])
