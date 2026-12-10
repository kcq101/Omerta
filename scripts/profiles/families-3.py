# Sicilian family profiles, batch 3: Brancaccio, San Lorenzo, Partanna-Mondello.
import sys; sys.path.insert(0, '/home/user/omerta/scripts/profiles')
from _prof import *
def gv(n): return ev('wp-graviano', note=n)
def lp(n): return ev('wp-lo-piccolo', note=n)
def rc(n): return ev('wp-riccobono', note=n)

save_profile('brancaccio-family', "The Gravianos' quarter: the 1993 bombs, the murder of a parish priest, and a sister who played the stock market.", [
S('who', 'The Graviano brothers',
 P("In {{brancaccio|Brancaccio}}, a working-class district on Palermo's eastern edge, the Graviano siblings took over the Brancaccio–Ciaculli mandamento and its seat on the Commission from the imprisoned {{giuseppe-lucchese|Giuseppe Lucchese}}. The eldest, Benedetto, ran operations in Brancaccio; {{giuseppe-graviano|Giuseppe}} had been part of a death squad that killed relatives of the pentito {{salvatore-contorno|Salvatore Contorno}}.",
   gv('Cites refs [1], [3], [15]. Family history is drawn from the article on Giuseppe Graviano.')),
),
S('bombs', 'The bombs of 1993',
 P("After Riina's arrest in January 1993, Giuseppe Graviano was among the bosses who met, often on an estate near Bagheria, and agreed on a strategy to put pressure on the state. The {{bombings-1993|bombings}} that followed in Florence, Milan and Rome killed 10 people, injured 93 and damaged the Uffizi. Giuseppe and {{filippo-graviano|Filippo}} each received life for them.",
   gv('Cites refs [1], [4].'), c='judicial'),
),
S('puglisi', '"I\'ve been expecting you"',
 P("Father {{pino-puglisi|Pino Puglisi}} was the parish priest of San Gaetano in Brancaccio. The brothers ordered his murder, and on 15 September 1993 he was {{murder-puglisi|shot dead}}. The gunman, {{salvatore-grigoli|Salvatore Grigoli}}, later confessed and reported the priest's last words as his killers approached: \"I've been expecting you.\" Filippo and Giuseppe were {{arrest-graviano|arrested in Milan}} in January 1994 and received life for the bombings and the Puglisi murder.",
   gv('Cites refs [5]–[9].'), c='judicial'),
),
S('money', 'The regent and her portfolio',
 P("With the brothers in prison, their sister Nunzia, \"picciridda\", took over. Prosecutors described her as capable of managing a vast fortune; she reportedly followed the Milan stock exchange, invested much of the family's money in Italian blue-chip companies and laundered some abroad through a consultancy in Luxembourg. She may have been the first woman to act as regent of a leading Mafia family, and was arrested in Nice in 1999. Both brothers fathered children while in prison, and investigators believe sperm was smuggled out by courier. Later, Bernardo Provenzano reinstated the Gravianos in Brancaccio when the Santa Maria di Gesù family tried to take the area.",
   gv('Cites refs [10]–[14].')),
 P("Two pentiti, {{antonino-giuffre|Antonino Giuffrè}} and {{gaspare-spatuzza|Gaspare Spatuzza}}, alleged that the Gravianos were the go-betweens in a pact between Cosa Nostra and Silvio Berlusconi's new Forza Italia in 1993–94, with Marcello Dell'Utri as intermediary. Dell'Utri called the allegations nonsense, and Filippo Graviano denied ever having met him.",
   gv('Cites refs [16]–[23]. Unproven allegations; denied by those named.'), c='alleged'),
),
])

