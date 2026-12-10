# Clan profiles, batch 8: Cuntrera-Caruana, Catania family, Nuova Famiglia.
import sys; sys.path.insert(0, '/home/user/omerta/scripts/profiles')
from _prof import *
src('wp-cuntrera-caruana', 'Cuntrera-Caruana Mafia clan', 'Cuntrera-Caruana_Mafia_clan')
src('wp-catania-family', 'Catania Mafia family', 'Catania_Mafia_family')
src('wp-nuova-famiglia', 'Nuova Famiglia', 'Nuova_Famiglia')
def cc(n): return ev('wp-cuntrera-caruana', note=n)
def ct(n): return ev('wp-catania-family', note=n)
def nf(n): return ev('wp-nuova-famiglia', note=n)

save_profile('cuntrera-caruana-clan', "\"The Rothschilds of the Mafia\": a village clan that became Cosa Nostra's bankers on three continents.", [
S('who', 'Siculiana',
 P("The Cuntrera and Caruana families came from {{siculiana|Siculiana}}, a village on Sicily's south coast in the province of Agrigento, and married into each other to bind their alliance. The clan once served as armed guards for the local baron. When land reform came in the 1950s the Mafia brokered the sale of his estates and took seats on the town council; at one point the mayor was a notorious mafioso. A police report of 1966 found the village had been ruled by mafiosi for years, and the court in Agrigento banished them. A Christian Democrat politician, Calogero Mannino, attended a Caruana wedding in 1977.",
   cc('Cites refs [1], [4]–[6].')),
),
S('abroad', 'Montreal, Caracas, Woking',
 P("Montreal was the first base abroad; Pasquale and Liborio Cuntrera arrived in 1951. After the crackdown that followed the {{ciaculli-massacre|Ciaculli massacre}} and the 1966 banishments, most of the clan left: to Montreal, Rio de Janeiro and {{caracas|Caracas}}. In the early 1970s they regrouped around homes in Ostia near Rome, Woking in England, Caracas and Montreal, which became bases for drug trafficking. The Italian press called them \"the Rothschilds of the Mafia\" or \"the bankers of Cosa Nostra\"; prosecutors described an international holding that supplied routes and laundering channels to the whole organisation, and police said Venezuela had in effect become Sicilian Mafia territory.",
   cc('Cites refs [1], [2], [7], [8].')),
),
S('drugs', 'Heroin, then cocaine',
 P("Clan members appear in both the French Connection of the 1970s and the {{pizza-connection-trial|Pizza Connection}} of the 1980s. {{tommaso-buscetta|Buscetta}} said he was told in Montreal in 1969 that they were trafficking heroin, and in 1981 {{gaspare-mutolo|Gaspare Mutolo}} organised a 400-kilogram shipment to the United States with the clan taking half. In Venezuela they moved into cocaine: {{alfonso-caruana|Alfonso Caruana}} linked the Cali cartel with 'Ndrangheta distributors and smuggled eleven tonnes into Italy between 1991 and 1994. In March 1994 Italian police seized 5,497 kilograms near Turin, a European record at the time. The cocaine business later moved to Canada with the consent of the Montreal boss Vito Rizzuto.",
   cc('Cites refs [1], [5], [9]–[12].')),
),
S('fall', 'Expelled and arrested',
 P("Giovanni Falcone had sought their extradition before he was killed. In September 1992 Venezuela expelled Pasquale, Paolo and Gaspare Cuntrera, who were arrested on arrival in Rome. When Pasquale walked out of prison two weeks early in 1998 because of a paperwork error, the scandal nearly cost two ministers their jobs; he was caught days later in Spain. Alfonso Caruana was arrested in Ontario in July 1998, pleaded guilty and was later extradited to Italy.",
   cc('Cites refs [1], [3], [13]–[31].'), c='judicial'),
),
])

