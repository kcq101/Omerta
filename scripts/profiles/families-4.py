# Sicilian family profiles, batch 4: Caccamo, Resuttana, Mazara.
import sys; sys.path.insert(0, '/home/user/omerta/scripts/profiles')
from _prof import *
def gf(n): return ev('wp-giuffre', note=n)
def fm(n): return ev('wp-francesco-madonia', note=n)
def ag(n): return ev('wp-agate', note=n)

save_profile('caccamo-family', "Nino Giuffrè's mandamento in the hills east of Palermo, and the boss who explained the Mafia's politics.", [
S('who', 'Manuzza',
 P("{{antonino-giuffre|Antonino \"Nino\" Giuffrè}}, born in Caccamo in 1945 and trained in agricultural science, became head of the Caccamo mandamento after the arrest of its boss Francesco Intile. Known as \"Manuzza\", little hand, because of a crippled right hand, he rose with the Corleonesi and became especially close to {{bernardo-provenzano|Bernardo Provenzano}}. In the 1980s he sheltered the fugitive {{michele-greco|Michele Greco}} near Caccamo. A prosecutor placed him in a directorate of four to seven people that met only for strategic decisions.",
   gf('Cites refs [1]–[6]. Family history is drawn from the article on Giuffrè.')),
),
S('witness', '"We are the fish"',
 P("Giuffrè was {{arrest-giuffre|arrested}} on 16 April 2002 in a sheepfold near {{roccapalumba|Roccapalumba}}, carrying hundreds of pizzini, and in June agreed to become a state witness, the most important since Buscetta. He described how the Mafia turned to Forza Italia after the collapse of the Christian Democrats, said the 1992 murder of {{salvo-lima|Salvo Lima}} \"marked the end of an era\", named Giulio Andreotti as a key contact, and claimed that Cosa Nostra had backed {{salvatore-cuffaro|Totò Cuffaro}} for president of Sicily. He summed up the Mafia's view of politics: \"It's very simple: we are the fish and politics is the water.\"",
   gf('Cites refs [3], [4], [12]–[25]. These are a witness\'s claims, not findings.'), c='testimony'),
),
])

save_profile('resuttana-family', "The Madonias: Riina's closest allies in Palermo, a ledger of 150 businesses, and the murder of Libero Grassi.", [
S('who', 'Don Ciccio',
 P("{{francesco-madonia|Francesco \"Ciccio\" Madonia}} (1924–2007) became the unquestioned patriarch of the Resuttana family after {{antonino-matranga|Antonino Matranga}} was murdered in 1971. In 1978 the Resuttana territory was split off from {{rosario-riccobono|Riccobono}}'s at Riina's request and Madonia joined the Commission as its head; he was one of Riina's closest allies in Sicily. In the {{second-mafia-war|Second Mafia War}} the family strongly backed the Corleonesi, and his sons {{antonino-madonia|Nino}} and Salvino took part in many killings.",
   fm('No footnotes for the succession and the war. Family history is drawn from the article on Francesco Madonia.')),
),
S('pizzo', 'The ledger',
 P("In 1989 police found a hideout of Nino Madonia with an account book listing about 150 businesses that paid pizzo, from about US$150 to US$7,000 a month. None of the businessmen on the list helped identify the extortionists. {{libero-grassi|Libero Grassi}}, whose factory lay in Madonia territory, refused to pay and denounced the racket publicly; he was {{murder-grassi|killed}} in 1991. Francesco Madonia was convicted of ordering the murder, and Salvino carried it out.",
   fm('Cites refs [1], [4]–[6].'), c='judicial'),
),
S('state', 'Against the state',
 P("The family is linked to the murders of {{piersanti-mattarella|Piersanti Mattarella}}, General {{carlo-alberto-dalla-chiesa|dalla Chiesa}} and the police chief {{antonino-cassara|Ninni Cassarà}}, and to the failed 1989 bomb against {{giovanni-falcone|Falcone}} at Addaura, in the Resuttana mandamento. Madonia was arrested in 1987 and received life at the Maxi Trial, yet Commission bosses often spent months in Palermo's Ospedale Civico, whose director was Salvo Lima's brother, rather than in prison. He received life for the murders of {{emanuele-basile|Emanuele Basile}} in 1992 and {{rocco-chinnici|Rocco Chinnici}} in 2002, and died in prison in 2007. Investigators said his sons kept running the clan from high-security cells through Nino's wife.",
   fm('Links to the murders have no footnote; the hospital, the Basile and Chinnici verdicts and the later investigation cite refs [2], [3], [7]–[9].')),
),
])

save_profile('mazara-family', "Mariano Agate's Mazara del Vallo: Riina's man in Trapani, and a cocaine partnership with the Calabrians.", [
S('who', 'Mariano Agate',
 P("{{mariano-agate|Mariano Agate}} (1939–2013) led the family of {{mazara-del-vallo|Mazara del Vallo}}, the fishing port on Sicily's south-west coast, from the 1970s, succeeding the older boss Mariano Licari, and headed a mandamento that included Marsala, Salemi and Vita. In the {{second-mafia-war|Second Mafia War}} he backed the Corleonesi and became Riina's most important ally in the province of Trapani.",
   ag('No footnote for the leadership; Commission membership and lodge membership are tagged "citation needed" and left out. Family history is drawn from the article on Agate.')),
),
S('crimes', 'Murders and drugs',
 P("Agate was arrested for heroin trafficking in 1982. In 1985 he received life for several murders, among them those of the judge {{giangiacomo-ciaccio-montalto|Giacomo Ciaccio Montalto}} and the Castelvetrano mayor {{vito-lipari|Vito Lipari}}; released in 1991 and rearrested in 1992, he was later sentenced to life for the murders of {{giovanni-falcone|Falcone}} and {{paolo-borsellino|Borsellino}}. In the 1990s his men worked with {{giuseppe-morabito|Giuseppe Morabito}}'s 'Ndrangheta clan to import hashish from Morocco and cocaine from Latin America, and in 2004, though under the 41-bis regime, he was accused of directing a cocaine ring with clans of Platì through his son and {{salvatore-miceli|Salvatore Miceli}}, a fugitive in Colombia. He died at home in 2013; the authorities banned a public funeral.",
   ag('Cites refs [1]–[4]; the 1982 arrest and 1985 sentence have no footnote.')),
),
])
