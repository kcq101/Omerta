# Clan profiles, batch 5: NCO, Secondigliano Alliance, Nuvoletta.
import sys; sys.path.insert(0, '/home/user/omerta/scripts/profiles')
from _prof import *
src('wp-nco', 'Nuova Camorra Organizzata', 'Nuova_Camorra_Organizzata')
src('wp-secondigliano-alliance', 'Secondigliano Alliance', 'Secondigliano_Alliance')
src('wp-nuvoletta', 'Nuvoletta clan', 'Nuvoletta_clan')
def nc(n): return ev('wp-nco', note=n)
def sa(n): return ev('wp-secondigliano-alliance', note=n)
def nv(n): return ev('wp-nuvoletta', note=n)

save_profile('nco', "Raffaele Cutolo's prison-born army, which tried to turn the Camorra into a single organisation.", [
S('prison', 'Born in Poggioreale',
 P("{{raffaele-cutolo|Raffaele Cutolo}}, born in {{ottaviano|Ottaviano}} in 1941, committed his first murder in 1963 and spent most of his life inside. In {{poggioreale|Poggioreale}} prison in Naples he built the Nuova Camorra Organizzata by befriending young inmates, helping poorer prisoners and paying the families of members who were jailed, which bought him their loyalty. He gave it a statute modelled on the nineteenth-century Camorra and {{founding-nco|founded it}} in Ottaviano; the article gives 24 October 1970, though it also places the founding in the late 1970s. Five early lieutenants, among them {{pasquale-barra|Pasquale Barra}} and {{vincenzo-casillo|Vincenzo Casillo}}, formed its leadership.",
   nc('Cites refs [2], [3], [7]; the article is inconsistent on the founding date.')),
 P("Unlike the old independent clans, the NCO was a centralised hierarchy: Cutolo at the top, Casillo as his deputy, then area managers, branch managers and collectors. Inside the prisons it ran a \"covered sky\" network, outside a \"clear sky\" one, with couriers carrying false certificates of kinship to visit inmates. Recruitment was open at first and then forced: in prison, refusing could mean death. Cutolo rebuilt the old initiation rite, the \"primo regalo\", and filled it with Catholic imagery. He preached a Campanian identity against the Sicilian Mafia, and his book of poems and thoughts, seized and censored in 1980, circulated among prisoners as a kind of NCO bible.",
   nc('Cites refs [1]–[3], [8], [9], [11].')),
),
S('money', 'How it made money',
 P("The NCO lived from protection rackets, extortion and cocaine trafficking. Cutolo also taxed contraband cigarettes; the smuggler {{michele-zaza|Michele Zaza}} reportedly paid more than 4 billion lire in three months. After the earthquake of November 1980 the NCO moved into the relief effort, hoarding funds and charging protection on reconstruction work. Police estimated about 7,000 armed associates in 1980, and the organisation was linked to about 900 murders in Campania between 1979 and 1983.",
   nc('Cites refs [1], [3], [13], [14], [22].')),
),
S('war', 'War, the Red Brigades and the fall',
 P("A clash in December 1980 over cigarette payments drove the rival clans, Zaza, the {{nuvoletta-clan|Nuvoletta}} and {{antonio-bardellino|Antonio Bardellino}} among them, to unite as the {{nuova-famiglia|Nuova Famiglia}}. The {{nco-nf-war|war}} that followed, from 1980 to 1983, killed several hundred people and broke the NCO.",
   nc('Cites refs [18], [20].')),
 P("When the Red Brigades kidnapped the Christian Democrat politician Ciro Cirillo in April 1981, politicians sought the NCO's help to free him. Cutolo reportedly asked for building contracts and a shorter sentence, and later blackmailed one of the politicians involved, whose faction then backed his rival {{carmine-alfieri|Carmine Alfieri}}.",
   nc('Cites refs [5], [27]–[29]. The terms of the deal are reported, not established.'), c='alleged'),
 P("Casillo was killed by a car bomb in January 1983. On 17 June 1983, 856 people were arrested in a single crackdown, and pentiti including Barra testified in the trial that followed. The historian Tom Behan blamed the collapse on Cutolo's arrogance, his foot soldiers' inexperience and violence, and his reliance on labour-intensive rackets rather than heroin. Cutolo spent his last decades under the harsh 41-bis regime and died in 2021; police banned a public funeral.",
   nc('Cites refs [5], [24]–[26], [32]–[37].')),
),
])

