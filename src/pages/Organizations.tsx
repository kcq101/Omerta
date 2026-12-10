import { OrgProfile } from '../components/Profile';
import { Link, useParams } from 'react-router-dom';
import { useGraph } from '../data/store';
import { Badge } from '../components/Evidence';
import { EventList, RelationshipList } from '../components/bits';
import { dateLo } from '../data/dates';
import { OrgChart } from '../components/OrgChart';
import { CosaNostraStructure, CamorraStructure, NdranghetaStructure } from '../components/Structure';

const KIND: Record<string, string> = { organization: 'Organization', family: 'Family / mandamento', faction: 'Faction', body: 'Governing body', institution: 'Antimafia institution' };
const STRUCTURE: Record<string, string> = {
  'pyramidal-commission': 'Families grouped into mandamenti, coordinated by provincial Commissions',
  'decentralised-clans': 'Historically fragmented, competing clans. Not to be forced into a single hierarchy (to be researched)',
  'kinship-locali': 'Kinship-based local units (to be researched)',
  unresearched: 'Not yet researched',
};

export function Organizations() {
  const g = useGraph();
  const top = g.organizations.filter((o) => o.kind === 'organization');
  return (
    <div className="page">
      <div className="page-head">
      <div className="kicker">Organizations</div>
      <h1>Four organizations, not one model</h1>
      </div>
      <p className="muted" style={{ maxWidth: '70ch' }}>Cosa Nostra, the Camorra, the 'Ndrangheta and the Sacra Corona Unita developed differently and are organised differently. Each is represented in its own terms. Cosa Nostra has been researched furthest; the others are in progress.</p>
      <div className="grid cols-2" style={{ marginTop: '1.5rem' }}>
        {top.map((o) => {
          const subs = g.organizations.filter((x) => x.parent === o.id);
          return (
            <div key={o.id} className="card">
              <div className="kicker">{o.nativeName} · {o.region}</div>
              <Link to={`/organizations/${o.id}`}><h2 style={{ margin: '.3rem 0' }}>{o.name}</h2></Link>
              <p className="small muted">{STRUCTURE[o.structure ?? 'unresearched']}</p>
              <p className="small">{o.summary}</p>
              {subs.length > 0 && <ul className="list">{subs.map((s) => <li key={s.id}><Link to={`/organizations/${s.id}`}><span className="t">{s.name}</span><span className="d">{KIND[s.kind]}</span></Link></li>)}</ul>}
            </div>
          );
        })}
      </div>
      <div className="section-title"><h2>Institutions</h2></div>
      <ul className="list">{g.organizations.filter((o) => o.kind === 'institution').map((o) => <li key={o.id}><Link to={`/organizations/${o.id}`}><span className="t">{o.name}</span><span className="d">{o.nativeName}</span></Link></li>)}</ul>
    </div>
  );
}

