# Clan profiles, batch 3: Piromalli, De Stefano, Pesce 'ndrine.
import sys; sys.path.insert(0, '/home/user/omerta/scripts/profiles')
from _prof import *
src('wp-piromalli', "Piromalli 'ndrina", 'Piromalli_%27ndrina')
src('wp-de-stefano', "De Stefano 'ndrina", 'De_Stefano_%27ndrina')
src('wp-pesce', "Pesce 'ndrina", 'Pesce_%27ndrina')
def pi(n): return ev('wp-piromalli', note=n)
def ds_(n): return ev('wp-de-stefano', note=n)
def pe(n): return ev('wp-pesce', note=n)

save_profile('piromalli-ndrina', "The clan of Gioia Tauro, which turned a steelworks that was never built and the Mediterranean's biggest container terminal into a business.", [
S('who', 'Gioia Tauro',
 P("The Piromalli are one of the most powerful 'ndrine, based in {{gioia-tauro|Gioia Tauro}} on Calabria's Tyrrhenian coast and allied with the related Molè family; together they are often called the Piromalli–Molè clan, with more than 200 members. The clan rose under the brothers {{girolamo-piromalli|Girolamo \"Mommo\"}} and {{giuseppe-piromalli-1921|Giuseppe \"Peppe\" Piromalli}}. From the early 1960s to the mid-1970s Mommo sat in a triumvirate with {{antonio-macri|Antonio Macrì}} of Siderno and {{domenico-tripodo|Domenico Tripodo}} of Reggio Calabria whose advice the other clans followed without argument. According to several pentiti, the Piromalli and the Nirta of San Luca later took turns holding the post of capo crimine. Relatives of the clan long sat on Gioia Tauro's town council.",
   pi('Cites refs [1]–[9].')),
),
S('money', 'The steelworks and the port',
 P("The Piromalli turned a rural gang into a business that controlled public works on the Gioia Tauro plain. Their chance came with the steelworks complex and port promised to Calabria after the 1970 Reggio revolt. In 1974, when builders offered the clans a three per cent kickback, the Macrì, Piromalli and {{de-stefano-ndrina|De Stefano}} families refused and demanded the subcontracts instead. Of subcontracts worth US$3.8 billion, the 'Ndrangheta directly managed 70 per cent and took 8 per cent of the rest, and more than half went to the Piromalli. The consortium building the port took Gioacchino Piromalli in as an associate and had him host the foundation-stone ceremony, which Giulio Andreotti attended; the firm then suffered no extortion in an area that had seen 154 bomb attacks the year before. The steelworks was never built.",
   pi('Cites refs [2], [13]–[18].')),
 P("The port was. Its container terminal, opened in the mid-1990s with state money, became the largest in the Mediterranean. The clan made the terminal companies pay US$1.50 for every container transhipped, about half their net profit, and use firms and workers the clan chose. In 2008 the parliamentary Antimafia Commission concluded that the 'Ndrangheta \"controls or influences a large part of the economic activity around the port\". Gioia Tauro became a major hub for cocaine, and a 2025 investigation found that the Pesce and Piromalli were paid for moving it in cocaine rather than cash.",
   pi('Cites refs [2], [20]–[26]; the terminal\'s size has no footnote.')),
 P("The clan also lives off the land. From the 1980s the 'Ndrangheta claimed EU subsidies for oranges that did not exist, \"paper oranges\", and many groves on the plain are now under its control. The Piromalli took over the Milan fruit and vegetable market and exported counterfeit extra-virgin olive oil to the United States.",
   pi('Cites refs [2], [33]–[35].')),
),
S('war', 'War and politics',
 P("Business conflicts with the De Stefano clan fed the {{first-ndrangheta-war|First 'Ndrangheta War}}, which killed 233 people. In November 1977 a squad led by Peppe Piromalli killed {{giorgio-de-stefano-1977|Giorgio De Stefano}}, and the Piromalli came out on top. Peppe was captured in 1984; his nephew {{giuseppe-piromalli-junior|Pino Piromalli}} succeeded him and was said to direct the clan even from a high-security cell. In the 2008 election campaign the clan reportedly planned to deliver votes to Berlusconi's coalition, including 50,000 blank ballots from Italians in Latin America, in exchange for easing Pino's prison conditions. Gioia Tauro's council was dissolved for mafia infiltration that April. In 2025 the \"Res Tauro\" operation arrested Pino and 25 others.",
   pi('Cites refs [2], [11], [12], [19], [29], [40]; Pino\'s succession has no footnote. The vote plan is an allegation.'), c='alleged'),
),
])

