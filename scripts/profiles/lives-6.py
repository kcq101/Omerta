# Life stories, batch 6: Calò, Zagaria, Paolo Di Lauro, Carlo Gambino, Costello, Genovese.
import sys; sys.path.insert(0, '/home/user/omerta/scripts/profiles')
from _prof import *
src('wp-michele-zagaria', 'Michele Zagaria', 'Michele_Zagaria')
src('wp-paolo-di-lauro', 'Paolo Di Lauro', 'Paolo_Di_Lauro')
def ca(n): return ev('wp-calo', note=n)
def za(n): return ev('wp-michele-zagaria', note=n)
def dl(n): return ev('wp-paolo-di-lauro', note=n)
def gb(n): return ev('wp-carlo-gambino', note=n)
def co(n): return ev('wp-costello', note=n)
def ge(n): return ev('wp-genovese', note=n)

save_bio('giuseppe-calo', "\"The cashier of Cosa Nostra\": a Palermo boss who posed as an antiques dealer in Rome and sided with the Corleonesi against his best friend.", [
S('palermo', 'Porta Nuova',
 P("Giuseppe \"Pippo\" Calò was born on 30 September 1931 and grew up in Palermo. He was inducted into the {{porta-nuova|Porta Nuova}} family at 23, after a murder to avenge his father, and became its head around 1962–63, succeeding Gaetano Filippone, reportedly a distant relative. {{tommaso-buscetta|Tommaso Buscetta}}, a member of the same family, was his close friend. From 1974 he sat on the {{commission|Commission}}, and in the mid-1970s he reportedly built ties with the Camorra bosses Lorenzo Nuvoletta and Vincenzo Lubrano.",
   ca('Filippone cites ref [1]; Camorra ties refs [2], [3]; the rest has no footnote. The friendship with Buscetta is the article\'s "former best friend".')),
),
S('rome', 'The cashier in Rome',
 P("In the early 1970s he moved to Rome. Calling himself Mario Agliarolo, an antiques dealer, he invested in property and laundered money for many families, and built links with the Banda della Magliana, with neo-fascists and with figures in the intelligence services. The press and prosecutors called him \"the cashier of Cosa Nostra\".",
   ca('No footnote.'), c='alleged'),
 P("In 1991 {{francesco-marino-mannoia|Francesco Marino Mannoia}} claimed that the banker Roberto Calvi had been killed in 1982 on the orders of Calò and Licio Gelli because he lost Mafia money. Calò was tried for the murder and acquitted in 2007 for insufficient evidence, a verdict upheld in 2010 and 2011. \"I had no interest in killing Calvi,\" he said.",
   ca('Cites refs [11]–[22].'), c='judicial',
   note='The acquittal is the court finding; the accusation came from a pentito.'),
),
S('war', 'Against his friend',
 P("In the {{second-mafia-war|Second Mafia War}} he backed {{salvatore-riina|Riina}}. In September 1982 he took part, according to the article, in the {{disappearance-buscetta-sons|murder of Buscetta's sons}}; in November he was involved in the killings of {{rosario-riccobono|Rosario Riccobono}} and {{salvatore-scaglione|Salvatore Scaglione}}. On 23 December 1984 a bomb on the 904 express between Florence and Bologna killed 16 people and injured 267; in 1989 a court sentenced Calò to life for ordering and organising it, a verdict confirmed in 1992.",
   ca('Cites refs [4], [5], [8]–[10]. Death tolls for the train bombing differ between sources (16 or 17).'), c='judicial'),
),
S('prison', 'A mafioso, not a butcher',
 P("He was {{arrest-calo|arrested}} on 30 March 1985 at a villa near Rieti with {{antonio-rotolo|Antonio Rotolo}}, and at the Maxi Trial received 23 years; {{salvatore-cancemi|Salvatore Cancemi}} replaced him at Porta Nuova. Later trials gave him life sentences for the murders of {{piersanti-mattarella|Mattarella}}, {{pio-la-torre|La Torre}}, {{carlo-alberto-dalla-chiesa|dalla Chiesa}}, {{boris-giuliano|Giuliano}}, {{cesare-terranova|Terranova}}, {{salvo-lima|Lima}}, {{rocco-chinnici|Chinnici}} and the trade unionist {{franco-imposimato|Franco Imposimato}}, and for the {{via-damelio-bombing|Via D'Amelio}} bombing. In 2001 he declared that he had left Cosa Nostra and admitted it existed and that he had sat on its Commission, but he refused to name anyone. \"I am a mafioso,\" he said, \"but I don't want to be accused of bloodbaths.\"",
   ca('Cites refs [6], [7], [23]–[38].'), c='judicial'),
),
])

