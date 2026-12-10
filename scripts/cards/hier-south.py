# Posts stated in the Italian/English Wikipedia leads of southern index cards.
import sys,json; sys.path.insert(0,'/home/user/omerta/scripts/cards')
from lib import *
exec(open('/home/user/omerta/scripts/cards/_common.py').read())
W=lambda pid: [ev(next(s['id'] for s in ds.d['sources'] if s['id'] in (f'wpit-{pid}',f'wpen-{pid}')))]
for pid,org_,typ,rank,role,cls,start,end in [
 ('giuseppe-piromalli-junior','piromalli-ndrina','boss','boss','Capobastone, succeeding his uncle Giuseppe','corroborated','2005',None),
 ('antonio-piromalli','piromalli-ndrina','boss','boss','Capobastone, succeeding his father Giuseppe','corroborated',None,None),
 ('carmelo-barbaro','de-stefano-ndrina','member','capodecina','Capo-decina, close to Orazio De Stefano','corroborated',None,None),
 ('giorgio-de-stefano-1948','de-stefano-ndrina','member','member','Member','corroborated',None,None),
 ('carmine-schiavone','casalesi','consigliere','consigliere','Administrator and consigliere','corroborated',None,None),
 ('alberto-beneduce','casalesi','member','member','Boss within the clan; drug trafficker','corroborated',None,'1990-08-01'),
 ('mario-caterino','casalesi','member','capodecina','Boss within the clan','corroborated',None,None),
 ('raffaele-diana','casalesi','member','capodecina','Senior boss','corroborated',None,None),
 ('giuseppe-setola','casalesi','member','capodecina','Led the clan\'s most violent wing','corroborated',None,None),
 ('nicola-panaro','casalesi','member','member','Member','corroborated',None,None),
 ('domenico-bidognetti','casalesi','member','member','Former member; cooperating witness','corroborated',None,None),
 ('alfonso-rosanova','nco','member','capodecina','Santista (senior rank)','corroborated',None,'1982-04-19'),
 ('giuseppe-puca','nco','member','capodecina','Leading figure; one of Cutolo\'s original core group','corroborated',None,'1989-02-07'),
 ('salvatore-di-maio','nco','member','member','Leading member','corroborated',None,None),
 ('pasquale-scotti','nco','member','member','Member','corroborated',None,None),
 ('pasquale-d-amico','nco','member','capodecina','Senior member; one of Cutolo\'s original core group','corroborated',None,None),
 ('mario-cuomo','nco','member','member','Protégé of Cutolo; right-hand man of Casillo','corroborated',None,None),
 ('luigi-riccio','nco','member','member','Member before switching to the Nuova Famiglia','corroborated',None,None),
 ('giuseppe-olivieri','nuova-famiglia','member','member','Boss linked to the Nuova Famiglia','corroborated',None,'1990-06-25'),
 ('vincenzo-licciardi','secondigliano-alliance','boss','boss','Accused of leading the alliance; head of the Licciardi family','alleged',None,None),
 ('giuseppe-dell-aquila','secondigliano-alliance','member','underboss','One of the alliance\'s leaders','corroborated',None,None),
]:
    ev_=W(pid)
    if pid in ('giuseppe-puca','pasquale-d-amico'): ev_=ev_+[ev('wp-cutolo',note='Cites Behan (1996), p. 55.')]
    hr(typ,pid,org_,cls,ev_,start,end,role=role,rank=rank)
