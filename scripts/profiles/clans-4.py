# Clan profiles, batch 4: Mancuso, Commisso, Bellocco 'ndrine.
import sys; sys.path.insert(0, '/home/user/omerta/scripts/profiles')
from _prof import *
src('wp-mancuso', "Mancuso 'ndrina", 'Mancuso_%27ndrina')
src('wp-commisso', "Commisso 'ndrina", 'Commisso_%27ndrina')
src('wp-bellocco', "Bellocco 'ndrina", 'Bellocco_%27ndrina')
def m(n): return ev('wp-mancuso', note=n)
def cm(n): return ev('wp-commisso', note=n)
def be(n): return ev('wp-bellocco', note=n)

save_profile('mancuso-ndrina', "Vibo Valentia's dominant clan, called the most financially powerful in Europe, with a cocaine route through West Africa.", [
S('who', 'Limbadi and Nicotera',
 P("The Mancuso 'ndrina formed in the 1970s in {{limbadi|Limbadi}} and {{nicotera|Nicotera}} and is considered the most influential clan in the province of Vibo Valentia. Through its alliances with the Piromalli of Gioia Tauro and the Pesce of Rosarno it reaches into the province of Reggio Calabria. It has a presence north of Milan, in Monza, Novara and the Brianza towns, and abroad in Togo, which it has made a logistics centre for cocaine. One pentito said the Limbadi locale was recognised by the Crimine at a meeting at Polsi, which put the other Vibo locali in second place.",
   m('Cites refs [1]–[6], [15].')),
 P("The family is large and divided into branches. Francesco \"Don Ciccio\" Mancuso (1929–1997) was mayor of Limbadi in 1983. Pantaleone \"Vetrinetta\" Mancuso (1947–2015) was considered the clan's link to freemasonry. {{luigi-mancuso|Luigi Mancuso}}, \"the gentleman\", released in 2012 after nineteen years inside, spent the following years reuniting the family and acting as a peacemaker, investigators said; another pentito called him one of the \"three points of the star\" with Giuseppe Piromalli and Antonino Pesce.",
   m('Cites refs [15], [17], [22], [23], [27], [28].')),
),
S('money', 'How it makes money',
 P("A former president of the Antimafia Commission, Giuseppe Lumia, called the Mancuso the most financially powerful clan in Europe. International drug trafficking is its main business: a 2008 DIA report described a privileged channel to Colombian cartels and Spanish traffickers, \"reaching as far as Australia\". It also lives from extortion and usury, launders money through hotel tourism on the Tyrrhenian coast, and has had heavy influence over public works, including in Vibo Valentia's health sector. Nicotera's town council was dissolved in 2010 because of the clan's hold on its administrators and staff.",
   m('Cites refs [7]–[13].')),
),
S('rinascita', 'Rinascita-Scott',
 P("In December 2019 the {{rinascita-scott|Rinascita-Scott}} operation rearrested Luigi Mancuso. Investigators placed him at the top of the \"Mandamento tirrenico\", the structure linking the Crimine to the locali of the Tyrrhenian coast.",
   m('Cites refs [15], [16], [23].')),
),
])

