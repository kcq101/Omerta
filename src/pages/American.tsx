import { Link } from 'react-router-dom';
import { useGraph } from '../data/store';
import { EventList } from '../components/bits';
import { Badge } from '../components/Evidence';
import { FamilyGrid } from '../components/Structure';
import { Face } from '../components/Face';

// Figures whose documented links run between Sicily and the United States. Each card links to a dossier;
// the link itself is shown on the dossier as its own sourced record.
const BRIDGE = ['salvatore-maranzano', 'lucky-luciano', 'vito-genovese', 'joseph-profaci', 'albert-anastasia', 'frank-costello', 'joseph-bonanno', 'carmine-galante', 'stefano-magaddino', 'carlo-gambino', 'john-gambino', 'frank-cali',
  'salvatore-inzerillo', 'gaetano-badalamenti', 'salvatore-catalano', 'tommaso-buscetta', 'michele-sindona', 'vito-cascio-ferro', 'joe-petrosino'];

export function American() {
  const g = useGraph();
  const transatlantic = g.events.filter((e) => e.location && g.loc.get(e.location)?.region === 'international')
    .sort((a, b) => a.date.localeCompare(b.date));
  const people = BRIDGE.map((id) => g.person.get(id)).filter((p): p is NonNullable<typeof p> => !!p);
  const pizza = g.event.get('pizza-connection-verdict');
  return (
    <div className="page">
      <div className="page-head">
        <div className="kicker">International connections</div>
        <h1>The American Connection</h1>
        <p className="lede">How the Sicilian Mafia and the Italian-American Mafia were tied together: by emigration from the same towns, by kinship, by meetings, and by the heroin trade. Shared ancestry or origin is never treated as evidence of a criminal relationship; every link shown is its own sourced record.</p>
      </div>
      <div className="notice">Research in progress. This first wave covers the founding of the American Mafia (1930–31), the Five Families and their Commission, and the documented Sicilian ties of the Bonanno and Gambino families. Most entries still rest on English Wikipedia and the sources it cites; FBI and US court records are next.</div>

      <div className="section-title"><h2>How the American Mafia is organised</h2><Badge c="corroborated" short rec={{ title: 'The American Commission', evidence: g.org.get('american-commission')?.evidence ?? [] }} /></div>
      <div className="pyramid">
        <div className="pyr-level l1"><b><Link className="link" to="/organizations/american-commission">The Commission</Link></b><span>Proposed by Lucky Luciano in 1931 after Maranzano’s murder; the boss of each family sat on it. Unlike the Palermo Commission, it brought together families from different cities.</span></div>
        <div className="pyr-arrow" aria-hidden>▼</div>
        <div className="pyr-level l3"><b>Family</b><span>Five in New York from 1931, each later named after a boss. Ranks mirror the Sicilian model: boss, underboss, consigliere, caporegimes and soldiers.</span></div>
      </div>
      <div className="section-title"><h2>The Five Families</h2></div>
      <FamilyGrid parent="american-mafia" kinds={['family']} />

      <div className="section-title"><h2>Faces across the Atlantic</h2><span className="small muted">figures with documented links between Sicily and the United States</span></div>
      <div className="face-grid">
        {people.map((p) => (
          <Link key={p.id} to={`/people/${p.id}`} className="face-card">
            <span className="face-lg"><Face id={p.id} /></span>
            <div><b>{p.name}</b><div className="small muted">{p.role}</div></div>
          </Link>
        ))}
      </div>

      <div className="section-title"><h2>Key links</h2></div>
      <ul className="small" style={{ lineHeight: 1.8 }}>
        <li>Salvatore Maranzano and Joseph Bonanno came from Castellammare del Golfo; the war they won in New York in 1931 is named after the town. <Link className="link" to="/cases/castellammarese-war">Case file</Link></li>
        <li>The Gambinos of the Cherry Hill faction and the Inzerillos came from the same Palermo district, Passo di Rigano, and formed a transatlantic family; after Salvatore Inzerillo’s murder in 1981 the New York Gambinos sheltered surviving Inzerillos. <Link className="link" to="/people/john-gambino">John Gambino</Link></li>
        <li>Frank Cali, acting boss of the Gambino family until his murder in 2019, was married to Rosaria Inzerillo. <Link className="link" to="/people/frank-cali">Dossier</Link></li>
        {pizza && <li>Gaetano Badalamenti was convicted in New York in the Pizza Connection case (verdict 2 March 1987), where Tommaso Buscetta testified. <Badge c="judicial" short rec={{ title: 'Pizza Connection', evidence: pizza.evidence, finding: pizza.finding }} /></li>}
        <li>According to Buscetta, the October 1957 Palermo meetings included American mafiosi; Joseph Bonanno allegedly attended. <Link className="link" to="/cases/palermo-meetings-1957">Case file</Link></li>
      </ul>

      <div className="section-title"><h2>Events outside Italy</h2></div>
      <EventList events={transatlantic} />
    </div>
  );
}
