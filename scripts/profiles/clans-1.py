# Clan/family profiles, batch 1: Corleonesi, Casalesi, Di Lauro.
import sys; sys.path.insert(0, '/home/user/omerta/scripts/profiles')
from _prof import *
src('wp-corleonesi', 'Corleonesi', 'Corleonesi')
src('wp-casalesi', 'Casalesi clan', 'Casalesi_clan')
src('wp-di-lauro-clan', 'Di Lauro clan', 'Di_Lauro_clan')
def c(n): return ev('wp-corleonesi', note=n)
def k(n): return ev('wp-casalesi', note=n)
def d(n): return ev('wp-di-lauro-clan', note=n)

save_profile('corleonesi', "The \"peasants\" from the hill town who took over Cosa Nostra from within, and nearly destroyed it.", [
S('who', 'A parallel Cosa Nostra',
 P("The Corleonesi were never a single family. They were an alliance built from the 1970s by {{salvatore-riina|Totò Riina}} and {{bernardo-provenzano|Bernardo Provenzano}}, the heirs of {{luciano-leggio|Luciano Leggio}}, around the {{corleone-family|Corleone family}}. The Corleone bosses secretly initiated \"men of honour\" who were not from Corleone and hid their status from the rest of the organisation. Mafiosi of other families who sided with Riina and Provenzano were counted as Corleonesi too. The network cut across family lines, which broke Cosa Nostra's own rules of loyalty. The pentito {{leonardo-messina|Leonardo Messina}} called the coalition a kind of parallel Cosa Nostra.",
   c('Secret initiations cite ref [6]; Messina cites [7]; the formation of the network has no footnote.')),
 P("Palermo's established families looked down on them as \"i viddani\", the peasants, or \"peri 'ncritati\", muddy feet. That contempt proved a serious miscalculation. Besides Leggio, Riina, Provenzano and {{leoluca-bagarella|Leoluca Bagarella}}, men counted among the Corleonesi include {{giovanni-brusca|Giovanni Brusca}} of San Giuseppe Jato, {{benedetto-santapaola|Nitto Santapaola}} of Catania, {{michele-greco|Michele Greco}}, {{giuseppe-calo|Pippo Calò}} of Porta Nuova and {{matteo-messina-denaro|Matteo Messina Denaro}} of Castelvetrano.",
   c('Nicknames cite refs [3] and [4]; Brusca cites [7]; the rest of the list has no footnote.')),
),
S('men', 'The men, in the words of those who knew them',
 P("The pentito {{antonino-calderone|Antonino Calderone}} left first-hand portraits. He said Leggio enjoyed killing and could frighten even other mafiosi. He called Riina \"unbelievably ignorant\" but intuitive and hard to read, and described Riina and Provenzano as both clever and ferocious. Riina's philosophy, in Calderone's account, was that it was better to cut off a whole arm than to put up with an injured finger.",
   c('Cites refs [8], [9] and [10].'), c='testimony'),
),
S('rise', 'How they took over',
 P("Messina described the method: the Corleonesi removed rivals one at a time, used other mafiosi to eliminate the old bosses, and then turned on those allies in turn. Among the men later removed he named {{mario-prestifilippo|Mario Prestifilippo}}, {{vincenzo-puccio|Vincenzo Puccio}} and Pino Greco. Recruits were drawn in by the promise that they would become bosses themselves.",
   c('Cites ref [11].'), c='testimony'),
 P("Through the 1970s the coalition was opposed mainly by {{gaetano-badalamenti|Gaetano Badalamenti}}, {{stefano-bontade|Stefano Bontade}} and {{salvatore-inzerillo|Salvatore Inzerillo}}, who defended the old balance between the families and the {{commission|Commission}}. Palermo bosses Calò, {{filippo-marchese|Filippo Marchese}} and {{rosario-riccobono|Rosario Riccobono}} secretly sided with the Corleonesi. In 1977 Riina had Badalamenti {{expulsion-badalamenti|expelled}} from the Commission, and Michele Greco replaced him. The 1978 killings of {{giuseppe-calderone|Giuseppe Calderone}} and {{murder-di-cristina|Giuseppe Di Cristina}} and the Commission's power to suspend a family's leader and install a regent gave them more control. The {{second-mafia-war|Second Mafia War}} of 1981–83 followed. Bontade was {{murder-bontade|machine-gunned in his car}} in Palermo on 23 April 1981, and Inzerillo was {{murder-inzerillo|killed}} three weeks later with the same Kalashnikov. The Corleonesi came out of it with a near-dictatorship over Cosa Nostra.",
   c('Cites refs [2], [12]–[14]; the details of the Bontade and Inzerillo killings have no footnote.')),
),
S('state', 'War on the state',
 P("Between 1979 and 1983 Riina's faction broke the Commission's rule that a public official could be killed only with unanimous approval. It killed roughly fifteen judges, prosecutors and police officers, among them {{boris-giuliano|Boris Giuliano}}, {{emanuele-basile|Emanuele Basile}}, {{cesare-terranova|Cesare Terranova}}, {{rocco-chinnici|Rocco Chinnici}}, the regional president {{piersanti-mattarella|Piersanti Mattarella}}, the Communist leader {{pio-la-torre|Pio La Torre}} and General {{carlo-alberto-dalla-chiesa|Carlo Alberto dalla Chiesa}}. The press called them \"excellent cadavers\". Many of the officials were investigating the heroin trade, and the killings aimed to weaken the state before it could strike, not to answer it.",
   c('Cites ref [15].')),
),
S('fall', 'Arrest, split and decline',
 P("Riina was {{arrest-riina|arrested}} on 15 January 1993. By then even hardline members found his reign of terror disgusting. Bagarella led a {{bombings-1993|bombing campaign}} on the mainland, in Florence, Milan and Rome, that killed 10 people and injured 93. Provenzano took over and clashed with Bagarella, who wanted more violence. After the {{capaci-bombing|Capaci}} and {{via-damelio-bombing|via D'Amelio}} murders of 1992, Provenzano preferred patience, compartmentalisation, coexistence with the state and quiet infiltration of public spending.",
   c('Riina arrest cites [16]; his reputation [17][18]; the clash [19]; the 1993 casualty figures and Provenzano\'s approach have no footnote.')),
 P("Brusca later claimed that Provenzano had \"sold\" Riina to the authorities in exchange for Riina's archive of compromising material. By 2002 the alliance had split between hardliners in prison, led by Riina and Bagarella, and the moderate \"Palermitani\" around Provenzano, {{antonino-giuffre|Antonino Giuffrè}}, {{salvatore-lo-piccolo|Salvatore Lo Piccolo}} and Messina Denaro. Provenzano was {{arrest-provenzano|captured}} near Corleone on 11 April 2006, and the power of the Corleonesi was greatly reduced. When he entered a prison block in Terni, Riina's son {{giovanni-riina|Giovanni}} called him a \"sbirro\", a police informer.",
   c('Brusca\'s claim cites [20][21] and is an unproven allegation; the split [22]; capture [23]; Giovanni Riina [24].'), c='alleged'),
 P("Bagarella told a court in 2002 that politicians had broken agreements with the Mafia over prison conditions. Giuffrè later alleged contacts in 1993 with representatives of Silvio Berlusconi while Forza Italia was being founded, including a promise to repeal the harsh 41-bis prison regime. Those claims were not confirmed.",
   c('Bagarella cites [22]; the Giuffrè allegation has no footnote and the article says it was not confirmed.'), c='alleged'),
),
])