save_profile('commisso-ndrina', "Siderno and Toronto: a clan that runs a town on the Ionian coast and a branch on the other side of the Atlantic.", [
S('who', 'Siderno',
 P("The Commisso are based in {{siderno|Siderno}}, on Calabria's Ionian coast, with a branch in the Greater Toronto Area that forms part of the so-called Siderno Group. Their story begins with a killing: Girolamo Commisso was murdered in 1948, and his widow and three sons swore revenge. When the old boss of Siderno, {{antonio-macri|Antonio Macrì}}, was killed in 1975 during the {{first-ndrangheta-war|First 'Ndrangheta War}}, his bodyguard Francesco Commisso was wounded. Francesco's son {{cosimo-commisso|Cosimo}} soon took command of the Siderno locale and made the clan one of the most influential in the 'Ndrangheta.",
   cm('Cites refs [2], [3]; Macrì\'s killing and the wounded bodyguard have no footnote.')),
 P("In the 1980s the Costa 'ndrina challenged them for Siderno. The {{commisso-costa-feud|feud}} that began in 1987 ended in 1991 with the Commisso victorious; officially 28 Costas and eight Commissos died.",
   cm('Cites refs [3], [5].')),
),
S('toronto', 'Toronto',
 P("Girolamo's sons moved to Toronto in 1961. By the late 1970s the Commisso brothers there ran an operation said to rival the best Sicilian Mafia structures in the United States: heroin trafficking, counterfeiting, extortion, insurance and land fraud and contract killings. Their hitman Cecil Kirby turned police informer in 1980, and with the Buffalo family they had plotted to kill the Toronto mobster Paul Volpe. In 1982 Rocco Remo Commisso received 14½ years and Cosimo 21 years; the judge called it \"a gangster case\".",
   cm('Cites refs [16]–[31].'), c='judicial'),
),
S('reach', 'Reach and power',
 P("The clan traded cocaine and marijuana from South America through the Netherlands with the Camorra's {{secondigliano-alliance|Secondigliano Alliance}}. Italian and Canadian police believe the Canadian branch has become so influential that its leaders can take decisions affecting Siderno itself. An investigation with the FBI in February 2026 described a structured presence in New York State under the Siderno chain of command.",
   cm('Cites refs [8], [15], [40]–[42].')),
 P("Cosimo Commisso's Italian life sentence for five murders shows how long such cases can run: imposed in 1998, it was overturned on review in January 2019 after 26 years, and the acquittal was made final in 2020.",
   cm('Cites refs [9], [10], [13].'), c='judicial'),
),
])

save_profile('bellocco-ndrina', "Rosarno's other clan, which took a 30 per cent cut at Gioia Tauro and helped found an Apulian mafia.", [
S('who', 'Rosarno',
 P("The Bellocco 'ndrina was founded in the 1960s by {{umberto-bellocco|Umberto Bellocco}} in {{rosarno|Rosarno}}, where it shares the town's locale with the {{pesce-ndrina|Pesce}}. It is counted among the most powerful clans of the 'Ndrangheta, and also has a strong presence in Varese in Lombardy, where it controlled drug trafficking. After Umberto's arrest in 1993 his cousin {{gregorio-bellocco|Gregorio}} and later {{giuseppe-bellocco|Giuseppe Bellocco}} led the clan. Umberto or his brother Carmelo sat on La Provincia, the body formed in September 1991, at the end of the Second 'Ndrangheta War, to prevent further fighting between clans. In 2010 Carmelo, serving 17 years for racketeering, was accused of directing the clan's business while out of prison on day leave.",
   be('Cites refs [3], [5]–[7], [11], [13]; the founding has no footnote. The day-leave claim is an accusation.')),
),
S('money', 'The port',
 P("With the Pesce and the Piromalli–Molè, the Bellocco controlled the contracts for Gioia Tauro's container terminal and later the work on the docks, hiring and dealings with unions. According to the pentito Antonino Belnome, anyone who wanted drugs through the port had to deal with the Mancuso, Pesce or Bellocco, and the Bellocco took 30 per cent of the goods in transit, in cash or in drugs. In 2006, 54 members of the Bellocco–Pesce network were arrested for supplying cities from Milan to Naples; in 2010 the clan was found to have expanded its drug and arms trade into Bologna.",
   be('Cites refs [2]–[4], [12], [13].')),
),
S('scu', 'The Apulian offshoot',
 P("In the early 1980s Umberto Bellocco helped set up the {{sacra-corona-unita|Sacra Corona Unita}} in Apulia to counter the spread of the Camorra. At his urging {{giuseppe-rogoli|Giuseppe Rogoli}} took the 'Ndrangheta's codes, structure and initiation rites for the new organisation.",
   be('Cites refs [8]–[10].')),
),
])
