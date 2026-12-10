# Life stories, batch 8: 'Ndrangheta. Girolamo Piromalli, Paolo De Stefano, Giuseppe Morabito, Antonio Pelle, Rocco Morabito.
import sys; sys.path.insert(0, '/home/user/omerta/scripts/profiles')
from _prof import *
src('wp-girolamo-piromalli', 'Girolamo Piromalli', 'Girolamo_Piromalli')
src('wp-paolo-de-stefano', 'Paolo De Stefano', 'Paolo_De_Stefano')
src('wp-giuseppe-morabito', 'Giuseppe Morabito', 'Giuseppe_Morabito')
src('wp-antonio-pelle', 'Antonio Pelle', 'Antonio_Pelle')
src('wp-rocco-morabito-1966', 'Rocco Morabito (mobster, born 1966)', 'Rocco_Morabito_(mobster,_born_1966)')
def gp(n): return ev('wp-girolamo-piromalli', note=n)
def pd(n): return ev('wp-paolo-de-stefano', note=n)
def gm(n): return ev('wp-giuseppe-morabito', note=n)
def ap(n): return ev('wp-antonio-pelle', note=n)
def rm(n): return ev('wp-rocco-morabito-1966', note=n)

save_bio('girolamo-piromalli', "\"Don Mommo\", the cowherd of Gioia Tauro who brought the 'Ndrangheta into Freemasonry and public works.", [
S('rise', 'A cowherd from Gioia Tauro',
 P("Girolamo \"Mommo\" Piromalli was born in {{gioia-tauro|Gioia Tauro}} on 7 October 1918 and worked as a cowherd. He was charged with carrying guns in 1939, with grievous bodily harm in 1940, robbery in 1944 and murder in 1950. With his younger brother {{giuseppe-piromalli-1921|Giuseppe \"Peppe\"}} he ruled the {{piromalli-ndrina|Piromalli 'ndrina}}, the most powerful on the Gioia Tauro plain, with more than 200 members. From the early 1960s the brothers formed a triumvirate with {{antonio-macri|Antonio Macrì}} of Siderno and {{domenico-tripodo|Domenico Tripodo}} of Reggio, whose advice the other families followed. In 1967 a court banished him from his town for five years.",
   gp('Cites refs [1]–[5]; birth has no footnote.')),
),
S('santa', 'La Santa',
 P("At the end of the 1960s he and other bosses created La Santa, a secret upper tier, and he was initiated into Freemasonry. The old code forbade drug trafficking and dealings with the state; through covert lodges the new leaders could reach police, judges and politicians and so win public contracts. A Messina pentito said Piromalli made himself a \"santista\" and was granted the rank in Toronto. Traditionalists like Macrì and Tripodo resisted, and only the {{first-ndrangheta-war|First 'Ndrangheta War}} of 1974–76, which killed them both, settled the matter, leaving Piromalli and the De Stefano brothers on top.",
   gp('Cites refs [6]–[11].'), c='testimony'),
),
S('getty', 'The Getty ransom',
 P("Piromalli was one of the men charged over the kidnapping of John Paul Getty III in Rome on 10 July 1973. In November a newspaper received a lock of hair and an ear. The grandfather, J. Paul Getty, paid $2.2 million, the maximum that was tax-deductible, and lent his son the rest at four per cent; the boy was found alive on 15 December. Piromalli was arrested in 1974, escaped from a Rome clinic, and was caught again in 1975 at lunch with {{paolo-de-stefano|Paolo De Stefano}}, carrying banknotes from the ransom. Two men were convicted; Piromalli was acquitted for lack of evidence in July 1976. The article says the ransom bought trucks for a transport monopoly on the building of the Gioia Tauro port.",
   gp('Cites refs [14]–[24]; the ransom negotiation has no footnote.'), c='judicial'),
),
S('port', 'The port',
 P("With Peppe he turned the clan into a business that dominated public works around Gioia Tauro, above all the new container port. In 1974, offered a three per cent kickback by the firms building the port and a steelworks, the clans refused and demanded the subcontracts. In 1977 a hit squad led by Peppe killed {{giorgio-de-stefano-1977|Giorgio De Stefano}}. Mommo died of cirrhosis in a prison hospital on 11 February 1979, and Peppe succeeded him.",
   gp('Cites refs [20], [25]–[30].')),
),
])