save_profile('catania-family', "The Mafia of eastern Sicily: from Calderone to Santapaola, and a city that long seemed untouched.", [
S('who', 'A city that seemed untouched',
 P("The Catania family dominates organised crime in Catania and its province, with reach into Messina and Malta. For a long time the city appeared free of the Mafia, an image the organisation helped cultivate through its influence over the press and its alliances with business and politics. Cosa Nostra arrived in 1925, when the Palermo Tagliavia family came for illegal gambling and needed local partners. After the war the family rebuilt itself on black-market cigarettes.",
   ct('Cites refs [1], [3]–[5].')),
),
S('calderone', 'Calderone and Santapaola',
 P("In the 1960s {{giuseppe-calderone|Giuseppe Calderone}}, \"silver throat\", rose to lead the family; his brother {{antonino-calderone|Antonino}}, initiated in 1962, later became a pentito and exposed its structure. {{benedetto-santapaola|Nitto Santapaola}} rose quickly and in the 1970s grew close to {{salvatore-riina|Totò Riina}}, a \"Corleonese strategy\" in Antonino's words. On 8 September 1978 Calderone was lured to a meeting arranged by Santapaola and Salvatore Ferrera, men he trusted, and ambushed near Aci Castello; he died three days later. Santapaola became the family's representative, while a rival group around {{alfio-ferlito|Alfio Ferlito}} sided with the Palermo bosses Bontade and Inzerillo.",
   ct('Cites refs [4], [7]–[14].'), c='testimony'),
 P("In the early 1980s Santapaola built a large criminal empire with public killings, among them the 1982 massacre on Via dell'Iris. He moved freely, dining with politicians and entrepreneurs, until he was charged with the murder of General {{carlo-alberto-dalla-chiesa|dalla Chiesa}} and went into hiding. He was {{arrest-santapaola|arrested}} on 18 May 1993 in a farmhouse near Caltagirone, asleep beside his wife. He reportedly said, \"Everything comes to an end.\"",
   ct('Cites refs [15]–[19].')),
),
S('after', 'Santapaola–Ercolano',
 P("Since 1993 control has passed between the Santapaola and Ercolano families. {{aldo-ercolano|Aldo Ercolano}}, long the family's operational arm, was convicted among other crimes of the 1984 {{murder-fava|murder of the journalist Giuseppe Fava}}. {{vincenzo-santapaola|Vincenzo Santapaola}}, Nitto's son, reportedly managed the \"bacinella\", the common fund from extortion. The family lives from extortion, drug trafficking and the infiltration of legitimate business: a trucking cartel with the {{casalesi|Casalesi}} in 2010, a Messina network that a judge called an \"invisible bubble\", and illegal online betting through companies in Malta.",
   ct('Cites refs [2], [21]–[33].')),
),
])

save_profile('nuova-famiglia', "The alliance of Camorra bosses that destroyed Cutolo, then turned on itself.", [
S('who', 'Against Cutolo',
 P("The Nuova Famiglia was a confederation of the most powerful Camorra bosses, formed in the late 1970s to fight {{raffaele-cutolo|Raffaele Cutolo}}'s {{nco|NCO}}, and linked to the Sicilian Mafia. {{luigi-giuliano|Luigi Giuliano}}, still young, called about 200 men to a garage in Forcella and within weeks led the anti-Cutolo faction, with {{luigi-vollaro|Luigi Vollaro}} of Portici as his main ally. From 1980 others joined: {{michele-zaza|Michele Zaza}}, {{carmine-alfieri|Carmine Alfieri}} of Nola, the {{nuvoletta-clan|Nuvoletta}} brothers of Marano, {{antonio-bardellino|Antonio Bardellino}} of the Casalesi, {{michele-d-alessandro|Michele D'Alessandro}}, {{pasquale-galasso|Pasquale Galasso}}, {{valentino-gionta|Valentino Gionta}}, and {{umberto-ammaturo|Umberto Ammaturo}}, who handled cocaine from South America.",
   nf('Cites refs [1]–[7].')),
),
S('war', 'The war',
 P("The {{nco-nf-war|war}} cost so many lives that it drew the police, and Cosa Nostra brokered a settlement that favoured the Nuova Famiglia. Alfieri and Galasso then went after the NCO's leaders: its financier was murdered in November 1982 and its military chief {{vincenzo-casillo|Vincenzo Casillo}} died in a car bomb in January 1983. Gangs deserted Cutolo for Alfieri.",
   nf('Cites refs [8], [9].')),
 P("With Cutolo beaten, the allies fought each other. From late 1983 the Nuvoletta were at war with Bardellino, with Alfieri on Bardellino's side; {{murder-ciro-nuvoletta|Ciro Nuvoletta}} was killed in June 1984 and eight men of the Gionta clan in the {{torre-annunziata-massacre|Torre Annunziata massacre}} that August. Bardellino was killed in Brazil in 1988 by his own lieutenant. In 1992 Galasso became the Camorra's most important pentito, and Alfieri, arrested soon after, also cooperated. Lorenzo Nuvoletta's death in April 1994 marked the end of the Nuova Famiglia.",
   nf('Cites refs [11]–[14].')),
),
])