save_bio('michele-zagaria', "\"Capastorta\", the Casalesi's king of public tenders, found after 16 years in a bunker under Casapesenna.", [
S('life', 'The king of tenders',
 P("Michele Zagaria was born in San Cipriano d'Aversa on 21 May 1958 and rose in the {{casalesi|Casalesi}} in the 1980s alongside {{francesco-schiavone|Francesco Schiavone}}. He was nicknamed \"Capastorta\", twisted head, for his violent reputation. In 1988 he was arrested with a submachine gun in his car. In December 1995 the Spartacus investigation named him as one of the clan's heads, and he vanished; he stayed on the Interior Ministry's most-wanted list until 2011.",
   za('Nickname cites ref [1]; the warrant refs [2], [3]; the rest has no footnote.')),
 P("With his brother Pasquale he became, according to informants, the \"king of tendering\": their firms won contracts for the high-speed railway, a new prison, a local railway and a NATO radar base. With {{antonio-iovine|Antonio Iovine}} he represented a businesslike new Camorra with alliances in Calabria. Informants described a boss who took cocaine the clan forbade its men, kept a tiger on a leash at his villas, and told his men to do what he said, not what he did. Roberto Saviano wrote that \"Michele Zagaria and his construction firms know no rival\".",
   za('Cites refs [3]–[6].'), c='testimony'),
),
S('capture', '"Your state has won"',
 P("He received a life sentence in his absence at the end of the {{spartacus-verdict|Spartacus trial}}. On 7 December 2011 police broke into a bunker in Casapesenna and arrested him after 16 years on the run. \"You won,\" he told them. \"Your state has won.\" Officers embraced and shouted \"Long live the police, long live legality.\" He is serving life in prison.",
   za('Cites refs [6]–[10]. The article dates the sentence to January 2010, but its sources are from June 2008.'), c='judicial'),
),
])

save_bio('paolo-di-lauro', "The Secondigliano boss who ran Scampia's drug market like a franchise, until his own men split away.", [
S('life', 'From underling to boss',
 P("Paolo Di Lauro was born in Naples on 26 August 1953 and came from {{secondigliano|Secondigliano}}. For years he was the obedient lieutenant of {{aniello-la-monica|Aniello La Monica}}, and was among the mourners when La Monica was murdered in 1982; informers later claimed he was involved in the killing. He was first arrested in 1982 at a Camorra summit in Forcella, at the time on the side of the {{nuova-famiglia|Nuova Famiglia}} against {{raffaele-cutolo|Cutolo}}.",
   dl('No footnote; several points are marked "citation needed" in the article.'), c='alleged'),
),
S('market', 'The franchise',
 P("By the 2000s his {{di-lauro-clan|clan}} imported cocaine and heroin and sold them through an army of dealers in {{scampia|Scampia}} and Secondigliano, giving local ringleaders some freedom in exchange for a monopoly and a steady cut. His couriers were called \"the Spaniards\" for their trips from Galicia. Investigators put the drug revenue at about €200 million a year, invested in flats in Naples, shops in France and the Netherlands, and fur and lingerie businesses. In 2002 he joined Italy's most-wanted list.",
   dl('The franchise model cites ref [2]; the rest has no footnote or is marked "citation needed".')),
),
S('feud', 'The split',
 P("In 2004 the \"secessionists\" under {{raffaele-amato|Raffaele Amato}} broke away, and the {{scampia-feud|Scampia feud}} killed more than 60 people in 2004–05. Public revulsion brought a crackdown: his son {{cosimo-di-lauro|Cosimo}} was arrested in January 2005, and Paolo himself on 16 September 2005 in a modest flat in Secondigliano. He was sentenced to 30 years for drug trafficking.",
   dl('Cites refs [2]–[7].'), c='judicial'),
),
])

