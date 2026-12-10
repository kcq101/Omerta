# Clan profiles, batch 7: Greco of Ciaculli, Inzerillo of Passo di Rigano, the Commission.
import sys; sys.path.insert(0, '/home/user/omerta/scripts/profiles')
from _prof import *
src('wp-greco-clan', 'Greco Mafia clan', 'Greco_Mafia_clan')
src('wp-inzerillo-clan', 'Inzerillo Mafia clan', 'Inzerillo_Mafia_clan')
src('wp-commission', 'Sicilian Mafia Commission', 'Sicilian_Mafia_Commission')
def gr(n): return ev('wp-greco-clan', note=n)
def iz(n): return ev('wp-inzerillo-clan', note=n)
def cm(n): return ev('wp-commission', note=n)

save_profile('ciaculli-greco', "Citrus, kingmakers and \"the Pope\": the Mafia in trappings of respectability.", [
S('who', 'The lemon groves of Ciaculli',
 P("The Grecos were among the most influential Mafia families in Sicily from the late nineteenth century. Their power lay in {{ciaculli|Ciaculli}} and Croceverde Giardini, citrus country on Palermo's south-eastern edge; both branches probably descend from a Salvatore Greco named as capomafia of Ciaculli in a police report around 1900. The Croceverde boss Giuseppe \"Piddu u tinenti\" Greco managed an estate of about 300 hectares of orchards. The family's early violence was rural and personal: in 1916 they had a priest killed for criticising Mafia meddling in church and charity funds. The pentito {{giovanni-brusca|Giovanni Brusca}} said the Grecos tipped the balance in every internal Mafia war.",
   gr('Cites refs [2]–[7].')),
),
S('feud', 'The feud of 1946–47',
 P("A brawl between youths of the two branches in 1939 grew into a vendetta. In 1946 and 1947 eleven people died, among them a Ciaculli woman's daughter shot in the town square. The Palermo bosses pressed for peace, which {{antonio-cottone|Antonio Cottone}} of Villabate, backed by {{joseph-profaci|Joe Profaci}} in New York, brokered. The settlement handed the estate to the cousins {{salvatore-greco-ciaschiteddu|Salvatore \"Ciaschiteddu\" Greco}} and {{salvatore-greco-the-engineer|Salvatore \"the Engineer\" Greco}}, who also became co-owners of a citrus export business and a bus company. Historians doubt it was a blood feud at all: the stakes were land, transport and the wholesale markets, and six of the dead were not Grecos.",
   gr('Cites refs [5], [6], [8].')),
),
S('commission', 'Smuggling, heroin and the first Commission',
 P("The cousins prospered on cigarette smuggling and heroin. Both attended the {{palermo-meetings-1957|Palermo meetings of October 1957}}, and in 1958 Ciaschiteddu became the first secretary of the {{commission|Commission}}. The judge {{cesare-terranova|Cesare Terranova}} called the Grecos \"the traditional Mafia, the Mafia in trappings of respectability\". When their ally {{murder-di-pisa|Calcedonio Di Pisa was killed}} in December 1962 the First Mafia War began, and on 30 June 1963 a {{ciaculli-massacre|car bomb near the Greco house}} killed seven police and military officers. The state launched its first concerted campaign against the Mafia; the Commission was dissolved, and the {{trial-of-the-114|Trial of the 114}} convicted both cousins in their absence.",
   gr('Cites refs [15]–[19]; the massacre\'s consequences have no footnote.')),
),
S('pope', 'The Pope and the Senator',
 P("In the 1970s the Croceverde branch rose again. {{michele-greco|Michele Greco}} and his brother Salvatore, \"the Senator\", kept a low profile and cultivated businessmen, politicians and officials through masonic lodges; the Senator became a kingmaker for Christian Democrats, among them {{vito-ciancimino|Vito Ciancimino}}. Michele's estate, La Favarella, hosted hunting parties for notables and served as a hideout for fugitives and a heroin laboratory. Michele headed the Commission from 1978 but sided with the Corleonesi and was described as {{salvatore-riina|Riina}}'s puppet, while his relative {{giuseppe-greco-scarpuzzedda|Pino Greco}} became Riina's favourite killer, until Riina had him killed in 1985. Michele was arrested in 1986 and tried at the Maxi Trial.",
   gr('Cites refs [20]–[24]; the "puppet" description, Pino Greco\'s death and Michele\'s arrest have no footnote.')),
 P("The family later lost its own mandamento, merged with Brancaccio. In January 2019 Michele's grandson Leandro Greco, newly made capomandamento of Ciaculli, was among the members of a rebuilt Commission arrested by police.",
   gr('Cites refs [9], [21], [25], [26].')),
),
])