export function OrgPage() {
  const { id } = useParams(); const g = useGraph();
  const o = id ? g.org.get(id) : undefined;
  if (!o) return <div className="page"><h1>No such organization</h1></div>;
  const parent = o.parent ? g.org.get(o.parent) : null;
  const subs = g.organizations.filter((x) => x.parent === o.id);
  const rels = (g.relsOf.get(o.id) || []);
  const positions = rels.filter((r) => r.category === 'hierarchy' && r.to === o.id).sort((a, b) => (a.start ? dateLo(a.start.date) : '9999').localeCompare(b.start ? dateLo(b.start.date) : '9999'));
  const succession = rels.filter((r) => r.category === 'succession' && r.org === o.id).sort((a, b) => (a.start ? dateLo(a.start.date) : '').localeCompare(b.start ? dateLo(b.start.date) : ''));
  const other = rels.filter((r) => r.category === 'association' && (r.to === o.id || r.from === o.id));
  const events = [...new Set([...(g.eventsOf.get(o.id) || []), ...subs.flatMap((s) => g.eventsOf.get(s.id) || [])])];
  const notStarted = o.research === 'not-started';
  return (
    <div className="page">
      <div className="kicker"><Link to="/organizations">Organizations</Link>{parent && <> / <Link to={`/organizations/${parent.id}`}>{parent.name}</Link></>} / {o.kind === 'family' && o.parent === 'camorra' ? 'Clan' : o.kind === 'family' && o.parent === 'ndrangheta' ? '’Ndrina' : KIND[o.kind]}</div>
      <h1>{o.name}</h1>
      {o.nativeName && o.nativeName !== o.name && <p className="muted" style={{ marginTop: '-.4rem', fontStyle: 'italic' }}>{o.nativeName}</p>}
      {notStarted && <div className="notice warn">This organization has not been researched yet. No people, hierarchies or events are shown, rather than placeholders or assumptions. It is scheduled for Phase 4.</div>}
      <p className="lede">{o.summary}</p>
      {o.structureNote && <div className="notice">{o.structureNote}</div>}
      {o.evidence.length > 0 && <p style={{ marginTop: '.8rem' }}><Badge c="corroborated" short rec={{ title: o.name, evidence: o.evidence }} /> <span className="small muted">Sources for this description</span></p>}
      {o.seat && <p className="small">Associated place: <Link className="link" to={`/explore/place/${o.seat}`}>{g.loc.get(o.seat)?.name}</Link></p>}

      {g.profile.get(o.id) && <OrgProfile profile={g.profile.get(o.id)!} name={o.name} />}

      {o.id === 'cosa-nostra' && <CosaNostraStructure />}
      {o.id === 'camorra' && <CamorraStructure />}
      {o.id === 'ndrangheta' && <NdranghetaStructure />}
      {subs.length > 0 && !['camorra', 'ndrangheta'].includes(o.id) && <><div className="section-title"><h2>Units</h2></div>
        <div className="grid cols-3">{subs.map((s) => <Link key={s.id} to={`/organizations/${s.id}`} className="card"><div className="kicker">{KIND[s.kind]}</div><h3>{s.name}</h3><div className="small muted">{(g.peopleOfOrg.get(s.id)?.size ?? 0)} people</div></Link>)}</div></>}

      {o.kind !== 'institution' && o.kind !== 'organization' && <OrgChart orgId={o.id} kind={o.kind} root={parent?.id ?? o.parent} />}
      {(o.kind === 'institution' || o.kind === 'organization') && positions.length > 0 && <><div className="section-title"><h2>Documented positions</h2><span className="small muted">time-bounded, each with its own evidence</span></div>
        <RelationshipList rels={positions} self={o.id} /></>}
      {succession.length > 0 && <><div className="section-title"><h2>Succession</h2></div>
        <table className="tbl stack"><tbody>{succession.map((r) => (
          <tr key={r.id}><td className="grow"><Link className="link" to={`/people/${r.from}`}>{g.name(r.from)}</Link> → <Link className="link" to={`/people/${r.to}`}>{g.name(r.to)}</Link>{r.dispute && <div className="small" style={{ color: 'var(--c-alleged)' }}>Disputed: {r.dispute}</div>}</td>
            <td className="mono small muted meta">{r.start?.date ?? '?'}</td>
            <td className="end2" style={{ textAlign: 'right' }}><Badge c={r.classification} short rec={{ title: `${g.name(r.from)} → ${g.name(r.to)}`, evidence: r.evidence, notes: r.notes, dispute: r.dispute }} /></td></tr>))}</tbody></table></>}
      {other.length > 0 && <><div className="section-title"><h2>Cooperation with the authorities</h2></div><RelationshipList rels={other} self={o.id} /></>}
      {events.length > 0 && <><div className="section-title"><h2>Events</h2></div><EventList events={events} /></>}
      {!notStarted && <p style={{ marginTop: '1.5rem' }}><Link className="link" to={`/network?org=${o.id}`}>View this organization in the relationship graph →</Link></p>}
    </div>
  );
}