save_bio('carlo-gambino', "The stowaway from Palermo who took Anastasia's family in 1957, dominated the Commission, and died at home.", [
S('origins', 'A stowaway',
 P("Carlo Gambino was born in Palermo on 24 August 1902 into a Mafia family from Passo di Rigano. On 23 December 1921 he landed at Norfolk, Virginia, as a stowaway, and joined his cousins, the Castellanos, in New York, working for their trucking firm. He joined Joe Masseria's group, and after Masseria's death became a soldier in Vincent Mangano's family. In 1932 he married his cousin Catherine Castellano, sister of {{paul-castellano|Paul Castellano}}. In 1937 he was convicted of tax evasion over a million-gallon distillery and served 22 months, the only time he was ever imprisoned.",
   gb('Cites refs [2]–[7].')),
),
S('rise', 'Anastasia\'s chair',
 P("In 1957 {{vito-genovese|Vito Genovese}} drew Gambino into a plot against {{frank-costello|Frank Costello}} and {{albert-anastasia|Albert Anastasia}}, Mangano's successor. Costello survived an {{shooting-costello|attempt}} on 2 May and retired. On 25 October Anastasia was {{murder-anastasia|shot dead}} in a Manhattan hotel barbershop, and Gambino took over the family, which took his name. He is thought to have attended the {{apalachin-meeting|Apalachin meeting}} that November and escaped the police. He and {{lucky-luciano|Luciano}} allegedly helped pay a drug dealer to implicate Genovese, who was jailed in 1959.",
   gb('Cites refs [24]–[45].'), c='alleged'),
),
S('commission', 'First among the bosses',
 P("With Genovese in prison, Gambino dominated the {{american-commission|Commission}}; his family had some 500 soldiers and more than 1,000 associates. In 1962 his son Thomas married Tommy Lucchese's daughter before more than 1,000 guests, and Gambino gained a share of Lucchese's rackets at Idlewild airport. When {{joseph-bonanno|Joseph Bonanno}} plotted in 1963 to kill him and other bosses, {{joseph-colombo|Joseph Colombo}} revealed the plot. Gambino gave the eulogy at Luciano's burial in Queens in 1962. Some suspected him of being behind the 1971 {{shooting-colombo|shooting of Colombo}} and the 1972 murder of Thomas Eboli; no one was charged with Eboli's murder.",
   gb('Cites refs [49]–[67].'), c='alleged'),
),
S('end', 'Death at home',
 P("Deportation proceedings begun in 1953 stalled on his heart condition; when the government moved to enforce the order in 1970, he had a massive heart attack, and an armoured-car hijacking charge that year never came to trial. He died at home in Massapequa on 15 October 1976, aged 74, a day after watching the Yankees win the pennant. He had chosen {{paul-castellano|Castellano}} as his successor over Aniello Dellacroce, a choice that split the family and led to {{murder-castellano|Castellano's murder}} in 1985.",
   gb('Cites refs [2], [7], [68]–[76].')),
),
])

save_bio('frank-costello', "The Calabrian \"Prime Minister of the Underworld\", who traded in slot machines and politicians and retired after he was shot.", [
S('youth', 'East Harlem',
 P("Francesco Castiglia was born on 26 January 1891 in Lauropoli, part of Cassano allo Ionio in Calabria, and in 1895 sailed with his mother and brother to join his father, a grocer in East Harlem. He joined a gang at 13, was jailed for assault and robbery in 1908, 1912 and 1917, and in 1914 married Loretta Geigerman, the daughter of German Jewish immigrants. Working for the Morello gang, he befriended {{lucky-luciano|Lucky Luciano}}; older members called him \"the dirty Calabrian\".",
   co('Cites refs [1]–[3]; much of this section has no footnote.')),
 P("In Prohibition he bootlegged with Luciano, backed by Arnold Rothstein, and with the Irish bosses of Hell's Kitchen; he became a US citizen in 1925. In 1931 Luciano made him consigliere of the family. He later claimed to have bootlegged with Joseph P. Kennedy, which the Kennedy family denied and which his biographer doubted.",
   co('Cites refs [4]–[21].')),
),
S('politics', 'Slot machines and Tammany Hall',
 P("He was one of the family's biggest earners: about 25,000 slot machines across New York, and, when Mayor La Guardia drove them out, a deal with Huey Long to put them in Louisiana for 10% of the take. He shared hotel rooms with Tammany Hall delegates at the 1932 Democratic convention and cultivated politicians including Mayor William O'Dwyer; the Tammany leader Carmine DeSapio admitted meeting him but said \"politics was never discussed\". When Luciano went to prison and {{vito-genovese|Genovese}} fled to Italy in 1937, Costello became acting boss, and refused to hand power back when Genovese returned.",
   co('Cites refs [22]–[34]; the slot machines and Louisiana have no footnote.')),
),
S('kefauver', 'The hands on television',
 P("At the Kefauver hearings of 1950–51 he would not let his face be filmed, so the cameras showed his hands, fidgeting, as he dodged questions before a national audience. He walked out claiming a sore throat and was jailed for contempt; a tax conviction followed in 1952, and he spent much of the decade in and out of prison. The press called him \"the Prime Minister of the Underworld\".",
   co('Cites refs [6], [35]–[38].'), c='judicial'),
 P("On 2 May 1957 {{shooting-costello|he was shot}} and wounded outside his apartment building by Vincent Gigante, on Genovese's orders. In court he said he could not recognise the gunman, and Gigante was acquitted. Costello retired, grew flowers for local shows, and still received visitors from the mob. He died in Manhattan on 18 February 1973.",
   co('Cites refs [6], [40], [41]; the retirement has no footnote.'), c='testimony'),
),
])

