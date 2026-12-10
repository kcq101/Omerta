# Life stories, batch 15: Sicily, investigators, witnesses and victims (Boris Giuliano, Cassarà, Libero Grassi, Rita Atria, Leonardo Vitale, Antonino Calderone).
import sys; sys.path.insert(0, '/home/user/omerta/scripts/profiles')
from _prof import *
src('wp-boris-giuliano', 'Boris Giuliano', 'Boris_Giuliano')
src('wp-ninni-cassara', 'Ninni Cassarà', 'Ninni_Cassar%C3%A0')
src('wp-libero-grassi', 'Libero Grassi', 'Libero_Grassi')
src('wp-rita-atria', 'Rita Atria', 'Rita_Atria')
src('wp-leonardo-vitale', 'Leonardo Vitale', 'Leonardo_Vitale')
src('wp-antonino-calderone', 'Antonino Calderone', 'Antonino_Calderone')
def bg(n): return ev('wp-boris-giuliano', note=n)
def nc(n): return ev('wp-ninni-cassara', note=n)
def lgr(n): return ev('wp-libero-grassi', note=n)
def ra(n): return ev('wp-rita-atria', note=n)
def lv(n): return ev('wp-leonardo-vitale', note=n)
def ac(n): return ev('wp-antonino-calderone', note=n)

save_bio('boris-giuliano', "The Palermo Flying Squad chief who followed the heroin money from a suitcase at the airport, and was shot over his cappuccino in 1979.", [
S('cop', 'A late policeman',
 P("Giorgio Boris Giuliano was born on 22 October 1930. As a boy he lived in Italy's African colonies, where his father was a naval officer. Before joining the police he washed dishes in London, sold ties in Milan and managed a factory in Lombardy. In 1963, during the {{first-mafia-war|First Mafia War}}, he asked to join the Palermo Flying Squad. In 1970 he worked on the {{disappearance-de-mauro|disappearance}} of the journalist {{mauro-de-mauro|Mauro De Mauro}}, and complained that \"someone at the ministry in Rome\" did not want the case pursued to the bottom. He became head of the Flying Squad in 1976.",
   bg('Cites refs [3], [6]–[9]; his early jobs have no footnote.')),
),
S('heroin', 'The suitcase at Punta Raisi',
 P("In the late 1970s he investigated the heroin trade of {{stefano-bontade|Stefano Bontade}} and the network that refined Turkish morphine base in Sicily and supplied the {{gambino-family|Gambino family}} in New York through {{john-gambino|John Gambino}}. It began with a suitcase at Punta Raisi airport holding half a million dollars wrapped in pizzeria aprons. He found papers showing that {{michele-sindona|Michele Sindona}} had moved heroin money through the Vatican bank to Switzerland, and worked with {{giorgio-ambrosoli|Giorgio Ambrosoli}}, liquidator of Sindona's banks. He had also found the hideout of {{leoluca-bagarella|Leoluca Bagarella}}, with weapons, four kilograms of heroin and forged papers carrying Bagarella's photo. Shortly before his death he was one of the first Italian police officers to attend the FBI academy at Quantico.",
   bg('Cites refs [1], [2], [10]–[12], [16]; the Sindona documents have no footnote.')),
),
S('lux', 'The Lux Bar',
 P("Ambrosoli was murdered in Milan on 11 July 1979. Ten days later, on the morning of 21 July, Giuliano was {{murder-boris-giuliano|shot dead}} in the Lux Bar in Palermo while drinking a cappuccino and waiting for his car. The gunman was Bagarella: three shots in the neck, and four more in his back as he lay on the floor. Bagarella, arrested in 1995, received a life sentence, as did the members of the Commission who sanctioned the murder, among them {{salvatore-riina|Riina}}, {{bernardo-provenzano|Provenzano}} and {{michele-greco|Michele Greco}}. His son Alessandro, as head of the Milan Flying Squad, arrested {{gaetano-fidanzati|Gaetano Fidanzati}} in 2009.",
   bg('Cites refs [1]–[5], [13]–[18].'), c='corroborated',
   note='The sentences are reported by the article; the judgments have not been consulted.'),
),
])