save_profile('de-stefano-ndrina', "The Archi clan of Reggio Calabria: two wars, a neo-fascist coup and masonic lodges.", [
S('who', 'From nobodies to masters of Reggio',
 P("The De Stefano, or De Stefano–Tegano, family comes from the Archi quarter of {{reggio-calabria|Reggio Calabria}}. The brothers {{paolo-de-stefano|Paolo}}, Giovanni, {{giorgio-de-stefano-1977|Giorgio}} and {{orazio-de-stefano|Orazio}} began in the clan of {{domenico-tripodo|Domenico Tripodo}}, Reggio's traditional boss, who had grown rich on tobacco smuggling. The pentito Giacomo Lauro called them nobodies before 1970, small-time fraudsters and cigarette dealers. Within two years of the {{first-ndrangheta-war|First 'Ndrangheta War}} they were the new leaders of the city. The family's reach now extends to Lombardy, Tuscany, Emilia-Romagna and Liguria.",
   ds_('Cites refs [1]–[5].')),
),
S('santa', 'The Santa and the lodges',
 P("Tripodo and {{antonio-macri|Antonio Macrì}} opposed La Santa, a secret society formed in the early 1970s among top bosses who wanted public works and drug trafficking, which the old code forbade. Through masonic lodges its members met officials, judges and politicians who controlled public contracts. Paolo De Stefano joined it, and with the Piromalli and Mammoliti the De Stefano took a monopoly on construction in northern Reggio. In November 1974 Tripodo's men attacked the brothers at the Roof Garden bar, killing Giovanni. Tripodo was later killed in a Naples prison with the help of {{raffaele-cutolo|Raffaele Cutolo}}, the De Stefanos' partner in drugs.",
   ds_('Cites refs [6]–[12].')),
),
S('politics', 'Politics',
 P("The family was tied to the political right, from the neo-fascist MSI to extra-parliamentary groups. It backed the 1970 Reggio revolt and Junio Valerio Borghese's planned coup, which collapsed in December 1970. A lawyer cousin, Giorgio De Stefano, sat on the city council for the Christian Democrats for years. Investigators later alleged that this Giorgio belonged to a secret \"super cupola\" that for over a decade influenced political appointments and elections in Calabria.",
   ds_('Cites refs [12]–[15], [35], [36]. The super cupola is an investigative allegation.'), c='alleged'),
),
S('wars', 'Meat, contracts and the second war',
 P("After Giorgio's murder in 1977, Paolo led the clan. In the 1980s it controlled almost all of Reggio's wholesale meat market by forcing butchers and supermarkets to buy from its firms. When the Condello brothers, its own lieutenants, became related by marriage to {{antonio-imerti|Antonio Imerti}} of Villa San Giovanni, Paolo saw a threat. A failed attempt on Imerti led to Paolo's {{murder-paolo-de-stefano|murder}} on 13 October 1985 and to the {{second-ndrangheta-war|Second 'Ndrangheta War}}. Orazio married a niece of {{giovanni-tegano|Giovanni Tegano}} weeks later, sealing the De Stefano–Tegano alliance. The six-year war cost 621 lives and ended in a \"pax mafiosa\" that shared out Reggio's extortion rackets.",
   ds_('Cites refs [18]–[27].')),
 P("A prosecutor described the family as a criminal multinational with joint ventures involving Cutolo and Cosa Nostra's {{benedetto-santapaola|Nitto Santapaola}}. Orazio was arrested in 2004, Paolo's son {{giuseppe-de-stefano|Giuseppe}} in 2008, and Giovanni Tegano in 2010.",
   ds_('Cites refs [6], [29], [30], [37].')),
),
])

save_profile('pesce-ndrina', "Rosarno's clan: the port, the plain, coded song requests, and a daughter who testified.", [
S('who', 'Rosarno',
 P("The Pesce 'ndrina was founded in the 1950s in {{rosarno|Rosarno}}, on the Gioia Tauro plain, and is allied with the Piromalli, Bellocco and Mancuso. Its historical boss, {{giuseppe-pesce-1923|Giuseppe Pesce}} (1923–1992), turned a rural gang that served large landowners into a business and raised its standing by mediating disputes rather than fighting. The clan is said to control almost all commerce on the plain, and in 2009 claimed about 500 affiliates.",
   pe('Cites refs [7], [8]; control of commerce has no footnote.')),
),
S('money', 'The port and the drugs',
 P("With the Bellocco and the Piromalli–Molè, the Pesce controlled the contracts to build the container terminal at Gioia Tauro, and afterwards the hiring of dock workers and relations with unions and local institutions, collecting a \"security tax\" of US$1.50 a container. In 2006, 54 members of the Bellocco–Pesce network were arrested for supplying Milan, Como and Naples with cocaine from Colombia, Brazil, Spain and the Netherlands, heroin from the Balkans and ecstasy from the Netherlands.",
   pe('Cites refs [1], [2], [11], [12].')),
 P("When police seized the clan's assets in April 2011 they listed around 190 million euros: 40 businesses in transport, farming and trade, 44 flats, four villas, 60 plots of land, 164 cars and two football clubs.",
   pe('Cites ref [15].')),
),
S('power', 'Power inside the organisation',
 P("In 2009 the Pesce helped make {{domenico-oppedisano|Domenico Oppedisano}} capo crimine. When {{giuseppe-pelle|Giuseppe Pelle}} sought the post, Vincenzo Pesce reportedly threatened to break away with about 30 locali. From prison, {{salvatore-pesce|Salvatore Pesce}} allegedly sent coded messages through song requests on a local radio station, Radio Olimpia.",
   pe('Cites refs [4]–[6], [10].'), c='alleged'),
),
S('women', 'The daughter who spoke',
 P("{{giuseppina-pesce|Giuseppina Pesce}}, Salvatore's daughter, became a state witness and entered protection with her children. Her testimony was central to the 2010 All Inside operation and the trial that followed, in which eleven members were convicted in 2011 and Vincenzo and {{francesco-pesce|Francesco Pesce}} received 20 years each. Her story is told in the 2023 series The Good Mothers.",
   pe('Cites refs [4], [10], [13]–[17].'), c='judicial'),
),
])