rel(ds,S,'succeeded','giuseppe-piromalli-1921','giuseppe-piromalli-junior','corroborated',W('giuseppe-piromalli-junior'),'2005',notes='Nephew who succeeded him as capobastone.')
rel(ds,S,'succeeded','giuseppe-piromalli-junior','antonio-piromalli','corroborated',W('antonio-piromalli'),notes='Son who succeeded him as capobastone.')
rel(ds,F,'parent','giuseppe-piromalli-junior','antonio-piromalli','corroborated',W('antonio-piromalli'))
rel(ds,F,'cousin','francesco-schiavone','carmine-schiavone','corroborated',W('carmine-schiavone'))
rel(ds,A,'betrayal','raffaele-amato','paolo-di-lauro','corroborated',W('raffaele-amato'),'2004',notes='Amato\'s clan broke away from the Di Lauros and started the Scampia feud.')
rel(ds,F,'parent','antonio-pelle','salvatore-pelle','corroborated',W('salvatore-pelle'))
rel(ds,F,'parent','antonio-macri','vincenzo-macri','corroborated',W('vincenzo-macri'))
rel(ds,F,'cousin','domenico-condello','pasquale-condello','corroborated',W('domenico-condello'))
rel(ds,F,'parent','giuseppe-morabito','rocco-morabito-1960','corroborated',W('rocco-morabito-1960'))
rel(ds,F,'parent','giuseppe-nirta','francesco-nirta','corroborated',W('francesco-nirta'))
rel(ds,F,'parent','francesco-barbaro','giuseppe-barbaro','corroborated',W('giuseppe-barbaro'))
rel(ds,F,'spouse','pasquale-simonetti','assunta-maresca','corroborated',W('assunta-maresca'),end='1955-07-16')
rel(ds,F,'in-law','sebastiano-gianfranco-romeo','giuseppe-giorgi','corroborated',W('giuseppe-giorgi'),notes='Giorgi is Romeo\'s son-in-law.')
addpart('scampia-feud','raffaele-amato','led the Scissionisti','corroborated')
addpart('scampia-feud','antonio-landieri','innocent victim','corroborated')
addpart('scampia-feud','gelsomina-verde','victim','corroborated')
addpart('duisburg-massacre','francesco-nirta','sentenced to life','judicial','Locri, 12 July 2011.')
addpart('duisburg-massacre','francesco-pelle','sentenced to life','judicial','Locri, 12 July 2011.')
addpart('duisburg-massacre','francesco-vottari','sentenced to life','judicial','Locri, 12 July 2011.')
addpart('first-ndrangheta-war','antonio-macri','killed in January 1975','corroborated')
addpart('second-ndrangheta-war','antonio-imerti','target of the opening attack; leader of the opposing side','corroborated')
addpart('second-ndrangheta-war','antonio-rosmini','protagonist','corroborated')
# Victim events with their own dates
event(ds,'murder-giancarlo-siani','Murder of Giancarlo Siani','1985-09-23','naples','murder',
 'Journalist Giancarlo Siani was shot dead in Naples. The killing was ordered by the boss Angelo Nuvoletta after an article Siani published on 10 June 1985.',
 'corroborated',W('giancarlo-siani'),[part('giancarlo-siani','victim','corroborated'),part('angelo-nuvoletta','ordered the killing','corroborated','Per the Italian Wikipedia lead; the judgment has not yet been consulted.')],['camorra'])
event(ds,'murder-peppe-diana','Murder of Don Peppe Diana','1994-03-19','casal-di-principe','murder',
 'The priest Giuseppe Diana was killed in Casal di Principe for his anti-Mafia work.','corroborated',W('giuseppe-diana'),[part('giuseppe-diana','victim','corroborated')],['camorra','casalesi'])
event(ds,'murder-scopelliti','Murder of Antonino Scopelliti','1991-08-09',None,'murder',
 'Magistrate Antonino Scopelliti was killed by the \'Ndrangheta at Villa San Giovanni.','corroborated',W('antonino-scopelliti'),[part('antonino-scopelliti','victim','corroborated')],['ndrangheta'])
event(ds,'murder-fortugno','Murder of Francesco Fortugno','2005-10-16','locri','murder',
 'Francesco Fortugno, vice-president of the Calabria regional council, was shot dead in Locri.','corroborated',W('francesco-fortugno')+[ev('wp-ndrangheta')],[part('francesco-fortugno','victim','corroborated')],['ndrangheta'])
ds.save(); print('ok')