save_bio('antonino-cassara', "\"Ninni\" Cassarà, the police investigator who laid groundwork for the Maxi Trial, killed with his escort by Kalashnikov fire outside his home in 1985.", [
S('work', 'On the streets of Palermo',
 P("Antonino \"Ninni\" Cassarà was born in Palermo on 7 May 1947. After postings in Reggio Calabria and Trapani, where he came to know of {{giovanni-falcone|Giovanni Falcone}}, he returned to Palermo as deputy head of the judicial police. In 1982 he worked the streets with {{calogero-zucchetto|Calogero Zucchetto}}; once they recognised the killers {{giuseppe-greco-scarpuzzedda|Pino Greco}} and {{mario-prestifilippo|Mario Prestifilippo}}, but both got away. With {{beppe-montana|Beppe Montana}} he took part in the Pizza Connection operation with US police. Close to Falcone and the Antimafia pool, his investigations helped lay the groundwork for the Maxi Trial.",
   nc('This part of the article has no footnotes; the article carries a notice asking for more citations.')),
),
S('ambush', 'Viale della Croce Rossa',
 P("On the afternoon of 6 August 1985 he came home to Viale della Croce Rossa 81 with two escort officers. As he walked to his door, gunmen with AK-47s opened fire from the windows of a building opposite; the article names {{giuseppe-greco-scarpuzzedda|Giuseppe Greco}}, {{antonino-madonia|Antonino Madonia}} and {{giuseppe-giacomo-gambino|Giuseppe Giacomo Gambino}} as leading the group. {{roberto-antiochia|Roberto Antiochia}}, 23, who had stepped out to open his door, was killed at once. Cassarà died in the entrance hall in the arms of his wife, Laura, who had watched from the balcony with their daughter. The driver, Natale Mondo, survived under the car, only to be killed in 1988. Cassarà's notebook disappeared from his office.",
   nc('No footnote.'), c='alleged',
   note='The names of the gunmen have no footnote in the article.'),
 P("On 17 February 1995 the Palermo court sentenced five Commission members to life for the killing: Riina, Provenzano, Michele Greco, Bernardo Brusca and {{francesco-madonia|Francesco Madonia}}.",
   nc('Cites refs [1]–[4] (ANSA, la Repubblica, RAI).'), c='corroborated',
   note='Reported in news sources; the judgment itself has not been consulted.'),
),
])

save_bio('libero-grassi', "The Palermo clothing manufacturer who wrote \"Dear extortionist\" in a newspaper, refused to pay, stood alone and was shot in 1991.", [
S('letter', 'Dear extortionist',
 P("Libero Grassi was born in Catania on 19 July 1924. In Palermo he ran Sigma, which made men's underwear and pyjamas, with about 100 employees. In late 1990 he stopped paying pizzo; the extortionists asked for money \"for their poor friends in jail\" and threatened to kill him. On 10 January 1991 he published an open letter in the Giornale di Sicilia beginning \"Dear extortionist\" and refusing to pay, and gave the extortionists' names to the police, which led to five arrests in March. On 11 April he appeared on Michele Santoro's Samarcanda on RAI 3 and became a national figure.",
   lgr('Cites refs [1], [3]–[5]; birth has no footnote.')),
),
S('alone', 'Alone',
 P("Other businessmen did not join him. He was criticised for damaging the image of Palermo's business community; colleagues avoided him and customers stayed away. He believed they were paying too, and argued that if businesses named their extortionists, the racket would not last. His shop was burgled, and the exact sum demanded of him was taken, and an arson attempt failed.",
   lgr('Cites ref [6]; the isolation and the burglary have no footnote.')),
 P("At 7:30 on the morning of 29 August 1991 he was {{murder-grassi|shot three times in the head}} on Via Alfieri, walking from his home to his car. No witnesses came forward. About 10,000 people marched in protest, and on 26 September RAI 3 and Canale 5 joined for a five-hour broadcast in his memory, with Falcone among the guests. According to a mafia turncoat, Salvatore Madonia fired the shots; in October 2006 Madonia and his father {{francesco-madonia|Francesco}}, patriarch of the {{resuttana-family|Resuttana family}}, were convicted of the killing.",
   lgr('Cites refs [1], [4], [7], [8], [11]–[13].'), c='corroborated',
   note='The 2006 verdict is reported by the article; the judgment has not been consulted.'),
),
S('legacy', 'Afterwards',
 P("His widow Pina Maisano and children tried to keep the firm going; it went bankrupt. The Addiopizzo movement against extortion began in 2004, and in 2006, after Provenzano's arrest, a hundred Palermo shopkeepers publicly refused to pay; Grassi's family joined their rallies. A sign at the place of his death calls him \"entrepreneur, brave man\", and every 29 August people gather there.",
   lgr('Cites refs [2], [4], [10], [14], [15].')),
),
])

save_bio('rita-atria', "The seventeen-year-old from a Partanna mafia family who testified to Paolo Borsellino, and took her own life a week after he was killed.", [
S('family', 'Partanna',
 P("Rita Atria was born in {{partanna|Partanna}}, Sicily, on 4 September 1974, into a mafia family. In 1985, when she was 11, her father Vito, a shepherd, was shot dead by a killer from a rival family. She grew close to her brother Nicola, also a mafioso, and his wife Piera Aiello, and through them knew a great deal about the mafia in Partanna. In June 1991 Nicola was killed; a month later Piera began cooperating with the authorities.",
   ra('Cites refs [1], [3].')),
),
S('uncle-paolo', 'Uncle Paolo',
 P("In November 1991, at 17, Rita followed her. She gave her first statements to {{paolo-borsellino|Paolo Borsellino}}: the bosses of the powerful families, a feud in Partanna that had killed 30 people in the 1980s, and the men who had killed her father and brother. Her mother threw her out of the family home. She lived under protection in a seventh-floor flat on the edge of Rome, her only company her police guards. Her and Piera's evidence led to arrests and to an inquiry into Vincenzo Culicchia, mayor of Partanna for thirty years, and a woman from a rival faction confirmed their accounts. They called Borsellino \"Uncle Paolo\"; he visited whenever he was in Rome and teased Rita as a \"mafiosa with a skirt\".",
   ra('Cites refs [1], [2], [4].'), c='testimony'),
),
S('end', 'July 1992',
 P("On 19 July 1992 Borsellino was killed in the {{via-damelio-bombing|Via D'Amelio bombing}}. Rita wrote in her diary: \"You have died for what you believed in, but without you, I too am dead.\" On 26 July she wrote that she had no one left to protect her, and took her own life by jumping from her window. Her mother later broke her tombstone with a hammer.",
   ra('Cites refs [1], [5].')),
 P("Because she had never been a criminal herself, she is called a collaboratore di giustizia, not a pentita. In 2008 Piera Aiello became president of an anti-mafia association named after her. Marco Amenta's documentary of 1997 and his later film The Sicilian Girl were condemned by her family, who said the documentary had not disguised faces and voices as agreed.",
   ra('Cites refs [1], [5], [6], [8]–[10].')),
),
])

