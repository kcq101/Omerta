import { Link } from 'react-router-dom';
import { useGraph } from '../data/store';
import type { Fact, HistEvent, Relationship } from '../data/types';
import { Badge } from './Evidence';
import { fmtDate, dateLo } from '../data/dates';
import { REL_LABEL, CAT_COLOR } from '../data/labels';

export function EntityLink({ id }: { id: string }) {
  const g = useGraph();
  if (g.person.has(id)) return <Link className="link" to={`/people/${id}`}>{g.person.get(id)!.name}</Link>;
  if (g.org.has(id)) return <Link className="link" to={`/organizations/${id}`}>{g.org.get(id)!.name}</Link>;
  if (g.loc.has(id)) return <Link className="link" to={`/explore/place/${id}`}>{g.loc.get(id)!.name}</Link>;
  return <span>{id}</span>;
}

export function FactList({ facts, title }: { facts: Fact[]; title: string }) {
  const g = useGraph();
  const sorted = [...facts].sort((a, b) => (a.date ? dateLo(a.date) : '9999').localeCompare(b.date ? dateLo(b.date) : '9999'));
  return (
    <ul className="facts">
      {sorted.map((f, i) => (
        <li key={i}>
          <div className="date">{f.date ? fmtDate(f.date, f.approx) : 'Date not established'}</div>
          <div>{f.text} <Badge c={f.classification} short rec={{ title, subtitle: f.text, evidence: f.evidence, finding: f.finding }} /></div>
          {f.finding && <div className="finding">Finding: {f.finding}</div>}
          {f.event && g.event.has(f.event) && <div className="small"><Link className="link" to={`/timeline/${f.event}`}>Event record: {g.event.get(f.event)!.title}</Link></div>}
        </li>
      ))}
    </ul>
  );
}

export function relPeriod(r: Relationship) {
  const s = r.start ? fmtDate(r.start.date, r.start.approx) : null; const e = r.end ? fmtDate(r.end.date, r.end.approx) : null;
  if (!s && !e) return 'Dates not established';
  return `${s ?? '?'} – ${e ?? '?'}`;
}

export function RelationshipList({ rels, self }: { rels: Relationship[]; self: string }) {
  const g = useGraph();
  if (!rels.length) return <p className="muted small">None recorded.</p>;
  return (
    <table className="tbl stack">
      <tbody>
        {rels.map((r) => {
          const other = r.from === self ? r.to : r.from;
          let label = REL_LABEL[r.type] || r.type;
          if (r.type === 'parent') label = r.from === self ? 'Parent of' : 'Child of';
          if (r.type === 'succeeded') label = r.from === self ? 'Succeeded by' : 'Succeeded';
          if (r.type === 'mentor') label = r.from === self ? 'Mentor of' : 'Mentored by';
          if (r.category === 'hierarchy') label = r.role || label;
          return (
            <tr key={r.id} style={{ ['--cat' as string]: CAT_COLOR[r.category], ['--cat-pad' as string]: '.6rem' } as React.CSSProperties}>
              <td className="strip" style={{ width: 6, padding: 0, background: CAT_COLOR[r.category] }} />
              <td className="grow"><span className="small muted">{label}{r.org && r.org !== other ? ` · ${g.name(r.org)}` : ''}</span><br /><EntityLink id={other} /></td>
              <td className="mono small muted meta">{relPeriod(r)}</td>
              <td className="end2" style={{ textAlign: 'right' }}><Badge c={r.classification} short rec={{ title: `${g.name(r.from)} — ${g.name(r.to)}`, subtitle: `${label} · ${relPeriod(r)}`, evidence: r.evidence, notes: r.notes, dispute: r.dispute }} /></td>
            </tr>
          );
        })}
      </tbody>
    </table>
  );
}

export function EventList({ events }: { events: HistEvent[] }) {
  const sorted = [...events].sort((a, b) => dateLo(a.date).localeCompare(dateLo(b.date)));
  if (!sorted.length) return <p className="muted small">None recorded.</p>;
  return (
    <ul className="list">
      {sorted.map((e) => <li key={e.id}><Link to={`/timeline/${e.id}`}><span className="t">{e.title}</span><span className="d">{fmtDate(e.date, e.approx)}</span></Link></li>)}
    </ul>
  );
}