save_profile('casalesi', "The Camorra's builders: cement, waste and buffalo country, run from the towns north of Naples.", [
S('who', 'A confederation in the Terra di Lavoro',
 P("The Casalesi are a confederation of Camorra clans in the province of Caserta, based in {{casal-di-principe|Casal di Principe}} and San Cipriano d'Aversa. They are counted among the most powerful Camorra groups. Unlike the street clans of Naples, they specialised in construction and kept a lower profile than the clans that lived on drug dealing. Their founder was {{antonio-bardellino|Antonio Bardellino}}, in the 1970s.",
   k('Cites ref [1]; the infobox gives the founder and decade.')),
),
S('money', 'How they made money',
 P("In the 1980s Bardellino reportedly decided that cocaine paid better than heroin. He organised shipments from Latin America to Aversa through a fish-flour import–export business. Heroin went the other way, to New York's {{gambino-family|Gambino family}}, hidden in espresso filters. When one load was seized, Bardellino is said to have told {{john-gotti|John Gotti}} he would send twice as much by another route.",
   k('Cites ref [2] (Saviano, Gomorrah); anecdotal.'), c='testimony'),
 P("Over time the clan became known for cement and the milk industry, for supplying drugs to the Mafia in Palermo, and for alliances with Albanian and Nigerian criminal groups. Its total assets have been estimated at about 30 billion euros. It was heavily involved in the Campania waste crisis, when toxic waste was dumped across the region in the 1990s and 2000s. The waste boss Gaetano Vassallo admitted that for twenty years he had systematically bribed local politicians and officials to look the other way.",
   k('Cement, milk, alliances and the 30 billion estimate cite ref [2]; waste and Vassallo cite [3][4].')),
 P("In 2010 investigators uncovered a cartel between the Casalesi and the {{catania-family|Santapaola–Ercolano family}} of Catania that fixed prices for trucking fruit and vegetables across central and southern Italy. Traders at the Fondi market were forced to use a single Sicilian transport company run by Giuseppe Ercolano, Santapaola's brother-in-law. About 60 people were arrested, among them Paolo Schiavone, son of {{francesco-schiavone|Francesco Schiavone}}, picked up on his honeymoon cruise.",
   k('Cites ref [11].')),
),
S('wars', 'Blood inside the clan',
 P("In the Camorra war of the early 1980s the Casalesi fought with the {{nuova-famiglia|Nuova Famiglia}} against {{raffaele-cutolo|Raffaele Cutolo}}. Afterwards Bardellino settled in Santo Domingo, and his military chiefs, Schiavone and {{francesco-bidognetti|Francesco Bidognetti}}, wanted their independence. They turned his right-hand man {{mario-iovine|Mario Iovine}} against him, and in 1988 Iovine killed Bardellino at his villa in Brazil. Schiavone took over. When Vincenzo De Falco was suspected of tipping off the police about him in 1990, four years of war followed: De Falco was machine-gunned in 1991, and Iovine was shot dead in a telephone booth in Portugal.",
   k('All cite ref [2] (Saviano, Gomorrah); no other footnotes.')),
 P("On 18 September 2008 six African immigrants were shot dead at {{castel-volturno-massacre|Castel Volturno}}, in what was believed to be a dispute between the Casalesi and immigrant drug gangs. Riots followed the next day, and the government sent 500 troops into the area.",
   k('Cites refs [12][13].')),
),
S('justice', 'The Spartacus trial',
 P("The 2004 arrest in Poland of Schiavone's cousin Francesco \"Cicciariello\" Schiavone, charged with ten murders, brought the investigations together into the Spartacus trial. More than 1,300 people were investigated and 500 witnesses testified. Five people connected with the case were murdered while it ran, among them an interpreter, and a judge and two journalists were threatened with death. The trial of 36 clan members {{spartacus-verdict|ended on 19 June 2008}}, after ten years: all were found guilty, and Schiavone, Bidognetti, {{antonio-iovine|Antonio Iovine}} and {{michele-zagaria|Michele Zagaria}} received life terms.",
   k('Cites refs [5]–[8]. The total of 16 life terms has no footnote and is left out.'), c='judicial'),
 P("Iovine and Zagaria ran the clan together from hiding until Iovine's arrest on 17 November 2010. Zagaria was caught on 7 December 2011 in a bunker near his home. The clan has since been led by members never arrested or since released.",
   k('Arrests cite [9][10]; the current leadership is tagged "citation needed".')),
),
])

