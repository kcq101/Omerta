# Clan profiles, batch 6: Mazzarella, Giuliano, Nirta-Strangio, Pelle-Vottari.
import sys; sys.path.insert(0, '/home/user/omerta/scripts/profiles')
from _prof import *
src('wp-mazzarella', 'Mazzarella clan', 'Mazzarella_clan')
src('wp-giuliano-clan', 'Giuliano clan', 'Giuliano_clan')
src('wp-san-luca-feud', 'San Luca feud', 'San_Luca_feud')
def mz(n): return ev('wp-mazzarella', note=n)
def gi(n): return ev('wp-giuliano-clan', note=n)
def sl(n): return ev('wp-san-luca-feud', note=n)

save_profile('mazzarella-clan', "From the cigarette boats of the Bay of Naples to one of the city's most enduring clans.", [
S('who', 'Kings of contraband',
 P("The Mazzarella clan was founded in the 1960s by the brothers {{ciro-mazzarella|Ciro \"'o Scellone\"}}, {{gennaro-mazzarella|Gennaro}} and {{vincenzo-mazzarella|Vincenzo Mazzarella}} of {{san-giovanni-a-teduccio|San Giovanni a Teduccio}}, as a branch of the clan of their relative {{michele-zaza|Michele Zaza}}. It smuggled cigarettes along the Neapolitan coast, from Santa Lucia to Posillipo and from Bagnoli to Pozzuoli. Ciro bought small ships and built his own smuggling operation, which let the family break away from the Zazas; by the 1970s the press called them the kings of cigarette smuggling. A parliamentary commission in 1996 put the trade's turnover at 200 billion lire, with a net profit of over 6 billion lire a month.",
   mz('Cites refs [2], [3].')),
 P("Ciro, seen as Zaza's true heir, had ties to the Catania Mafia; pentiti said {{giuseppe-calderone|Giuseppe Calderone}} was godfather to one of his sons. He stayed neutral in the war between Cutolo's NCO and the Nuova Famiglia. After losing a clan war in 1992 he ran the business from Lugano in Switzerland, with cigarettes shipped from Montenegro.",
   mz('Cites refs [11], [13].'), c='testimony'),
),
S('wars', 'Wars and alliances',
 P("In the 1980s and 1990s the Mazzarella fought the Contini clan above all; their father Francesco was killed in an ambush in 1998, in a February that saw ten deaths in nine days. They built the Misso–Mazzarella–Sarno alliance against the {{secondigliano-alliance|Secondigliano Alliance}}, and when it collapsed in 2008 a new war broke out in the eastern suburbs. In 1996 Marianna Giuliano, daughter of {{luigi-giuliano|Luigi Giuliano}}, married Vincenzo's son Michele, linking two of the great clans of the decade, but the two families remained rivals.",
   mz('Cites refs [4]–[7].')),
),
S('reach', 'Reach',
 P("The clan's business grew to include drug trafficking, money laundering, extortion and gambling. Ciro was arrested in Spain in 2002; Vincenzo in Paris in 2004, where he was reportedly dealing diamonds; a younger Ciro in Santo Domingo in 2009. Spanish police place the clan in Marbella, Fuengirola, Zaragoza and Ceuta. A 2019 DIA report said it held much of the city through numerous groups, and in 2025 investigators found it extorting businesses at the Port of Naples at 500 euros a month. {{roberto-mazzarella|Roberto Mazzarella}}, its head, was arrested in April 2026.",
   mz('Cites refs [14], [16]–[20], [26]–[30]; the list of activities has no footnote.')),
),
])

save_profile('giuliano-clan', "The clan of Forcella and its \"king\": contraband, the lottery, and Maradona in a golden bathtub.", [
S('who', 'Forcella',
 P("The Giuliano clan grew up in {{forcella|Forcella}}, the old heart of Naples. It was founded in the early 1950s by Pio Vittorio Giuliano, \"'o padrino\", one of the richest cigarette smugglers in the city: at its height the trade alone brought in more than 200 million lire a week. He had eleven children. From the 1970s to the mid-1980s it was the most powerful Camorra group in Naples. In the mid-1970s his son {{luigi-giuliano|Luigi}}, \"'O rre\", the king, took over and led the clan for nearly thirty years.",
   gi('Cites refs [2]–[5]; the eleven children have no footnote.')),
),
S('style', 'Nightclubs and Maradona',
 P("The family was known for its luxury and was often seen with influential people in nightclubs. In the 1980s photographs of Diego Maradona posing with several of Pio Vittorio's sons in a shell-shaped bathtub with golden taps made international headlines, and Maradona was often seen with the Giulianos at parties, nightclubs and weddings.",
   gi('Cites refs [6], [7].')),
),
S('war', 'Against Cutolo',
 P("The Giulianos got on with {{raffaele-cutolo|Raffaele Cutolo}}'s {{nco|NCO}} until 1979, when Cutolo demanded a cut of their gambling and lottery business in Portici and tried to move into Forcella, Piazza Mercato and Via Duomo. They joined the Zaza, Nuvoletta and Casalesi in the {{nuova-famiglia|Nuova Famiglia}}. After Cutolo's defeat they shared out the city's rackets; Luigi handed the Quartieri Spagnoli to the Di Biasi brothers.",
   gi('Cites ref [8].')),
),
S('fall', 'The king turns witness',
 P("Luigi was arrested in 2000, and his sister {{erminia-giuliano|Erminia}}, \"Celeste\", took over because the only free male heir was thought inept. She was {{arrest-erminia-giuliano|arrested}} on 23 December 2000. In September 2002 Luigi began cooperating with the state, a heavy blow; his son Giovanni was killed in retaliation in 2006. The Mazzarella moved into central Naples, and in the 2010s the Giulianos' third generation and their young allies, dubbed the \"Paranza dei bambini\" by the press, fought them until nearly all were arrested in 2015. In 2024 prosecutors alleged that the two old rivals had formed a joint cartel in Forcella.",
   gi('Cites refs [9]–[19].')),
),
])

