import { Link } from 'react-router-dom';
import { useGraph } from '../data/store';
import { EventList } from '../components/bits';
import { Badge } from '../components/Evidence';

export function American() {
  const g = useGraph();
  const transatlantic = g.events.filter((e) => e.location && g.loc.get(e.location)?.region === 'international');
  return (
    <div className="page">
      <div className="page-head">
      <div className="kicker">International connections</div>
      <h1>The American Connection</h1>
      </div>
      <div className="notice warn">This section is in an early state. The research phase for Italian-American organized crime (Phase 5) has not started. Below are only the transatlantic links already documented in the Sicilian research. Shared ancestry or origin is never treated as evidence of a criminal relationship.</div>
      <div className="section-title"><h2>Documented so far</h2></div>
      <ul className="small" style={{ lineHeight: 1.8 }}>
        <li>Gaetano Badalamenti was arrested in Madrid on 8 April 1984 and convicted in New York in the Pizza Connection case (verdict 2 March 1987). <Badge c="judicial" short rec={{ title: 'Pizza Connection', evidence: g.event.get('pizza-connection-verdict')!.evidence, finding: g.event.get('pizza-connection-verdict')!.finding }} /></li>
        <li>Tommaso Buscetta testified at the Pizza Connection trial and later lived in the United States under a new identity. <Link className="link" to="/people/tommaso-buscetta">Dossier</Link></li>
        <li>Salvatore Inzerillo is described as related to the Gambino family of New York. The exact kinship is not specified in the source consulted. His brother Pietro was found murdered in New Jersey in January 1982. <Link className="link" to="/people/salvatore-inzerillo">Dossier</Link></li>
        <li>According to Buscetta, the October 1957 Palermo meetings included American mafiosi, and Joseph Bonanno and Lucky Luciano suggested the Commission model. <Badge c="testimony" short rec={{ title: 'Palermo meetings, 1957', evidence: g.event.get('palermo-meetings-1957')!.evidence }} /></li>
      </ul>
      <div className="section-title"><h2>Events outside Italy</h2></div>
      <EventList events={transatlantic} />
      <div className="section-title"><h2>Research agenda</h2></div>
      <p className="small muted">Planned subjects: Italian immigration and early Italian-American criminal organizations, Salvatore Maranzano, Charles “Lucky” Luciano, Meyer Lansky, Carlo Gambino, the 1931 reorganization, and the structural differences between the American and Sicilian organizations. Each person and link will be added only with its own documentation, with FBI records and US court records prioritised.</p>
    </div>
  );
}
