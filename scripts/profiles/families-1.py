# Sicilian family profiles, batch 1: Santa Maria di Gesù, Cinisi, Castelvetrano.
# Built from the en.wikipedia articles on each family's best-documented boss.
import sys; sys.path.insert(0, '/home/user/omerta/scripts/profiles')
from _prof import *
def bo(n): return ev('wp-bontade', note=n)
def bd(n): return ev('wp-badalamenti', note=n)
def md(n): return ev('wp-messina-denaro', note=n)

save_profile('santa-maria-di-gesu', "The Bontades' family on Palermo's southern edge: heroin, bankers, freemasons and prime ministers' friends.", [
S('who', 'The Prince of Villagrazia',
 P("The Santa Maria di Gesù family controlled the rural districts on Palermo's southern edge, Villagrazia, Santa Maria di Gesù and Guadagna, which became part of the city in the 1960s. The Bontade men led it for generations. Francesco Paolo \"Don Paolino\" Bontade was one of the most powerful mafiosi in Sicily and a pallbearer at the 1954 funeral of {{calogero-vizzini|Calogero Vizzini}}. In 1964 his son {{stefano-bontade|Stefano}}, 25 years old, took over; he was called \"the Prince of Villagrazia\" and \"the Falcon\". He was among those who ordered the {{viale-lazio|Viale Lazio}} killing of {{michele-cavataio|Michele Cavataio}} in 1969, and in 1970 he sat with {{gaetano-badalamenti|Badalamenti}} and {{luciano-leggio|Leggio}} in the triumvirate that revived the {{commission|Commission}}.",
   bo('Cites refs [1]–[6], [24]. Family-level history is drawn from the article on Stefano Bontade.')),
),
S('money', 'Cigarettes, heroin and building',
 P("When banished mafiosi entered cigarette smuggling, Bontade and others imposed protection on the smugglers of Naples and Palermo. Then came heroin. Bontade was closely tied to the Spatola–Inzerillo–Gambino network that refined Turkish morphine base in Sicily and supplied the {{gambino-family|Gambino family}} in New York; {{giovanni-falcone|Giovanni Falcone}} estimated its earnings at about US$600 million, much of it put into property, and {{rosario-spatola-1940|Rosario Spatola}} became Palermo's biggest builder. {{francesco-marino-mannoia|Francesco Marino Mannoia}}, a chemist of the family, later said he refined at least 1,000 kilograms of heroin for Bontade, and that the banker {{michele-sindona|Michele Sindona}} laundered the proceeds.",
   bo('Cites refs [7]–[11]. Marino Mannoia\'s statements are testimony.'), c='testimony'),
),
S('politics', 'Politicians and freemasons',
 P("Bontade was linked to the Christian Democrat {{salvo-lima|Salvo Lima}}, and through the Salvo cousins, Sicily's tax collectors, to Giulio Andreotti; in 2004 the Court of Cassation found that Andreotti had had close ties with Bontade and Badalamenti. Marino Mannoia said Andreotti asked Bontade to prevent the killing of {{piersanti-mattarella|Piersanti Mattarella}}, who was nevertheless {{murder-mattarella|murdered}} in January 1980. Bontade's brother-in-law, a fellow freemason, helped organise Sindona's secret trip to Sicily.",
   bo('Cites refs [16]–[20]; the Cassation finding is judicial, the rest testimony.'), c='judicial'),
),
S('end', 'The end of the family\'s power',
 P("The Corleonesi went after Bontade's coalition for control of the heroin trade, killing his allies outside Palermo first. On 23 April 1981, his 42nd birthday, Bontade was {{murder-bontade|shot dead}} at a red light on his way home, by a gunman with an AK-47. In the following months many of his friends and relatives were killed to stop them avenging him. Two of his closest men, {{tommaso-buscetta|Tommaso Buscetta}} and {{salvatore-contorno|Salvatore Contorno}}, became state witnesses, and their testimony helped Falcone and {{paolo-borsellino|Borsellino}} build the Maxi Trial.",
   bo('Cites refs [1], [26]–[29].')),
),
])

