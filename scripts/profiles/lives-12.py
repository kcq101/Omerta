# Life stories, batch 12: Camorra (Zaza, Galasso, Setola, Iovine, Contini).
import sys; sys.path.insert(0, '/home/user/omerta/scripts/profiles')
from _prof import *
src('wp-michele-zaza', 'Michele Zaza', 'Michele_Zaza')
src('wp-pasquale-galasso', 'Pasquale Galasso', 'Pasquale_Galasso')
src('wp-giuseppe-setola', 'Giuseppe Setola', 'Giuseppe_Setola')
src('wp-antonio-iovine', 'Antonio Iovine', 'Antonio_Iovine')
src('wp-edoardo-contini', 'Edoardo Contini', 'Edoardo_Contini')
def zz(n): return ev('wp-michele-zaza', note=n)
def ga(n): return ev('wp-pasquale-galasso', note=n)
def se(n): return ev('wp-giuseppe-setola', note=n)
def io(n): return ev('wp-antonio-iovine', note=n)
def co(n): return ev('wp-edoardo-contini', note=n)

save_bio('michele-zaza', "\"'O Pazzo\", the madman: the fisherman's son who became \"King of the blondes\" of Naples' cigarette smuggling, sworn into Cosa Nostra.", [
S('youth', 'A fisherman\'s son',
 P("Michele Zaza was born on Procida, the smallest of the three islands in the Gulf of Naples, on 10 April 1945, the son of a fisherman, and grew up in Portici. The second of three brothers, he had a troubled youth of burglary, fights and an attempted murder, and was first arrested in 1961 after a street fight. He was called \"'o Pazzo\", the madman, for his outspoken and implausible public statements.",
   zz('Birth and nickname have no footnote; the youth cites refs [1]–[3].')),
),
S('blondes', 'King of the blondes',
 P("In the 1960s he led a cigarette-smuggling group working through the port of Naples, and with his {{mazzarella-clan|Mazzarella}} relatives controlled the coast from San Giovanni a Teduccio to Santa Lucia. When the free port of Tangiers closed in 1961 the trade moved to the Yugoslav and Albanian coasts, and Naples became its Mediterranean hub: mother ships waited behind Capri and speedboats ran the cargo ashore at night, 20 to 40 boats a day in the early 1970s. Zaza, \"the King of the blondes\", ran it with his brother Salvatore. He compared himself to Fiat's Gianni Agnelli, saying that Naples' contraband economy fed some 700,000 people, and later admitted handling 50,000 cases of Marlboro a month.",
   zz('Cites refs [1], [5]–[9], [12]; the Tangiers closure has no footnote.')),
 P("To keep a share of the trade, Cosa Nostra swore Neapolitans into its ranks. Zaza, {{lorenzo-nuvoletta|Lorenzo Nuvoletta}} and {{antonio-bardellino|Antonio Bardellino}} were initiated in 1975 to seal a cigarette pact, and were represented on the {{commission|Commission}} by {{michele-greco|Michele Greco}}. A 1974 meeting at Nuvoletta's stronghold in {{marano-di-napoli|Marano}} divided the shipments; a second, in 1979, ended the deal, partly because Zaza had become hard to control. According to {{tommaso-buscetta|Buscetta}}, {{stefano-bontade|Bontade}} complained that Zaza used \"every trick in the book\" to sell his own cigarettes instead of the Palermo families'.",
   zz('Cites refs [2], [4], [7], [10], [11]; the Marano meetings have no footnote.'), c='testimony'),
),
S('war', 'Against Cutolo',
 P("By the late 1970s {{raffaele-cutolo|Raffaele Cutolo}}'s {{nco|NCO}} dominated, and it imposed a tax on smuggled cigarettes. Zaza reportedly paid Cutolo $400,000 to keep working, and more than 4 billion lire in the tax's first months. In 1978 he formed an \"honourable brotherhood\" against Cutolo, and in 1979 he joined the Nuvolettas and Bardellino in the {{nuova-famiglia|Nuova Famiglia}}. The war of 1980–83 killed several hundred people and weakened the NCO.",
   zz('Cites refs [13], [14]; the brotherhood and the founding of the Nuova Famiglia have no footnote.'), c='alleged'),
),
S('heroin', 'Heroin and the Riviera',
 P("He moved into heroin and into real estate, building and restaurants. He was linked to the Pizza Connection network and to a 1982 Paris meeting about 600 kg of cocaine, allegedly set up a heroin refinery in Rouen with {{cuntrera-caruana-clan|Cuntrera-Caruana}} contacts, and was said to have imported 93 kg of heroin to his Beverly Hills mansion with {{antonio-salamone|Antonio Salamone}}, a shipment the DEA never found. Arrested in Rome on 11 December 1982, he was put under house arrest for his heart, fled to Paris in December 1983 and was arrested there on 16 April 1984.",
   zz('Cites refs [4], [15]–[17]; the house arrest and escape have no footnote.'), c='alleged'),
 P("He settled on the French Riviera, beyond the reach of Italian asset seizures. He was arrested in Nice in March 1989 after police found a lorry with 500,000 packets of contraband cigarettes; in 1990 associates nearly bought the casino at Menton. A French court gave him three years for smuggling in July 1991. Arrested again at Villeneuve-Loubet on 12 May 1993, he was extradited to Italy in March 1994 and died of a heart attack in a Rome hospital on 18 July 1994. His nephew {{ciro-mazzarella|Ciro Mazzarella}} took over, and the clan became the Mazzarella clan. Newspapers put his fortune at 700 billion lire.",
   zz('Cites refs [1], [2], [19]–[25].')),
),
])

