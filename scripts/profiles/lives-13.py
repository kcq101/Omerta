# Life stories, batch 13: 'Ndrangheta (Oppedisano, Condello, Giuseppe Piromalli 1921, Lea Garofalo, Luigi Mancuso).
import sys; sys.path.insert(0, '/home/user/omerta/scripts/profiles')
from _prof import *
src('wp-domenico-oppedisano', 'Domenico Oppedisano', 'Domenico_Oppedisano')
src('wp-pasquale-condello', 'Pasquale Condello', 'Pasquale_Condello')
src('wp-giuseppe-piromalli-1921', 'Giuseppe Piromalli (born 1921)', 'Giuseppe_Piromalli_(born_1921)')
src('wp-lea-garofalo', 'Lea Garofalo', 'Lea_Garofalo')
src('wp-luigi-mancuso', 'Luigi Mancuso', 'Luigi_Mancuso')
def op(n): return ev('wp-domenico-oppedisano', note=n)
def cd(n): return ev('wp-pasquale-condello', note=n)
def gp(n): return ev('wp-giuseppe-piromalli-1921', note=n)
def lea(n): return ev('wp-lea-garofalo', note=n)
def lm(n): return ev('wp-luigi-mancuso', note=n)

save_bio('domenico-oppedisano', "The elderly Rosarno fruit grower named capo crimine at Polsi in 2009, a compromise candidate whose election police recorded.", [
S('choice', 'A compromise at Polsi',
 P("Domenico Oppedisano was born in {{rosarno|Rosarno}} on 5 December 1930. Until 2008 police knew little about him: he drove a modest three-wheeled van through Rosarno, taking fruit from his orchard to market.",
   op('Birth has no footnote; the van cites refs [5], [6].')),
 P("In 2009 the post of capo crimine, the 'Ndrangheta's ceremonial head, was in dispute. {{giuseppe-pelle|Giuseppe Pelle}} wanted to succeed his ailing father, {{antonio-pelle|Antonio \"Gambazza\" Pelle}}, and keep the post in San Luca. {{vincenzo-pesce|Vincenzo Pesce}} of the {{pesce-ndrina|Pesce 'ndrina}} objected that this would upset the balance, and threatened to form a separate organisation with some 30 locali. Oppedisano got the post instead. He was named at a wedding in August 2009, between Pelle's daughter Elisa and a Barbaro of Platì, attended by about 2,000 people, and took office that September at a banquet at the sanctuary of {{polsi|Polsi}}. Police later said the real power behind him was Pesce.",
   op('Cites refs [1], [7], [8]; the Polsi banquet and Pelle\'s ambition have no footnote.'), c='alleged'),
),
S('wiretaps', 'Heard on the wiretaps',
 P("Police were listening. In one recording he spoke of 1,000 affiliates at the meeting; in another he urged consensus: \"For the love of God, when you make a proposal, you listen to the others to see what they think.\" Police called him \"the reference point for the entire organisation\", said to broker peace among the Calabrian factions and to share out public works in the north, Expo 2015 in Milan above all.",
   op('The quotes cite refs [2], [3]; the description of his role has no footnote.'), c='alleged'),
 P("In July 2010, aged 80, he was one of 304 people arrested in {{operation-crimine|Operation Crimine}}, the result of a two-year investigation. On 8 March 2012 a Reggio Calabria court gave him 10 years; prosecutor Nicola Gratteri had asked for 20. More than 90 others were jailed and 34 acquitted.",
   op('Cites refs [1], [4], [9].'), c='corroborated',
   note='Reported by the article; the judgment itself has not been consulted.'),
),
])