save_bio('paolo-de-stefano', "The Archi boss who made himself lord of Reggio Calabria, joined a Masonic lodge, and was shot at the start of the second 'Ndrangheta war.", [
S('rise', 'From nobody to lords of Reggio',
 P("Paolo De Stefano was born in {{reggio-calabria|Reggio Calabria}} on 24 January 1943, of a family from the Archi district. He and his brother Giorgio studied at university for some years. \"The De Stefanos... were nobody,\" the pentito Giacomo Lauro said of 1970. The brothers leaned to the far right, backed the 1970 Reggio revolt and Prince Borghese's planned coup, and rose inside the clan of {{domenico-tripodo|Domenico Tripodo}}. In the {{first-ndrangheta-war|First 'Ndrangheta War}} of 1974–76, which began when his brother Giovanni was killed and {{giorgio-de-stefano-1977|Giorgio}} wounded, they became the lords of the city, with the support of the {{piromalli-ndrina|Piromalli}}. Tripodo was killed in a Naples prison with the help of {{raffaele-cutolo|Raffaele Cutolo}}, a partner in drug trafficking.",
   pd('Cites refs [1]–[6]; the start of the war has no footnote.'), c='testimony'),
),
S('santa', 'Lodges and politics',
 P("In the late 1970s he co-founded La Santa with {{girolamo-piromalli|Girolamo Piromalli}}, to link Freemasonry, the 'Ndrangheta and politics, and joined a Masonic lodge himself. A lawyer cousin, Giorgio De Stefano, was later jailed for mediating between that network and politicians. Convicted in the 1979 \"De Stefano + 59\" trial, he fled to France, was arrested at Cap d'Antibes in 1983, and spent only a few days in jail. The prosecutor Salvatore Boemi called him a manager-criminal running a crime \"multinational\" with Cutolo and {{benedetto-santapaola|Santapaola}}.",
   pd('Cites refs [5], [7]–[10], [20].'), c='judicial'),
),
S('death', 'The second war',
 P("In 1983 Giuseppina Condello, sister of his underbosses, married {{antonio-imerti|Antonio Imerti}}, boss of neighbouring Villa San Giovanni, and De Stefano feared the alliance. After a failed attempt on Imerti, he was {{murder-paolo-de-stefano|killed}} on 13 October 1985 by the Condello brothers. The {{second-ndrangheta-war|Second 'Ndrangheta War}} that followed lasted six years and left 621 dead. His brother {{orazio-de-stefano|Orazio}} took over, and his son {{giuseppe-de-stefano|Giuseppe}} later led the clan until his arrest in 2008.",
   pd('Cites refs [10]–[18].')),
),
])

save_bio('giuseppe-morabito', "\"U tiradrittu\" of Africo: twelve years a fugitive, and in the anti-mafia investigators' view the 'Ndrangheta's Provenzano.", [
S('africo', 'Africo',
 P("Giuseppe Morabito, \"'u tiradrittu\" (the straight shooter), was born on 15 August 1934 and comes from {{africo|Africo}} in the Locride. Accused in 1967 of ordering the Locri massacre, in which three men of a rival clan were killed, he was acquitted for lack of evidence in 1971. At the end of the 1980s, after a feud among the families of Africo, he became head of its 'Ndrangheta locale, and in 1989 publicly challenged the national police chief to investigate him. He allegedly chaired the yearly meetings at the sanctuary of {{polsi|Polsi}} during the {{second-ndrangheta-war|Second 'Ndrangheta War}}, and in 1991 became a senior member of the provincial Camera di Controllo set up to prevent another.",
   gm('Cites refs [1]–[6].'), c='alleged'),
),
S('business', 'Messina, cocaine and the Balkans',
 P("His {{morabito-ndrina|clan}} set up a cell in {{messina|Messina}} and, by the article's account, turned its university into a fiefdom, arranging degrees and posts; before a 2001 crackdown, professors were kneecapped and bombs went off in university buildings. He built a joint venture with the {{barbaro-ndrina|Barbaro}}, Pelle and Pesce–Bellocco clans, imported hashish and cocaine with {{mariano-agate|Mariano Agate}}'s Mazara Mafia, and in the late 1990s was supplied with heroin by Balkan traffickers. Several pentiti said he sheltered {{salvatore-riina|Riina}} on the run.",
   gm('Cites refs [1], [5]–[13].'), c='alleged'),
),
S('arrest', '"Treat me well"',
 P("A fugitive from 1992 after a drug-trafficking indictment, he was arrested on 18 February 2004 with his son-in-law. He was armed but did not resist: \"Treat me well.\" The head of the Antimafia Commission called it a bigger catch than Provenzano would be, and the DIA compared his influence to Provenzano's in Cosa Nostra. His son {{rocco-morabito-1960|Rocco}} was arrested in 2010, and a grandson, Salvatore, in 2007 in Milan over 250 kg of cocaine moved through the city's fruit market.",
   gm('Cites refs [1], [4], [14]–[18].')),
),
])

