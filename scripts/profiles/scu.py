# Long-form profile: Sacra Corona Unita.
import sys; sys.path.insert(0, '/home/user/omerta/scripts/profiles')
from _prof import *
src('wp-scu', 'Sacra Corona Unita', 'Sacra_Corona_Unita')
U = 'wp-scu'
def u(note): return ev(U, note=note)
sections = [
S('what', 'The "Fourth Mafia"',
 P("The Sacra Corona Unita, the \"United Sacred Crown\", is the mafia of Apulia, the heel of Italy, and above all of the Salento peninsula around Brindisi, Lecce and Taranto. It is often called the \"Fourth Mafia\", after Cosa Nostra, the Camorra and the 'Ndrangheta. It was never as cohesive or as powerful as the older organisations: at its height it was a loose association of ten to fifteen groups in southern Apulia, with estimates of about 50 clans and some 2,000 members.",
   u('Cites refs [3]–[6] and [11] (Paoli, Oxford Handbook of Organized Crime, 2014); the 50 clans / 2,000 members estimate has no footnote.')),
),
S('origins', 'Born in prison',
 P("The SCU was created to stop outsiders from taking over Apulia's underworld, above all {{raffaele-cutolo|Raffaele Cutolo}}'s {{nco|Nuova Camorra Organizzata}}, which had organised networks among Apulian prisoners. According to one account, on Christmas night 1981 {{giuseppe-rogoli|Pino Rogoli}}, a 32-year-old tiler from {{mesagne|Mesagne}} serving a sentence in {{trani|Trani}} prison for a 1980 bank robbery and murder, laid its foundations. In prison Rogoli had joined the 'Ndrangheta under the capobastone {{umberto-bellocco|Umberto Bellocco}}, from whom he reportedly sought permission to create an \"Apulian 'Ndrangheta\". The group's charter, seized in 1984, gives the {{founding-scu|founding date}} as 1 May 1983.",
   u('Cites refs [1], [9] (ROS Carabinieri report, 1993, pp. 51–56), [10] (La Gazzetta del Mezzogiorno, 9 July 2018) and [13] (Corriere della Sera, 19 May 2012).')),
 P("It borrowed the 'Ndrangheta's structure and rituals, and its name carries religious meaning. The collaborator Cosimo Capodieci explained that \"Sacra\" refers to members being \"baptised\" on joining, \"Corona\" to a crown-like rosary, and \"Unita\" to members linked like the rings of a chain. New members start as picciotti in the \"minor society\" and rise through baptismal rites; the rank of sgarro in the \"major society\" was reportedly given after at least three killings, and the initiation into the santa used a pistol, a cyanide pill, a lemon, a needle and handkerchiefs.",
   u('Cites refs [7], [8] and [14]; the description of the three levels and the 40-day vetting has no footnote. Ref [14] is a fan website and is treated as a lead only.'), c='testimony'),
),
S('money', 'How it makes money',
 P("The early SCU preyed on Apulia's wine and olive-oil industries. Its great business became smuggling across the Adriatic: cigarettes, arms, drugs and people, with Albania as a sorting centre for smuggled cigarettes and Afghan heroin and with the coasts of Albania, Montenegro and Croatia as entry points. It also collected fees from other groups for the right to land goods on Apulia's south-eastern coast. Eurispes estimated its yearly income at about 878 million euros from drugs, 775 million from prostitution, 516 million from arms and 351 million from extortion and usury.",
   u('Cites refs [12] (FBI), [13], [15] and [21] (Interpol testimony to the US House Judiciary Subcommittee, 13 December 2000). The wine and olive oil sentence and landing fees have no footnote.')),
 P("More recently Apulian clans have moved into online gambling and cybercrime. Operation Galassia in November 2018 found clans illegally inserted into online betting networks, with their own foreign-licensed bookmaker; more than a billion euros in assets were seized. Proceeds of online scams are reported to be laundered in Britain, Spain and Germany, where SCU money is believed to be invested in hotels and tourism.",
   u('Cites refs [3], [16] and [19] (la Repubblica, 14 November 2018).')),
),
S('decline', 'Rise and decline',
 P("The SCU reached the peak of its power in the mid-1990s, when smuggling across the Adriatic was at its height. As conditions in the Balkans normalised and the Italian police and judiciary pressed in, the trade shrank. In July 1999 Albanian police, with Italian help, arrested an SCU godfather in Durrës. After its leaders turned state's evidence and most members were arrested in the early 2000s, the SCU no longer existed as a single organisation, though clans bearing its traditions persist and splinter groups such as the Nuova Famiglia Salentina and the Rosa dei Venti fought it in Lecce.",
   u('Cites refs [11], [17], [21]–[23].')),
 P("Further north, around Foggia, a separate group of clans known as the Società foggiana grew out of links with Cutolo's NCO, whose men recruited locals during prison stays in San Severo and Foggia. It has been described as the most brutal of Italy's mafias. In January 2020, after two bomb attempts in Foggia against a witness in a major trial, more than 20,000 people marched in protest at a demonstration organised by the anti-mafia association Libera.",
   u('Cites refs [24]–[28] and [31] (The Guardian/AFP, 16 January 2020).')),
),
]
save_profile('sacra-corona-unita',
 "Apulia's prison-born mafia, which got rich on smuggling across the Adriatic in the 1990s and fragmented under pressure from the state.",
 sections)