save_bio('leonardo-vitale', "The first pentito: a Palermo mafioso who walked into a police station in 1973 and described the Commission, was declared mad, and was killed eleven years later.", [
S('member', 'A man of honour',
 P("Leonardo Vitale was born in Palermo on 27 June 1941. At 19 he was initiated into the Altarello di Baida family, led by his uncle {{giovanbattista-vitale|Giovanbattista \"Titta\" Vitale}}, and on his uncle's orders extorted building firms; he was later made capodecina. Arrested in 1972 over the kidnapping of the industrialist Luciano Cassina, he spent a week in isolation on Asinara and showed signs of deep depression and self-punishment; doctors gave him electroshock.",
   lv('Cites ref [1] for his state in custody; the rest has no footnote.')),
),
S('confession', 'The confession',
 P("On 29 March 1973 he walked into a Palermo police station, said he was a member of the mafia and {{vitale-confession|confessed}} to extortion, arson and two murders. He described how a family was organised and revealed the existence of the {{commission|Commission}}, more than a decade before {{tommaso-buscetta|Buscetta}}. He spoke of a spiritual crisis: \"I have made a fool of my life\", and said his sin was to have been born into a mafia family in a society where mafiosi were respected.",
   lv('Cites refs [1]–[4].'), c='testimony'),
 P("His statements led to 28 indictments in 1977. The defendants were acquitted for lack of evidence, partly because his sanity was doubted, and he spent most of the following years in a psychiatric hospital. Released in June 1984, he was {{murder-vitale|shot dead}} on 2 December 1984 as he left church after Mass with his mother and sister. Falcone, who used his statements in the Maxi Trial, wrote that the mafia had understood their importance better than the state, and hoped that \"at least after his death Vitale will get the credence he deserved\".",
   lv('Cites refs [1], [2], [5].')),
),
])

save_bio('antonino-calderone', "The Catania underboss who fled to Nice, then gave Falcone a thousand pages on Cosa Nostra in eastern Sicily and its ties to builders and politicians.", [
S('catania', 'Catania',
 P("Antonino Calderone was born in Catania on 24 October 1935, the brother of {{giuseppe-calderone|Giuseppe Calderone}}, boss of the {{catania-family|Catania family}}. He said his grandfather Antonio Saitta had founded the first Catania family in 1925. Initiated in 1962, he was surprised at who was there and who was not. He ran a petrol station, used his connections to enter profitable businesses, and became underboss.",
   ac('Cites ref [4] for the initiation; the rest has no footnote.'), c='testimony'),
 P("On 8 September 1978 his brother was killed by {{benedetto-santapaola|Nitto Santapaola}}, once his close friend and protégé, who took over Catania in alliance with the Corleonesi. In 1983, fearing for his life, Calderone moved to Nice with his wife and three children and ran a laundromat. He was arrested there on 9 May 1986.",
   ac('No footnote.'), c='alleged'),
),
S('witness', 'A thousand pages',
 P("On 9 April 1987 {{giovanni-falcone|Falcone}} met him in a Marseille prison; after first refusing, he admitted membership and then talked for almost a year. Falcone flew to Marseille every week and filled about 1,000 pages, and more than 800 details were verified. On 10 March 1988 Falcone issued 160 arrest warrants on his evidence.",
   ac('The meeting cites ref [3]; the rest has no footnote.'), c='testimony'),
 P("He was the first pentito to describe the mafia of eastern Sicily. He said four Catania builders, all Knights of Labour, relied on the mafia for protection, that rival building sites were bombed, that Catania mafiosi turned to Masonic lodges for help with the courts, and that he and his brother had worked with {{salvo-lima|Salvo Lima}} and the Salvo cousins to have a zealous policeman transferred. He called Riina and Provenzano \"cunning and diabolical\". His memoir, written with Pino Arlacchi, appeared in English as Men of Dishonor in 1992. He died on 10 January 2013, living abroad under an assumed identity.",
   ac('Cites refs [1], [5]–[9]; the Lima claim has no footnote.'), c='testimony',
   note='These are a witness\'s statements; this page does not record their outcome in court.'),
),
])