save_bio('antonio-pelle', "\"Ntoni Gambazza\", the illiterate shepherd of San Luca who ran kidnappings and cocaine, won nine trials out of ten, and tried to stop the feud that ended in Duisburg.", [
S('youth', 'A shepherd of Aspromonte',
 P("Antonio Pelle was born in {{san-luca|San Luca}} on 1 March 1932, the fourth child of a very poor family, and grew up an illiterate shepherd in the Aspromonte mountains. Arrested for murder in 1961, he was released in 1970 when his custody ran out, sentenced on appeal to 11 years, 11 months and 11 days, and was a fugitive until 1977. In his early years his lawyer was Giovanni Leone, later President of Italy. He was acquitted in nine of his ten trials.",
   ap('Leone cites ref [8]; the rest has no footnote.')),
),
S('money', 'Kidnappings and cocaine',
 P("In 1989 he was charged with 49 others, including {{giuseppe-morabito|Giuseppe Morabito}}, as part of the \"Anonima sequestri\" of Aspromonte, behind a string of kidnappings in the 1980s; police reckoned his share at 1.5 billion lire. In 1991 he reportedly joined the Camera di Controllo. Investigators found that he and Morabito had given {{antonio-papalia|Antonio Papalia}} 340 million lire for drug shipments: kidnap money moved into cocaine, which replaced kidnapping as the 'Ndrangheta's main business.",
   ap('Cites refs [3], [4].'), c='alleged'),
),
S('duisburg', 'Duisburg',
 P("Facing 26 years for cocaine trafficking, he spent a decade on the run without ever using a phone, a bank card or a computer. On 15 August 2007 six men of his clan were {{duisburg-massacre|shot dead}} outside a pizzeria in Duisburg, a killing tied to the {{nirta-strangio-ndrina|San Luca feud}}. He was not involved, though his son-in-law {{francesco-vottari|Francesco Vottari}} was linked to it; he kept his own branch out and had relatives write to the local paper that the feud was a clash of minor figures.",
   ap('Cites refs [2], [5]–[7].')),
 P("He was arrested on 12 June 2009 in a hospital in Polistena, after police followed his wife there: \"It's all over, it's all over.\" Released for poor health, he died of a heart attack in Locri on 4 November 2009, aged 77. His son {{giuseppe-pelle|Giuseppe}} succeeded him and married into the Barbaro family of Platì.",
   ap('Cites refs [2], [9], [11]–[14].')),
),
])

save_bio('rocco-morabito', "\"The cocaine king of Milan\", who hid in Uruguay for 23 years as a soybean trader, escaped through a prison roof, and was caught in Brazil.", [
S('milan', 'The cocaine king of Milan',
 P("Rocco Morabito was born in {{africo|Africo}} on 13 October 1966 and is related to the boss {{giuseppe-morabito|Giuseppe Morabito}}. At 25 he was in Milan as right-hand man to his uncle Domenico Antonio Mollica, mixing with the city's jet set in double-breasted suits; police photographed him with bodyguards carrying suitcases of cash, and one investigator reckoned he made 15 billion lire in two months. He was nicknamed \"the cocaine king of Milan\", and 'u tamunga after his DKW Munga car. He understood banking and investment and preferred a low profile to violence.",
   rm('Cites refs [2]–[6].')),
 P("In 1994 he was sentenced to 30 years over the trafficking of more than 600 kg of cocaine between Brazil and Italy, and in October 1994 he disappeared.",
   rm('Cites refs [3], [4], [7], [8].'), c='judicial'),
),
S('uruguay', 'Francisco Capeletto',
 P("From 2002 he lived in the Uruguayan resort of Punta del Este as \"Francisco Capeletto\", trading soybeans and land, \"considered a model citizen\". He was caught in a Montevideo hotel on 4 September 2017, after 23 years on the run, because he had enrolled his daughter at school under his real surname; he had a gun, 13 phones and a dozen credit cards. On 24 June 2019, awaiting extradition, he escaped from Montevideo's central prison with three others through a hole in the roof.",
   rm('Cites refs [1], [9]–[17].')),
 P("He was arrested in João Pessoa, Brazil, on 24 May 2021, in an operation involving Italian and Brazilian police, the DEA, Interpol and the FBI, and was extradited to Italy on 6 July 2022 to serve his 30 years.",
   rm('Cites refs [18]–[22].')),
),
])
