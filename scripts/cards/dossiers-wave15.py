import sys,json; sys.path.insert(0,'/home/user/omerta/scripts/cards')
from lib import *
exec(open('/home/user/omerta/scripts/cards/_common.py').read())
src('wp-conti','Calogero Conti','Calogero_Conti'); src('wp-putrone','Luigi Putrone','Luigi_Putrone')
org(ds,'ramacca-family','Ramacca family','Famiglia di Ramacca','ramacca','Cosa Nostra family of Ramacca, province of Catania, headed for decades by Calogero Conti according to the collaborators Antonino Calderone and Francesco Di Carlo.',[ev('wp-conti',note='Cites refs [1] and [2] of the article.')])
event(ds,'arrest-putrone','Luigi Putrone arrested in the Czech Republic','2005-08-12',None,'arrest','Luigi Putrone of Porto Empedocle, on the run since 1998 and probably living in the Czech Republic under a stolen Italian passport, was arrested in Ústí nad Labem with an accomplice.','corroborated',[ev('wp-putrone',note='Cites refs [4]–[7] of the article (BBC, La Repubblica, RaiNews24).')],[part('luigi-putrone','arrested','corroborated')],['cosa-nostra','porto-empedocle-family'])

s='wp-conti'
promote('calogero-conti','Head of the Ramacca family; Corleonesi ally in Catania province',['cosa-nostra','ramacca-family'],
 'Head of the Ramacca family and deputy representative of Cosa Nostra for the province of Catania, according to the collaborators Antonino Calderone and Francesco Di Carlo. Calderone stressed his ties to the Corleonesi; Conti was said to have helped Luciano Leggio hide in the Ramacca countryside and to have initiated Francesco La Rocca. Arrested with his son in the Criminalpool operation, he died at home in Ramacca in September 2020.',
 [fact('1987-04','Antonino Calderone, testifying in Marseille before Giovanni Falcone, described Conti\'s ties to the Corleonesi.','testimony',[ev(s,note='No footnote on the sentence; paragraph cites refs [1] and [2].')]),
  fact(None,'Arrested with his son Francesco in Ramacca in the Criminalpool operation (160 warrants across Sicily), a year after Calderone\'s testimony.','corroborated',[ev(s,note='Cites refs [1]–[3] of the article.')]),
  fact(None,'Said to have helped Luciano Leggio hide in the Ramacca countryside.','testimony',[ev(s,note='Cites refs [1]–[3] of the article; hearsay.')]),
  fact('2020-09-04','Died of natural causes at home in Ramacca, aged 95; the police chief banned a public funeral.','corroborated',[ev(s,note='Cites refs [2] and [6] of the article; ref [1] gives his age as 96.')])],
 ['Birth year (1924) has no footnote','The article gives no convictions'],conflicts=['Age at death: 95 in the article, 96 in the Meridionews headline it cites.'])
hr('boss','calogero-conti','ramacca-family','testimony',[ev(s,note='Calderone and Di Carlo, as cited in refs [1] and [2].')],role='Head of the family; deputy provincial representative for Catania',rank='boss')
rel(ds,A,'associate','calogero-conti','luciano-leggio','testimony',[ev(s,note='Cites refs [1]–[3] of the article.')],notes='Said to have helped Leggio hide.')
rel(ds,A,'betrayal','antonino-calderone','calogero-conti','testimony',[ev(s,note='Cites refs [1] and [2] of the article.')],'1987-04',notes='Calderone described Conti\'s role to Falcone.')

s='wp-putrone'
promote('luigi-putrone','Porto Empedocle clan boss; fugitive in Prague, then pentito',['cosa-nostra','porto-empedocle-family'],
 'Described as head of a powerful Porto Empedocle clan. He went on the run in 1998 and probably lived in the Czech Republic under the name "Umberto Bonfiglio" until his arrest in Ústí nad Labem in August 2005. He is linked to the kidnapping and murder of 13-year-old Giuseppe Di Matteo. Extradited to Italy, he decided to collaborate with prosecutors in September 2006.',
 [fact('1998','Went on the run.','corroborated',[ev(s,note='Cites ref [2] of the article (The Prague Post).')]),
  fact(None,'Linked to the kidnapping and murder of Giuseppe Di Matteo, son of the collaborator Santino Di Matteo.','corroborated',[ev(s,note='Cites refs [2] and [3] of the article.')],event='murder-di-matteo'),
  fact('2001-07','Received life imprisonment in absentia, and 18 years for extortion in April 2004, according to the article (no footnote; judgments not consulted).','corroborated',[ev(s,note=NF)]),
  fact('2005-08-12','Arrested in Ústí nad Labem, Czech Republic, with an accomplice.','corroborated',[ev(s,note='Cites refs [4]–[7] of the article.')],event='arrest-putrone'),
  fact('2006-09','Decided to become a collaborator of justice.','corroborated',[ev(s,note='Cites ref [8] of the article (Agrigentonotizie).')])],
 ['His role as clan head, his convictions and his extradition have no footnote'],aliases=[{'name':'Umberto Bonfiglio (false identity)','evidence':[ev(s)]}])
hr('boss','luigi-putrone','porto-empedocle-family','corroborated',[ev(s,note=NF)],end='2005-08-12',role='Described as head of a Porto Empedocle clan',rank='boss')
addpart('murder-di-matteo','luigi-putrone','linked (sources: Prague Post, Corriere della Sera)','corroborated')
ds.save(); print('ok')