save_profile('cinisi', "Don Tano's town: an airport built on his stone, a radio that mocked him, and the murder of Peppino Impastato.", [
S('who', 'Don Tano',
 P("{{gaetano-badalamenti|Gaetano \"Don Tano\" Badalamenti}} (1923–2004) was capofamiglia of {{cinisi|Cinisi}}, west of Palermo, and in the 1970s head of the Commission. A field hand from the age of ten, he fled to the United States in 1947 to escape a murder charge, was deported in 1950 and set up a lemon business at home. He took over the Cinisi family in 1963, after a car bomb killed his predecessor {{cesare-manzella|Cesare Manzella}} during the First Mafia War.",
   bd('Cites refs [1], [3]–[5]. Family history is drawn from the article on Badalamenti.')),
),
S('money', 'The airport and the Pizza Connection',
 P("Badalamenti's construction firms, concrete plant and trucks supplied crushed rock for Palermo's Punta Raisi airport, which lay within the Cinisi family's territory; in the early 1960s he bribed officials to put the airport near his town despite the awkward geography. His companies employed many townspeople and made him rich. From 1975 to 1984 he was one of the ringleaders of the {{pizza-connection-trial|Pizza Connection}}, a US$1.65 billion operation that moved heroin from the Middle East through pizzerias in the American north-east and Midwest. {{arrest-badalamenti|Arrested in Madrid}} in 1984 and tried in New York, he received 45 years in 1987.",
   bd('Cites refs [1], [2], [4], [5], [7], [15]–[20].')),
),
S('town', '"Mafiopoli"',
 P("Badalamenti controlled Cinisi completely. The local Carabinieri reportedly liked him, and Giovanni Impastato told the Antimafia Commission he often saw police walking \"arm in arm\" with him and his men. Giovanni's brother {{peppino-impastato|Peppino Impastato}} answered with satire: on his daily radio programme he mocked politicians and mafiosi, called the town \"Mafiopoli\" and Badalamenti \"Tano Seduto\", Sitting Tano. He was {{murder-impastato|murdered}} in 1978. In April 2002 an Italian court convicted Badalamenti of the killing and gave him life.",
   bd('Cites refs [6], [28], [29].'), c='judicial'),
 P("By then Badalamenti had long lost his power. He was {{expulsion-badalamenti|expelled from the Commission}} in 1978 after killing Francesco Madonia against the advice of his allies, was replaced in Cinisi by his cousin Antonio, and fled to Brazil. He died in an American prison hospital in 2004. Writers disagreed about him: one called him \"a manipulator who would do anything to regain leadership\", another \"a man of unusual dignity\".",
   bd('Cites refs [3], [13], [14], [30].')),
),
])

save_profile('castelvetrano', "Matteo Messina Denaro's town: thirty years of hiding, and supermarkets, wind farms and olive groves as a bank.", [
S('who', 'Don Ciccio and his son',
 P("Castelvetrano, in the province of Trapani, was the mandamento of {{francesco-messina-denaro|Francesco \"Don Ciccio\" Messina Denaro}}, who began as an armed guard for the D'Alì family, wealthy landowners and founders of the Banca Sicula, and became their estate overseer. His son {{matteo-messina-denaro|Matteo}}, born there in 1962, reportedly learned to shoot at 14. When Don Ciccio died in 1998 Matteo took over the mandamento, and after {{vincenzo-virga|Vincenzo Virga}}'s arrest in 2001 he led the Mafia of the whole province, said to have merged its 20 families into a single mandamento.",
   md('Cites refs [4], [5], [7], [10]; the claim that the Trapani Mafia is the strongest outside Palermo has no footnote and is left out.')),
),
S('money', 'A bank of businesses',
 P("Investigators traced his networks to Venezuela, Colombian cartels, the 'Ndrangheta, Belgium and Germany. His money moved through legitimate business. In 2008, 700 million euros were seized from the man who held the SPAR supermarket franchise for western Sicily, believed to launder for Cosa Nostra; a prosecutor said Messina Denaro knew the supermarkets' accounts in detail. In 2010 a record 1.5 billion euros was seized from an investor in wind and solar energy, and further seizures hit construction magnates and olive groves. At his arrest his assets were estimated at at least 4 billion euros.",
   md('Cites refs [11], [37], [41]–[43], [51], [54], [76], [77].')),
),
S('image', 'Diabolik',
 P("He was called \"Diabolik\", after the comic-book thief, and \"the Skinny\". The press painted him as a playboy with a Porsche, Rolex, Ray-Bans and Armani, unlike Riina and Provenzano with their show of conservative family values. He took a prominent role in the {{bombings-1993|1993 bombings}} in Florence, Milan and Rome, went into hiding that June, and later received life sentences for those attacks and for {{capaci-bombing|Capaci}} and {{via-damelio-bombing|via D'Amelio}}.",
   md('Cites refs [1], [8], [17], [18], [22], [58].')),
),
S('hiding', 'Thirty years',
 P("For about thirty years he lived largely undetected, communicating by pizzini signed \"Alessio\". His brother and sister were convicted of helping him. Searches around Castelvetrano failed; in 2021 Dutch police arrested an Englishman by mistake. On 16 January 2023 he was {{arrest-messina-denaro|arrested}} outside a private clinic in Palermo where he was receiving chemotherapy under a false name. A prosecutor said part of the local middle class had helped him. He died of colon cancer on 25 September 2023.",
   md('Cites refs [29], [46]–[50], [64], [66], [72]–[79].')),
),
])