save_bio('pasquale-condello', "\"Il supremo\": the Reggio Calabria boss of two 'Ndrangheta wars, on the run for 18 years, called the Provenzano of Calabria.", [
S('first', 'The first war',
 P("Pasquale Condello was born in Reggio Calabria on 24 September 1950. He started out on the side of {{paolo-de-stefano|Paolo De Stefano}}, the undisputed boss of Reggio, who was best man at his wedding. He was probably involved in the January 1975 killing of {{antonio-macri|Antonio Macrì}} of Siderno, a historic boss who opposed kidnapping, drug trafficking and the creation of the Santa; according to a state witness, he was one of the killers. That killing opened the {{first-ndrangheta-war|first 'Ndrangheta war}}, which cost some 300 lives, {{domenico-tripodo|Domenico Tripodo}}'s among them, and made De Stefano master of Reggio.",
   cd('Cites refs [3]–[6]; the witness statement has no footnote. Birth has no footnote.'), c='alleged'),
),
S('second', 'The second war',
 P("In 1983 his sister Giuseppina married {{antonio-imerti|Antonio Imerti}}, head of a neighbouring 'ndrina at Villa San Giovanni. De Stefano saw the new alliance as a threat. In 1985 a failed attempt on Imerti was followed by the {{murder-paolo-de-stefano|murder of Paolo De Stefano}} on 13 October, and the {{second-ndrangheta-war|second 'Ndrangheta war}} split most of Reggio's 'ndrine into two camps: Condello-Imerti against De Stefano-Tegano. Six years of fighting left some 600 dead. Condello's brothers Paolo and Domenico were arrested in 1988 for De Stefano's killing, and Pasquale was charged too. When other bosses brokered peace in 1991, he joined the new provincial commission set up to prevent another war.",
   cd('Cites refs [3], [5], [7]–[11]; the wedding and the start of the war have no footnote.'), c='alleged'),
),
S('supreme', 'The supreme one',
 P("He was accused of running extortion and kickbacks on public works, including water purifiers worth hundreds of millions of euros, and of a central role in cocaine from Colombia. He was sentenced in absentia to four life terms plus 22 years, among them for the 1989 killing of Lodovico Ligato, a Christian Democrat and former head of the State Railways. Arrested in 1988, he jumped bail in 1990; arrested again with Imerti in March 1993, he was released and vanished once more. From 1990 he was on the most-wanted list.",
   cd('Cites refs [12]–[14]; the 1993 release and the cocaine role have no footnote.'), c='corroborated',
   note='The sentences are reported by the article; the judgments have not been consulted.'),
 P("Investigators said he never left Reggio. On 18 February 2008 more than 100 police surrounded a flat in Occhio di Pellaro, on the city's edge, and found him with his son-in-law and a nephew. He was armed but told his men to hold their fire, \"behaving like a true, old-style boss\". Police put his property and businesses in Rome and elsewhere at more than 54 million euros.",
   cd('Cites refs [1], [13].')),
),
])

save_bio('giuseppe-piromalli-1921', "\"Don Peppino\" of Gioia Tauro, who turned his family into an entrepreneurial clan around the port, and told a court he would vote for Berlusconi.", [
S('port', 'The port and the steelworks',
 P("Giuseppe \"Peppino\" Piromalli was born in {{gioia-tauro|Gioia Tauro}} on 1 March 1921 and led the {{piromalli-ndrina|Piromalli 'ndrina}}, the most powerful group in the Piana di Gioia Tauro, taking over from his elder brother {{girolamo-piromalli|Girolamo}}, who died in 1979. With Girolamo he moved the clan from its rural roots into public works, above all the building and running of the new container port. Several pentiti said that from the mid-1970s the Piromallis and the Nirtas of San Luca took turns as capo crimine.",
   gp('Cites refs [1], [3], [7]; birth has no footnote.')),
 P("In 1974, when the firms building the port extension and a steelworks offered a 3% kickback for peace, the three leading families, Macrì, Piromalli and De Stefano, refused: they wanted the subcontracts. More than half the steelworks subcontracts went to the Piromallis, who ruled the ground it was to stand on. The consortium made Gioacchino Piromalli an official associate, and afterwards reported no extortion or damage in an area that had seen 154 bomb attacks.",
   gp('Cites refs [8], [9].'), c='alleged'),
),
S('prison', '"We will vote for Berlusconi"',
 P("Accused of ordering killings of rivals, he went into hiding and was caught on 24 February 1984. He received eleven life terms, reduced to one on appeal, and in 1986 a conviction for mafia association. That year he joined the Radical Party, whose leader Marco Pannella campaigned for him against the 41-bis prison regime. During the 1994 election, candidates of Berlusconi's coalition visited him in jail and criticised the magistrates; Piromalli declared in open court: \"We will vote for Berlusconi.\"",
   gp('Cites refs [7], [10]–[13]; the capture and life terms have no footnote.'), c='corroborated',
   note='Sentences are reported by the article; the judgments have not been consulted.'),
 P("Ill with cancer, he was released to his family in 2003 and died in Gioia Tauro on 19 February 2005, aged 83. His nephew {{giuseppe-piromalli-junior|Giuseppe}} succeeded him. Under the Piromalli-Molè alliance the clan used the container hub to dominate drug trafficking and smuggling.",
   gp('Death cites ref [7]; the rest has no footnote.')),
),
])