save_profile('san-lorenzo-family', "The Lo Piccolos' north Palermo: pizzo, the return of the Inzerillos, and a Mafia 'Ten Commandments'.", [
S('who', 'The Baron',
 P("{{salvatore-lo-piccolo|Salvatore Lo Piccolo}}, \"the Baron\", began as the driver of {{rosario-riccobono|Rosario Riccobono}}, then went over to the Corleonesi. He became capomandamento of San Lorenzo in 1993, replacing the imprisoned {{salvatore-biondino|Salvatore Biondino}}, and ran it from hiding; he had been a fugitive since 1983. After {{arrest-provenzano|Provenzano's arrest}} in 2006, notes found at the hideout named him and {{antonio-rotolo|Antonio Rotolo}} as Provenzano's joint deputies in Palermo. The anti-mafia directorate said he and his son {{sandro-lo-piccolo|Sandro}} controlled most of urban Palermo, from San Lorenzo to the coast towards Cefalù and parts of the province of Messina.",
   lp('Cites refs [3], [4], [6], [7], [11]. Family history is drawn from the article on Lo Piccolo.')),
),
S('money', 'How it made money',
 P("Lo Piccolo's income reportedly came from drug trafficking, skimming from public contracts and the extortion of businesses, and he invested heavily in property. Residents of the ZEN housing estate were said to pay him to keep the stairwells lit. His protection racket was organised by {{francesco-franzese|Francesco Franzese}}. He generally preferred arbitration to violence and backed Provenzano's policy of not attacking the state.",
   lp('Cites refs [1], [8], [13], [14].')),
),
S('inzerillo', 'The Inzerillos come home',
 P("The most serious dispute concerned the {{passo-di-rigano|Inzerillo family}}, exiled to the United States after the 1980s. Lo Piccolo reportedly let them return; Rotolo, who had strangled Santo Inzerillo, feared revenge and was said to have sentenced the Lo Piccolos to death and bought barrels of acid. Rotolo's arrest in June 2006 prevented a full war, but killings followed, and Lo Piccolo was allegedly behind the 2007 murder of a Rotolo ally.",
   lp('Cites refs [1], [5], [15]–[18].'), c='alleged'),
),
S('arrest', 'The Ten Commandments',
 P("On 5 November 2007 Salvatore and Sandro Lo Piccolo were {{arrest-lo-piccolo|arrested}} at a villa between Cinisi and Terrasini. As he was handcuffed Sandro cried out \"I love you dad!\". In the hideout police found a code of conduct, the \"Ten Commandments\": no frequenting bars, no coveting friends' wives, respect for one's own wife, no friendship with police, no lateness, no stealing from fellow members. Lo Piccolo looked nothing like his police photofit. In 2008 another son, Calogero, was arrested in Operation Addio Pizzo.",
   lp('Cites refs [19]–[26].')),
),
])

save_profile('partanna-mondello-family', "Riccobono's family: heroin to America, a switch of sides, and a dinner at which the guests were strangled.", [
S('who', 'Rosario Riccobono',
 P("{{rosario-riccobono|Rosario Riccobono}} (1929–1982) grew up in Partanna-Mondello, on Palermo's northern coast, and led its family from 1968, after an attempt on the life of the previous leader. In 1952 he was a security guard at a textile factory whose owner was surprised to find who his guard was, and in the 1960s he held the same post at a cold-storage company. In 1974 he joined the {{commission|Commission}}, where he became one of the most influential members of the 1970s. His neighbour {{gaspare-mutolo|Gaspare Mutolo}} became his right-hand man.",
   rc('Cites refs [1]–[6]. Family history is drawn from the article on Riccobono.')),
),
S('money', 'Heroin',
 P("Riccobono was known as Cosa Nostra's leading figure in drug trafficking. He was suspected of moving heroin from Turkey through Sicily to the United States, with Mutolo organising large shipments, and in the early 1980s he negotiated 500-kilogram shipments from Thailand with {{benedetto-santapaola|Nitto Santapaola}}.",
   rc('Cites refs [1], [7].')),
),
S('end', 'The dinner',
 P("Riccobono had been aligned with Bontade, Inzerillo and Badalamenti. When the {{second-mafia-war|Second Mafia War}} began in 1981 he changed sides and lured friends of Bontade and Inzerillo to their deaths for Riina. Riina never trusted him; his was a family the Corleonesi had not infiltrated. In late November 1982 Riccobono and eight of his men went to dinner at {{michele-greco|Michele Greco}}'s estate and were {{riccobono-massacre|strangled one by one}} by their table companions. Within days his brother and other associates were dead. His body has never been found. His former driver, {{salvatore-lo-piccolo|Salvatore Lo Piccolo}}, survived and rose to power two decades later.",
   rc('Cites refs [8]–[15].')),
),
])
