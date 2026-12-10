# Profiles for bodies and institutions: American Commission, Antimafia Pool.
import sys; sys.path.insert(0, '/home/user/omerta/scripts/profiles')
from _prof import *
src('wp-american-commission', 'The Commission (American Mafia)', 'The_Commission_(American_Mafia)')
src('wp-antimafia-pool', 'Antimafia Pool', 'Antimafia_Pool')
def ac(n='Footnote numbers not recorded for this paragraph; claims follow the article text.'): return ev('wp-american-commission', note=n)
def ap(n): return ev('wp-antimafia-pool', note=n)

save_profile('american-commission', "Luciano's board of directors: no boss of bosses, just a table where the families settled their differences.", [
S('origin', 'No more boss of bosses',
 P("{{lucky-luciano|Charles \"Lucky\" Luciano}} created the Commission in 1931, after the {{castellammarese-war|Castellammarese War}} and the {{murder-maranzano|murder of Salvatore Maranzano}}, whom he had had killed. He abolished Maranzano's title of capo di tutti i capi, believing it bred friction and made its holder a target, and at a meeting in Chicago the bosses approved a ruling body instead. Its stated purpose was to oversee Mafia activity across the country and mediate between families; Luciano's private aims were to keep his own influence and prevent gang wars.",
   ac()),
 P("The first Commission had seven seats: the five New York bosses, Luciano, Vincent Mangano, Tommy Gagliano, {{joseph-bonanno|Joseph Bonanno}} and {{joseph-profaci|Joe Profaci}}, with Al Capone for Chicago and {{stefano-magaddino|Stefano Magaddino}} for Buffalo. It had to approve each new boss, and new made members needed the other families' consent. Jewish gangsters such as Meyer Lansky, Bugsy Siegel and Louis Buchalter worked with it and attended some meetings.",
   ac()),
),
S('tests', 'Tests',
 P("Its first test came in 1935, when Dutch Schultz planned to murder the special prosecutor Thomas Dewey. Luciano warned that it would bring down a crackdown on everyone; the Commission told Schultz to drop it, and when he refused it ordered his death. He was shot in a Newark tavern on 23 October 1935. In 1957 Vito Genovese's {{apalachin-meeting|meeting at Apalachin}} was raided by police and more than 60 mobsters were detained, forcing J. Edgar Hoover, who had long denied that a national crime syndicate existed, to acknowledge it. In 1963 Bonanno plotted to kill rival members; {{joseph-colombo|Joseph Colombo}}, given the contracts, revealed the plot, and the Commission forced Bonanno's ally Joseph Magliocco to retire and pay a $50,000 fine.",
   ac()),
),
S('trial', 'On trial',
 P("In February 1985 nine New York Mafia leaders were indicted under the RICO Act for narcotics, loansharking, gambling, labour racketeering and extortion; prosecutors used the Commission itself to reach every family. Before the trial {{paul-castellano|Paul Castellano}} was {{murder-castellano|murdered}}. On 19 November 1986 eight defendants were convicted of racketeering. The Bonanno family, expelled after the \"Donnie Brasco\" infiltration, escaped the case. The Commission is still reported to exist, limited to the Five Families and the Chicago Outfit, with underbosses or captains meeting in secret rather than the bosses themselves.",
   ac(), c='judicial'),
),
])

save_profile('antimafia-pool', "The Palermo magistrates who worked as one, so that no single judge could be killed to stop a case.", [
S('idea', 'Chinnici\'s idea',
 P("Judge {{rocco-chinnici|Rocco Chinnici}} created the Antimafia Pool in Palermo in the early 1980s, modelled on the anti-terrorism magistrates of northern Italy: a small group of investigating magistrates who shared information and built joint strategies against Cosa Nostra. They co-signed their orders so that no one magistrate carried the risk alone. It was a lesson learned in blood: Judge {{gaetano-costa-1916|Gaetano Costa}} had signed indictments against 55 heroin traffickers of the Spatola–Inzerillo–Gambino network when most colleagues refused, and after his isolation leaked he was killed on 6 August 1980, on the orders of {{salvatore-inzerillo|Salvatore Inzerillo}}.",
   ap('Cites refs [1]–[3].')),
 P("The pool's main legal tool was the Rognoni–La Torre law, pushed by the Communist deputy {{pio-la-torre|Pio La Torre}}, who was {{murder-la-torre|shot}} in April 1982, and passed after the {{murder-dalla-chiesa|murder of General dalla Chiesa}} that September. Its article 416-bis made membership of a Mafia-type association a crime in itself and allowed its assets to be seized.",
   ap('Cites ref [4].')),
),
S('pool', 'Falcone, Borsellino and the bunker',
 P("Chinnici was {{murder-chinnici|killed by a car bomb}} at his home in July 1983. {{antonino-caponnetto|Antonino Caponnetto}} succeeded him and formalised the pool, with {{giovanni-falcone|Giovanni Falcone}}, {{paolo-borsellino|Paolo Borsellino}}, Giuseppe Di Lello and Leonardo Guarnotta. It merged many investigations into the {{maxi-trial-opens|Maxi Trial}}, held from February 1986 to December 1987 in a bunker courtroom built inside the walls of Palermo's Ucciardone prison. 475 mafiosi were indicted, largely on the testimony of {{tommaso-buscetta|Tommaso Buscetta}} and {{salvatore-contorno|Salvatore Contorno}}, and most were {{maxi-trial-verdict|convicted}}.",
   ap('Cites refs [3], [5], [6].')),
),
S('end', 'Dismantled, then rebuilt',
 P("When Caponnetto retired in 1988, most of Palermo's judiciary expected Falcone to succeed him. The Superior Council of the Magistracy chose instead the more senior Antonino Meli, who had little experience of Mafia cases and did not treat them as a special category. Pool members were given unrelated work, and the pool was in effect dismantled. In January 1992 the {{cassation-1992|Supreme Court upheld}} the Maxi Trial convictions. The Corleonesi answered with terror: Falcone was killed at {{capaci-bombing|Capaci}} on 23 May 1992, Borsellino in {{via-damelio-bombing|via D'Amelio}} on 19 July.",
   ap('Cites ref [3].')),
 P("Before his death Falcone had gone to Rome as director of penal affairs at the Ministry of Justice, where he rebuilt the pool's model for the whole country: district anti-mafia directorates in 26 cities, a National Anti-Mafia Directorate and the Anti-Mafia Investigative Directorate, an inter-agency police force, all set in law in 1991–92 so that expertise would no longer be lost when cases were split up.",
   ap('Cites refs [7], [8].'), c='official'),
),
])