save_bio('vito-genovese', "Luciano's underboss who fled to Mussolini's Italy, worked for the US Army, came back to take the family, and ran it from a federal cell.", [
S('youth', 'From Tufino to the Masseria gang',
 P("Vito Genovese was born on 21 November 1897 in Risigliano, part of Tufino near Naples, left school after the fifth grade, and emigrated with his family to New York's Little Italy in 1913. He stole from pushcarts, collected for the illegal lottery, served a year for carrying a gun, and joined Joe Masseria's gang alongside {{lucky-luciano|Luciano}} and {{frank-costello|Costello}}. He allegedly shot Gaetano Reina in February 1930, starting the {{castellammarese-war|Castellammarese War}}, was reportedly among the gunmen who killed Masseria in 1931, and became Luciano's underboss.",
   ge('Cites refs [2]–[8], [13]–[18].'), c='alleged'),
 P("In March 1932 a man named Gerard Vernotico was found strangled; two weeks later Genovese married his widow, Anna. In 1934 he and five others allegedly killed Ferdinand Boccia over a card-game scam.",
   ge('Cites refs [6], [25]–[28].'), c='alleged'),
),
S('italy', 'Mussolini and the US Army',
 P("Acting boss after Luciano's conviction, he fled to Italy in January 1937 with $750,000, fearing prosecution for the Boccia murder, and settled at {{nola|Nola}}. He befriended Mussolini's son-in-law Galeazzo Ciano, gave nearly $4 million to the Fascist party and was made a commendatore. After the Allied landings he became an interpreter for the US military government in Naples, while running a black market with {{calogero-vizzini|Calogero Vizzini}}. In August 1944 a US Army investigator found he was wanted for the Boccia killing; Genovese offered him $250,000.",
   ge('Cites refs [4], [15], [31]–[43].')),
 P("Returned to New York in 1945, he faced trial for Boccia, but one witness was found shot dead by a New Jersey road and another died in protective custody. The case collapsed in June 1946.",
   ge('Cites refs [44]–[46].')),
),
S('boss', 'Taking the family',
 P("At the Havana Conference in 1946 Luciano told him there was no boss of bosses. In 1957 Vincent Gigante allegedly {{shooting-costello|shot Costello}} for him, Costello retired, and Genovese became boss; that October {{albert-anastasia|Albert Anastasia}} was {{murder-anastasia|killed}}, allegedly on the orders of Genovese and {{carlo-gambino|Carlo Gambino}}. He then called the national meeting at {{apalachin-meeting|Apalachin}}, which police broke up.",
   ge('Cites refs [47], [56]–[71].'), c='alleged'),
),
S('prison', 'A boss in Atlanta',
 P("In 1958 he invoked the Fifth Amendment 150 times before a Senate committee. On 4 April 1959 he was convicted of conspiracy to violate the narcotics laws and sentenced to 15 years; some experts have questioned the conviction. From the Atlanta penitentiary he tried to run his family. In 1962 he allegedly gave Joseph Valachi the \"kiss of death\", and Valachi later became a government witness. Genovese died of a heart attack at the federal prison medical centre in Springfield, Missouri, on 14 February 1969, aged 71.",
   ge('Cites refs [4], [16], [43], [72]–[88].'), c='judicial'),
),
])