save_bio('pasquale-galasso', "A medical student from a wealthy family who became a Camorra boss, then the witness who showed how clans and politicians shared out elections and contracts.", [
S('start', 'From medicine to the Camorra',
 P("Pasquale Galasso was born in Poggiomarino, near Naples, on 17 May 1955, to a wealthy family, and studied medicine. He entered crime, the article says, after killing two camorristi who tried to kidnap his brother or demand protection money. In Poggioreale prison he met many camorristi, {{raffaele-cutolo|Raffaele Cutolo}} among them.",
   ga('No footnotes in this part of the article.')),
 P("In the early 1980s he joined the {{nuova-famiglia|Nuova Famiglia}} under {{carmine-alfieri|Carmine Alfieri}}, and was central to the car bombing that killed {{vincenzo-casillo|Vincenzo Casillo}}, a collaborator of Cutolo, which is seen as the start of the {{nco|NCO}}'s decline. He lost a brother in that war.",
   ga('No footnote.'), c='alleged'),
),
S('pentito', 'The tongue between them',
 P("Arrested in 1992, he became a state's witness that August, confessed to more than twenty murders and showed where the victims were buried. He implicated senior Christian Democrats, including the former Interior Minister Antonio Gava. In his account, every clan had a \"prime political sponsor\", and politicians and bosses decided elections, public contracts and building sites together. He described pressing a Poggiomarino councillor to ally with Gava, and acting as the go-between who kept two local rivals together: \"I was the tongue convincing the one\".",
   ga('Cites refs [2]–[6]; his arrest date and the Gava episode itself have no footnote.'), c='testimony',
   note='These are a witness\'s statements; this page does not record their outcome in court.'),
 P("The historian Tom Behan judged his revelations \"probably more important for understanding the Camorra\" than Buscetta's were for the Mafia, because Galasso had been at the centre of events until his arrest, whereas {{tommaso-buscetta|Buscetta}} had lived abroad for years. His villa in Scafati now houses a Guardia di Finanza barracks.",
   ga('Behan cites ref [2]; the villa has no footnote.')),
),
])

save_bio('giuseppe-setola', "The Casalesi gunman behind the 2008 killing campaign and the Castel Volturno massacre, who escaped through a sewer and was caught two days later.", [
S('escape', 'An eye infection',
 P("Giuseppe Setola was born on 5 November 1970 and rose to boss in the {{casalesi|Casalesi}} clan of Caserta. Already given a life sentence for murder, he was moved to house arrest in spring 2008 on a doctor's certificate for an eye infection, and went underground almost at once. Prosecutors later opened an inquiry into how the escape was arranged.",
   se('Cites refs [9], [10], [14]; the certificate has no footnote.')),
),
S('2008', 'Eighteen murders',
 P("Between May and December 2008, authorities said, he led a Casalesi killing squad that carried out or ordered 18 murders, of rivals and of businessmen who refused to pay protection. In May he and Gianluca Bidognetti were said to have dressed as anti-mafia police to lure out relatives of a woman cooperating with investigators. After the book Gomorrah appeared, authorities said the clan asked Setola to kill its author, Roberto Saviano; the attack never happened, though he was said to have bought a detonator and explosives.",
   se('Cites refs [7]–[13]; the May attack has no footnote.'), c='alleged'),
 P("On 18 September 2008 gunmen fired more than 100 shots at West African immigrants in {{castel-volturno-massacre|Castel Volturno}}, killing six. Riots followed and 500 soldiers were deployed; the Interior Minister, Roberto Maroni, said the Casalesi had \"declared war on the Italian state\". A member of the squad, Oreste Spagnuolo, began helping police in October.",
   se('Cites refs [4], [5], [7], [10].')),
),
S('sewer', 'Through the sewer',
 P("In January 2009 he wrote to a newspaper denying everything and claiming to be blind in one eye; police disputed it. On 12 January about 50 carabinieri surrounded his house in Trentola-Ducenta. He escaped through a trapdoor and crawled about a mile through the sewers, came up outside a dairy and took a woman's car. Two days later, on 14 January, he was arrested after a rooftop chase in Mignano Monte Lungo, where he had gone to have his wrist treated. He was held under the 41-bis regime.",
   se('Cites refs [1], [5], [7], [9], [12]; the raid numbers and 41-bis have no footnote.')),
 P("In April 2011 the court of Santa Maria Capua Vetere sentenced him and three others to life for the Castel Volturno massacre, finding aggravating circumstances of racial hatred and terrorist purpose.",
   se('The verdict has no footnote; the aggravating circumstances cite refs [15], [16].'), c='corroborated',
   note='Reported by the article; the judgment itself has not been consulted.'),
),
])