save_profile('secondigliano-alliance', "The cartel of northern Naples, once run by a woman who refused to sell a deadly batch of heroin.", [
S('who', 'An alliance of clans',
 P("The Secondigliano Alliance joins Camorra clans of northern Naples and its hinterland. It was started by {{gennaro-licciardi|Gennaro Licciardi}} in {{secondigliano|Secondigliano}}, with {{edoardo-contini|Edoardo Contini}} and {{francesco-mallardo|Francesco Mallardo}} of Giugliano, and dominated the Neapolitan underworld in the 1990s. Police count it, with its long-time rival the {{mazzarella-clan|Mazzarella clan}}, as one of the two most powerful Camorra groups, and despite repeated operations it is still widely seen as the strongest.",
   sa('Cites refs [1], [2], [10]; the founders and 1990s dominance have no footnote.')),
),
S('maria', 'Maria Licciardi',
 P("When the three founders died or were imprisoned, Gennaro's sister {{maria-licciardi|Maria Licciardi}} took over, and under her the alliance became more organised, secretive and powerful. Her rule broke down in spring 1999 over a shipment of pure Turkish heroin. She ordered that it not be sold, because it was too pure and would kill users. The {{lo-russo-clan|Lo Russo clan}}, then an ally, cut it and sold it anyway, and many people died. Public outrage brought police crackdowns, and when the Lo Russo broke away, a war followed that killed 120 people.",
   sa('Cites refs [2]–[5].')),
),
S('money', 'Business and reach',
 P("The alliance controls drug dealing and extortion across many Naples neighbourhoods, including the \"cavallo di ritorno\", ransoming stolen cars back to their owners. It is believed to launder money in Santo Domingo and to bring cocaine and marijuana from South America through the Netherlands with the {{commisso-ndrina|Commisso 'ndrina}}. In June 2019 police arrested more than 120 members and seized 130 million euros; the bosses' wives were among those taken.",
   sa('Cites refs [7]–[9], [16], [21], [22].')),
),
])

save_profile('nuvoletta-clan', "The Camorra clan that, by one account, sat on the Sicilian Commission: farms, horses, concrete, and the murder of a young reporter.", [
S('who', 'A Camorra corporation',
 P("The Nuvoletta clan was based in {{marano-di-napoli|Marano di Napoli}}, north of Naples, and ran itself like a large corporation. In the 1960s the brothers {{ciro-nuvoletta|Ciro}}, {{lorenzo-nuvoletta|Lorenzo}} and {{angelo-nuvoletta|Angelo Nuvoletta}} started in cigarette smuggling, then became big landowners by milking state funds meant for small farmers and defrauding the Italian state and the European Economic Community. By the 1980s they had an international holding company in farming, cleaning contracts, construction, drugs, horse breeding and hotels, with legal assets estimated at US$280 million around 1990.",
   nv('Cites refs [1]–[4].')),
),
S('sicily', 'Sicilian members',
 P("Unusually for the Camorra, the Nuvoletta were affiliated with Cosa Nostra. {{tommaso-buscetta|Tommaso Buscetta}} testified that Lorenzo represented Campania on the Mafia's commission, and {{antonino-calderone|Antonino Calderone}} described a close relationship with {{michele-greco|Michele Greco}}; the Carabinieri intercepted Lorenzo's calls with {{luciano-leggio|Luciano Leggio}}. The clan's cell structure of decine and capodecine kept members apart, and a judge attributed to it the fact that the clan produced no high-level pentito.",
   nv('Cites refs [9], [10], [12]; the Leggio interceptions have no footnote.'), c='testimony'),
),
S('war', 'War and the murder of Giancarlo Siani',
 P("The Nuvoletta joined the {{nuova-famiglia|Nuova Famiglia}} against Cutolo, but then fell out with {{antonio-bardellino|Bardellino}}. On 10 June 1984 his men attacked their stronghold and {{murder-ciro-nuvoletta|killed Ciro}}; in August gunmen {{torre-annunziata-massacre|killed eight men}} of the Nuvoletta ally {{valentino-gionta|Valentino Gionta}} in Torre Annunziata.",
   nv('Cites ref [6].')),
 P("In June 1985 the young Il Mattino reporter {{giancarlo-siani|Giancarlo Siani}} wrote that the clan might have helped bring about Gionta's arrest, which they took as a public accusation of betrayal. Siani was {{murder-giancarlo-siani|shot dead}} on 23 September 1985 in Naples' Vomero district. Pentiti later named the clan, and Angelo Nuvoletta, caught in 2001, received a life sentence for the murder. Lorenzo died in 1994, and the related Orlando and Polverino clans took over much of the territory.",
   nv('Cites refs [6]–[8], [11], [13]–[15].'), c='judicial'),
),
])