save_profile('passo-di-rigano', "The \"aristocracy of Palermo's Mafia\", cousins of the Gambinos, wiped out and exiled by the Corleonesi.", [
S('who', 'Aristocrats with American cousins',
 P("For at least half a century the Inzerillo clan of Passo di Rigano was called the aristocracy of Palermo's Mafia. {{salvatore-inzerillo|Salvatore \"Totuccio\" Inzerillo}} became head of the family in the 1960s. With their ally {{stefano-bontade|Stefano Bontade}} the Inzerillos organised large-scale morphine trafficking from the Far East. They were related by blood or marriage to the Spatola, Mannino, Castellano, Gambino and Di Maggio families; {{carlo-gambino|Carlo Gambino}} was Inzerillo's cousin and protected the family in America, where relatives had settled from 1956.",
   iz('Cites refs [1]–[3]; the Gambino link to Carlo is partly unfootnoted.')),
),
S('war', 'Extermination and exile',
 P("In the war of 1981–83 the Inzerillos were overwhelmed. Salvatore was {{murder-inzerillo|machine-gunned with a Kalashnikov}} on 11 May 1981. The Corleonesi then killed his brothers Santo and Pietro, an uncle and his eldest son; Pietro was found dead in New Jersey. Apart from his widow {{filippa-spatola|Filippa Spatola}} and their son {{giovanni-inzerillo|Giovanni}}, the whole family fled to the United States. Under pressure from the American Mafia, the Commission spared the rest on condition that none of them, or their descendants, ever returned to Sicily. They became known as the \"scappati\", the ones who ran.",
   iz('Cites refs [1], [2], [4]–[6], [10].')),
),
S('return', 'The return',
 P("By 2000, after nearly twenty years, the Inzerillos were back in Palermo, and a string of murders in summer 2007 seemed to signal a new war. In February 2008 {{operation-old-bridge|Operation Old Bridge}}, aimed at the Gambinos in New York and their Palermo partners in drug trafficking, arrested Giovanni Inzerillo. The clan has also been linked to {{john-gambino|John Gambino}} and to {{frank-cali|Frank Cali}}.",
   iz('Cites refs [1], [2], [6]–[8]; the Gambino and Cali links have no footnote.')),
),
])

save_profile('commission', "The Mafia's parliament: built to keep the peace, captured by the Corleonesi, proven in court by Falcone.", [
S('origin', 'An American idea',
 P("According to {{tommaso-buscetta|Tommaso Buscetta}}, the Commission for the province of Palermo grew out of the {{palermo-meetings-1957|meetings of October 1957}} at the Hotel delle Palme, where {{joseph-bonanno|Joseph Bonanno}} and {{lucky-luciano|Lucky Luciano}} suggested a body like the American Mafia's Commission to reduce infighting. It was formed in early 1958 among some 46 families, with {{salvatore-greco-ciaschiteddu|Salvatore \"Ciaschiteddu\" Greco}} as its first secretary, a first among equals whose job was mainly to organise meetings. Before it, in Judge {{cesare-terranova|Cesare Terranova}}'s words, the families were \"a mosaic of small republics\".",
   cm('Cites ref [3]; the founding account has no footnote and rests on Buscetta.'), c='testimony'),
),
S('rules', 'What it was for',
 P("The Commission is made up of the capi mandamento, each heading a district of three neighbouring families. It is not a central government: it decides by consensus among independent families, and its main purpose is to keep violence within limits the public and the state will tolerate. It settled disputes and punished serious breaches of the rules. Only it could authorise the killing of police officers, magistrates, politicians, journalists or lawyers, and a boss needed its approval to kill a member of another family.",
   cm('Cites refs [1], [8].')),
),
S('history', 'Collapse, revival and capture',
 P("The first Commission failed to stop the war that followed the {{murder-di-pisa|murder of Calcedonio Di Pisa}} in 1962, and after the {{ciaculli-massacre|Ciaculli car bomb}} of June 1963 it was dissolved. Buscetta blamed the bomb on {{michele-cavataio|Michele Cavataio}}, who was killed in the Viale Lazio massacre of 1969. It was revived in 1970 under a triumvirate of {{gaetano-badalamenti|Badalamenti}}, {{stefano-bontade|Bontade}} and {{luciano-leggio|Leggio}}, with {{salvatore-riina|Riina}} standing in for the Corleonesi, and fully restored in 1974.",
   cm('Cites refs [9], [12]–[16]; the dissolution has no footnote.')),
 P("The {{corleonesi|Corleonesi}} then captured it from within: in 1978 they killed {{giuseppe-calderone|Giuseppe Calderone}} and Giuseppe Di Cristina, had Badalamenti {{expulsion-badalamenti|expelled}} and put {{michele-greco|Michele Greco}} in the chair. More and more, the Commission ratified decisions Riina's faction had already taken. After the {{second-mafia-war|Second Mafia War}}, in which more than 200 mafiosi died, Buscetta said it had become \"the faithful executor of orders\". The 1992 Commission ordered the murders of {{salvo-lima|Salvo Lima}}, {{giovanni-falcone|Falcone}} and {{paolo-borsellino|Borsellino}}.",
   cm('Cites refs [7]–[10], [18]–[22].')),
),
S('court', 'Proven in court',
 P("Buscetta began talking to {{giovanni-falcone|Giovanni Falcone}} in 1984. Falcone's argument, the \"Buscetta theorem\", held that Cosa Nostra was a single hierarchical organisation ruled by a Commission, which made its members answerable for the crimes it ordered. The {{maxi-trial-verdict|Maxi Trial}} first established the Commission's existence in court, and the Supreme Court {{cassation-1992|upheld the theorem}} in January 1992.",
   cm('Cites ref [5]; the 1984 date and the 1992 ruling have no footnote.'), c='judicial'),
 P("Attempts to rebuild it continued. In December 2008 police arrested 94 mafiosi trying to reconstitute the Commission under {{benedetto-capizzi|Benedetto Capizzi}}. After Riina's death in 2017, {{settimo-mineo|Settimo Mineo}} was elected its head in May 2018 and arrested that December.",
   cm('Cites refs [36], [37], [39].')),
),
])