save_bio('antonio-iovine', "\"'O ninno\", the baby-faced Casalesi boss called the Camorra's minister of garbage, who turned state's witness in 2014.", [
S('rise', 'The baby',
 P("Antonio Iovine was born in {{san-cipriano-d-aversa|San Cipriano d'Aversa}} on 20 September 1964 and became one of the bosses of the {{casalesi|Casalesi}} clan of {{casal-di-principe|Casal di Principe}}. He was called \"'o ninno\", the baby, because of his baby face when he was made a capo very young. He was close to {{francesco-schiavone|Francesco \"Sandokan\" Schiavone}}, whose son was engaged to Iovine's daughter.",
   io('Birth has no footnote; the nickname and family tie cite refs [1], [3].')),
),
S('business', 'Minister of garbage',
 P("He was called the Camorra's \"minister of garbage\": in Campania the Camorra controls the whole waste cycle, dumps and transport firms included, worth an estimated $880 million a year according to anti-mafia prosecutors. Investigators saw him as the clan's business mind, moving drug and extortion money into the legal economy, especially cement, and as the man behind its expansion beyond Campania.",
   io('Cites refs [1], [4], [6].'), c='alleged'),
 P("A fugitive on the national most-wanted list from 1996, he received a life sentence in absentia in June 2008 at the end of the ten-year {{spartacus-verdict|Spartacus trial}} of 36 Casalesi. While at large he and {{michele-zagaria|Michele Zagaria}} were considered the clan's leaders. Investigators suspected that the clan's grip on local government helped him stay free.",
   io('Cites refs [5], [7], [8]; the most-wanted listing has no footnote.'), c='corroborated',
   note='Reported by the article; the Spartacus judgment itself has not been consulted.'),
),
S('end', 'Arrest and cooperation',
 P("He was arrested on 17 November 2010 in a small villa in Casal di Principe, unarmed; after a first try at escaping over a terrace he gave up. Roberto Saviano, under police escort since 2006, said he had been waiting for that day for 14 years. On 22 May 2014, after three years in the harsh 41-bis regime, Iovine began cooperating with prosecutors, an event Saviano said \"will change the course of history in our country\".",
   io('Cites refs [6], [10]–[13].')),
),
])

save_bio('edoardo-contini', "\"Angel Face\": co-founder of the Secondigliano Alliance, who ran his clan from hiding for seven years by handwritten notes.", [
S('rise', 'Angel Face',
 P("Edoardo Contini was born in the Vasto quarter of Naples on 6 July 1955; his family soon moved to Amicizia, which became his clan's base. He was called \"Faccia d'Angelo\", Angel Face, and \"'o Romano\" for his business ties in Rome. A small-time robber, he rose by marrying Maria Aieta, sister of the boss {{francesco-mallardo|Francesco Mallardo}}.",
   co('No footnotes in this part of the article.')),
 P("In the mid-1980s he, Mallardo and {{gennaro-licciardi|Gennaro Licciardi}} founded the {{secondigliano-alliance|Secondigliano Alliance}} to control drugs and extortion in the Naples suburbs. He is credited with turning the Camorra into a major drug-trade force, and with inventing the \"string of houses\" racket in Vasto and code words such as \"slip\" and \"bra\". The Interior Minister Giuliano Amato called him \"perhaps the most dangerous boss in Naples\".",
   co('Cites refs [1]–[5]; the founding has no footnote.'), c='alleged'),
),
S('hiding', 'Seven years of pizzini',
 P("Arrested at Cortina d'Ampezzo on New Year's Eve 1994, he was convicted in 1996 of criminal association, was released in 2000 when his custody expired before the trial ended, and went into hiding. He is believed to have spent time in northern Europe while running the clan's drugs, extortion, prostitution, loan-sharking and illegal-immigration business; money was laundered through Naples jewellers and a Venice casino. In 2005 he was sentenced in absentia to 20 years.",
   co('Cites refs [6]–[10]; the 1994 arrest and the 2005 sentence have no footnote.'), c='corroborated',
   note='Reported by the article; the judgments have not been consulted.'),
 P("He avoided phones and the internet and gave orders by handwritten pizzini, saw his wife only at Christmas, and had clean underwear delivered daily. Police bugs finally caught him talking about his low-fat diet and his food deliveries. On 14 December 2007 police burst into his flat on the outskirts of Naples while he was dining with neighbours; after a failed dash for the balcony he surrendered and called the officers \"brave\". The pizzini found there led to more arrests.",
   co('Cites refs [1], [4], [9]; the bugging has no footnote.')),
),
])