save_profile('di-lauro-clan', "Europe's largest open-air drug market, and the feud that became Gomorrah.", [
S('who', 'Ciruzzo the millionaire',
 P("The Di Lauro clan was founded in 1982 by {{paolo-di-lauro|Paolo Di Lauro}}, \"Ciruzzo 'o milionario\", from Via Cupa dell'Arco in {{secondigliano|Secondigliano}}, on the northern edge of Naples. At its height it controlled Secondigliano, {{scampia|Scampia}}, Miano, Marianella and Piscinola and the towns of Casavatore, Melito, Arzano, Villaricca and Mugnano, with interests in France, the Netherlands and Spain. Its business was murder, extortion, drug trafficking, smuggling and money laundering.",
   d('Founding cites ref [1]; territory and activities have no footnote.')),
),
S('money', 'The drug supermarket',
 P("From the mid-1990s to the early 2000s Secondigliano became what was called the largest open-air narcotics market in Europe. Investigators put the clan's drug income in the early 2000s at about 200 million euros a year; a figure of more than 500,000 euros a day is also given without a source. The money went into dozens of flats in Naples, shops in France and the Netherlands, and firms importing fur, fake fur and lingerie; {{cosimo-di-lauro|Cosimo Di Lauro}} sometimes flew to Paris to oversee the French side. The clan also made counterfeit clothing in the Netherlands. According to a pentito, it traded drugs with the {{sacra-corona-unita|Sacra Corona Unita}}.",
   d('Market cites [5]; 200 million [4]; property and fur [6]; counterfeits [7]; SCU ties [8][9]; the daily figure has no footnote.')),
 P("Paolo Di Lauro laid down rules. Members could not kill each other over money; disputes went to a meeting of the leadership. No one could kill a rival over territory without the clan council's authorisation. Affairs and courting a member's partner were punishable by death.",
   d('Cites ref [24].'), c='testimony'),
),
S('feud', 'The Scampia feud',
 P("Paolo Di Lauro went into hiding in 2002 and left the business to his sons Cosimo and Vincenzo. That year anti-mafia investigators moved in and jailed several key members. Former allies led by {{raffaele-amato|Raffaele Amato}} broke away as the \"Scissionisti\" and in 2004 started the {{scampia-feud|Scampia feud}}, a war fought street by street in the housing projects. The old guard lost power. The feud inspired the television series Gomorrah.",
   d('Fugitive and succession cite [13][14]; the 2002 investigation, the feud and the TV link have no footnote.')),
),
S('after', 'Sons, arrests and a new business model',
 P("Cosimo Di Lauro, the \"designer don\", was arrested in 2005, received a life term and died in prison in 2022. {{marco-di-lauro|Marco Di Lauro}} was caught in Naples on 2 March 2019 after years as a fugitive. Other sons were arrested and released in turn; Roberto Saviano reported that Vincenzo and Ciro took over after Marco's arrest.",
   d('Cites refs [15]–[23].')),
 P("By 2021 anti-mafia reports said the clan, though weakened, was recovering by changing its shape: less extortion and street crime, new ways of laundering money, smuggling of foreign-made tobacco and counterfeiting across Europe. In July 2019 police seized 300 million euros, including 600 properties, from a businessman believed to be linked to the clan, and in October 2021 Spanish police arrested its suspected tobacco man in Málaga.",
   d('Cites refs [3], [10]–[12].')),
),
])