save_profile('nirta-strangio-ndrina', "One side of the San Luca feud, which began with a carnival brawl and ended in Duisburg.", [
S('feud', 'A carnival brawl',
 P("The Nirta–Strangio clan of {{san-luca|San Luca}}, in Aspromonte, is one side of the {{san-luca-carnival-1991|San Luca feud}}. It began at carnival in 1991, when a fight left two young Strangio–Nirta men dead. In May 1993 four people were killed within an hour. The old patriarch Antonio Nirta then imposed a peace with help from the De Stefano clan of Reggio Calabria, and a truce was called in 2000.",
   sl('Cites refs [1]–[4]; the 2000 truce has no footnote.')),
 P("It broke in January 2005 over an honour killing: a Strangio–Nirta man killed a Pelle–Vottari relative who had threatened his girlfriend, and the other side killed his brother. The Strangio–Nirta shot Francesco Pelle, \"Ciccio Pakistan\", on his balcony and left him paralysed. On Christmas Day 2006 gunmen attacked the home of {{giovanni-luca-nirta|Giovanni Luca Nirta}} and {{murder-maria-strangio|killed his wife Maria Strangio}}.",
   sl('Cites ref [5].')),
),
S('duisburg', 'Duisburg',
 P("On 15 August 2007 six men of the Pelle–Romeo clan, aged 16 to 38, were {{duisburg-massacre|shot dead}} in their cars outside a pizzeria near Duisburg's central station, arriving for an eighteenth birthday. Two gunmen fired more than 70 shots; {{giovanni-strangio|Giovanni Strangio}}, Maria's cousin, was identified as one of them. Nothing like it had happened in the 'Ndrangheta's history. In Germany the killings inspired the anti-mafia movement Mafia? Nein, danke!, modelled on Addiopizzo.",
   sl('Cites refs [7]–[16].')),
 P("Strangio was caught near Amsterdam in 2009. On 12 July 2011 the court in Locri {{san-luca-feud-verdict|sentenced eight people to life}}, from both clans, among them Strangio and Giuseppe Nirta. Prosecutors described a \"state of war\". Police wiretaps suggested the bosses negotiated a ceasefire near the sanctuary of {{polsi|Polsi}}, the 'Ndrangheta's traditional meeting place, and the prosecutor Nicola Gratteri said the organisation's top bosses imposed peace after Duisburg.",
   sl('Cites refs [6], [19]–[32].'), c='judicial'),
),
])

save_profile('pelle-vottari-ndrina', "The other side of the San Luca feud, led by a patriarch who was also the 'Ndrangheta's capo crimine.", [
S('who', 'San Luca',
 P("The Pelle–Vottari–Romeo families of {{san-luca|San Luca}} fought the Nirta–Strangio in the feud that began at the {{san-luca-carnival-1991|1991 carnival}}. The patriarch {{antonio-pelle|Antonio Pelle}} was the 'Ndrangheta's capo crimine, yet he could keep only his own branch, the Pelle–Gambazza, out of the fight. The Pelle–Vanchelli branch was involved, and his son-in-law {{francesco-vottari|Francesco Vottari}} was one of its protagonists. Pelle had relatives write to the Gazzetta del Sud to present the conflict as a clash between minor elements of the clans.",
   sl('Cites refs [33], [34].')),
),
S('war', 'Losses on both sides',
 P("When the feud resumed in 2005, the Strangio–Nirta shot {{francesco-pelle|Francesco Pelle}}, \"Ciccio Pakistan\", and left him paralysed. The Pelle–Vottari side was blamed for the Christmas 2006 attack that killed Maria Strangio. Six young men of the Pelle–Romeo clan, believed to have moved to Germany to escape the feud, were then killed at {{duisburg-massacre|Duisburg}} in August 2007; one of them was reportedly seen by the other side as responsible for Maria Strangio's death.",
   sl('Cites refs [5], [7]–[9]; the motive and the move to Germany have no footnote.')),
 P("After Duisburg police arrested more than 30 people in San Luca. Vottari was arrested in October 2007, and in 2011 the {{san-luca-feud-verdict|Locri court}} gave life sentences to Francesco Pelle, Francesco and Sebastiano Vottari and Sebastiano Romeo, alongside the Nirta–Strangio men.",
   sl('Cites refs [17], [18], [30]–[32].'), c='judicial'),
),
])