save_bio('lea-garofalo', "A boss's sister who testified against her family and her partner, was murdered in Milan in 2009, and became a symbol of resistance to the 'Ndrangheta.", [
S('family', 'Born into it',
 P("Lea Garofalo was born on 24 April 1974. Her brother Floriano was an 'Ndrangheta boss in {{petilia-policastro|Petilia Policastro}}, and her partner Carlo Cosco was the father of her daughter, Denise. Floriano was arrested in Milan in 1996, acquitted, and shot dead in an ambush on 7 June 2005.",
   lea('Cites ref [5].')),
 P("In 2002 she became a justice collaborator. She told investigators about the feud between the Garofalo and Cosco families and the Cosco brothers' drug trafficking, and alleged that Giuseppe Cosco was responsible for her brother's murder and that Carlo was implicated. She and Denise entered witness protection in Campobasso.",
   lea('Cites refs [5], [6], [8].'), c='testimony'),
),
S('alone', 'Left alone',
 P("In 2006 her protection was revoked, reportedly because her testimony was judged of limited importance and she of doubtful reliability. She fought it in the administrative courts and was readmitted as a collaborator, but in April 2009 she left the programme. On 28 April she wrote to President Napolitano that she had lost her work and her social ties and had sold her home to pay legal costs. A week later, on 5 May, a man entered her Campobasso home on a pretext to kidnap and kill her; Denise's unexpected presence let her escape.",
   lea('Cites refs [7], [8].')),
),
S('murder', 'Milan, November 2009',
 P("On 20 November 2009 Carlo Cosco lured her to Milan, saying he wanted to talk about Denise's future. On 24 November, while Denise was away, he took her to an apartment where she was killed. Her body was burned over three days at San Fruttuoso in Monza; at first she was reported to have been dissolved in acid. One of the men involved later led investigators to the site, where her bones and more than 2,000 fragments were found.",
   lea('Cites refs [1], [2], [5], [9]; the lure has no footnote.')),
 P("Denise testified against her father. On 30 March 2012 six defendants were convicted of kidnapping, murder and destruction of a corpse and given life. On appeal in May 2013 four life sentences, Carlo and Vito Cosco's among them, were upheld; one was cut to 25 years and Giuseppe Cosco was acquitted. The Court of Cassation confirmed the appeal verdict on 18 December 2014.",
   lea('Cites refs [15], [17], [18]; the appeal details have no footnote.'), c='corroborated',
   note='Reported by the article; the judgments themselves have not been consulted.'),
),
S('memory', 'Remembered',
 P("Civil funerals were held in Milan's Piazza Beccaria on 19 October 2013. In 2018 President Mattarella awarded her the Gold Medal of Civil Merit for her \"extraordinary courage and the highest civic sense\". Parks, libraries and a bridge carry her name; RAI made a film, Lea, in 2015, and her story is told in the 2023 series The Good Mothers.",
   lea('Cites refs [4], [19], [24]–[29].')),
),
])

save_bio('luigi-mancuso', "The youngest of eleven Mancuso brothers, who led the Limbadi clan, spent nearly twenty years in prison and was arrested again in Rinascita-Scott.", [
S('family', 'The youngest brother',
 P("Luigi Mancuso was born on 16 March 1954, the youngest of the eleven children of Giuseppe \"Don Peppe\" Mancuso, founder of the {{mancuso-ndrina|Mancuso clan}} of {{limbadi|Limbadi}}. His brother Francesco led the clan at its height in the 1970s and 1980s, and was elected mayor of Limbadi in 1985 while a fugitive. Luigi took control in the early 1990s. The pentito {{franco-pino|Franco Pino}} said he attended a 1992 meeting of Cosa Nostra and 'Ndrangheta bosses planning a united front against the state.",
   lm('Cites refs [2], [3]; his birth and rise have no footnote.'), c='testimony'),
),
S('return', 'The return',
 P("Arrested in the Tirreno operation in June 1993, he received 30 years and was held under 41-bis from 1998 to 2010. Released in July 2012, at a time of feuds in the Vibo Valentia area, he took back the leadership and was often called a capo crimine. He is accused of extortion, public contracts across Italy, drugs, oil deals, laundering through companies and shares, and fraud against the European Union, and of ties to deviant Freemasonry, business and politics. On 19 December 2019 he was among 334 people arrested in {{rinascita-scott|Rinascita-Scott}}, built on the statements of pentiti such as Andrea Mantella.",
   lm('Cites refs [4]–[10]; the 1993 sentence has no footnote.'), c='alleged'),
),
])
