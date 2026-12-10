import { useMemo, useState } from 'react';
import { Link, useParams } from 'react-router-dom';
import { useGraph } from '../data/store';
import { Badge } from '../components/Evidence';
import { EntityLink } from '../components/bits';
import { OrgProfile } from '../components/Profile';
import { Face } from '../components/Face';
import { fmtDate, dateLo, yearOf } from '../data/dates';
import { CLASS_SHORT } from '../data/labels';

interface Row { key: string; date: string; approx?: boolean; title: string; to: string; kind: 'event' | 'life'; type: string }

export function Timeline() {
  const g = useGraph();
  const [types, setTypes] = useState<Set<string>>(new Set()); const [life, setLife] = useState(true); const [person, setPerson] = useState('all');
  const rows = useMemo(() => {
    const r: Row[] = g.events.map((e) => ({ key: e.id, date: e.date, approx: e.approx, title: e.title, to: `/timeline/${e.id}`, kind: 'event' as const, type: e.type }));
    if (life) for (const p of g.people) {
      if (p.born?.date && p.born.date.length > 4) r.push({ key: `b-${p.id}`, date: p.born.date, title: `${p.name} born`, to: `/people/${p.id}`, kind: 'life', type: 'birth' });
      if (p.died?.date) r.push({ key: `d-${p.id}`, date: p.died.date, title: `${p.name} dies`, to: `/people/${p.id}`, kind: 'life', type: 'death' });
    }
    return r.filter((x) => (!types.size || types.has(x.type)) && (person === 'all' || (x.kind === 'event' ? g.event.get(x.key)!.participants.some((p) => p.person === person) : x.key.endsWith(person))))
      .sort((a, b) => dateLo(a.date).localeCompare(dateLo(b.date)));
  }, [g, types, life, person]);
  const allTypes = [...new Set(g.events.map((e) => e.type))];
  let lastDecade = 0;
  return (
    <div className="page">
      <div className="page-head"><div className="kicker">Power timeline</div>
      <h1>Timeline</h1>
      <p className="muted" style={{ margin: 0 }}>{g.events.length} documented events, {Math.min(...g.events.map((e) => +e.date.slice(0, 4)))}–{Math.max(...g.events.map((e) => +e.date.slice(0, 4)))}{life ? ', with births and deaths' : ''}. Dates are shown only as precisely as the sources allow. A month or a year means the exact day is not established.</p></div>
      <div className="toolbar">
        {allTypes.map((t) => <button key={t} className={`chip ${types.has(t) ? 'on' : ''}`} onClick={() => setTypes((s) => { const n = new Set(s); if (n.has(t)) n.delete(t); else n.add(t); return n; })}>{t}</button>)}
        <button className={`chip ${life ? 'on' : ''}`} onClick={() => setLife(!life)}>births & deaths</button>
        <select className="field" value={person} onChange={(e) => setPerson(e.target.value)}><option value="all">Everyone</option>{[...g.people].sort((a, b) => a.name.localeCompare(b.name)).map((p) => <option key={p.id} value={p.id}>{p.name}</option>)}</select>
      </div>
      <div className="tl">
        {rows.map((r) => {
          const dec = Math.floor(yearOf(r.date)! / 10) * 10; const mark = dec !== lastDecade; lastDecade = dec;
          const e = r.kind === 'event' ? g.event.get(r.key)! : null;
          return (
            <div key={r.key} className={`tl-item ${r.kind}`}>
              {mark && <div className="yr-mark">{dec}s</div>}
              <div className="tl-date">{fmtDate(r.date, r.approx)}</div>
              <Link to={r.to} style={{ fontFamily: r.kind === 'event' ? 'var(--display)' : 'var(--serif)', fontStyle: r.kind === 'life' ? 'italic' : undefined, fontSize: r.kind === 'event' ? '1.18rem' : '.95rem', color: r.kind === 'life' ? 'var(--ink-2)' : undefined }}>{r.title}</Link>
              {e && <> <span className="chip" style={{ marginLeft: '.4rem' }}>{e.type}</span> <span className={`badge b-${e.classification}`} style={{ cursor: 'default' }}>{CLASS_SHORT[e.classification]}</span></>}
            </div>
          );
        })}
      </div>
    </div>
  );
}

export function EventPage() {
  const { id } = useParams(); const g = useGraph();
  const e = id ? g.event.get(id) : undefined;
  if (!e) return <div className="page"><h1>No such event</h1></div>;
  const cases = g.casefiles.filter((c) => c.events.includes(e.id));
  return (
    <div className="page">
      <div className="kicker"><Link to="/timeline">Timeline</Link> / {e.type}</div>
      <h1>{e.title}</h1>
      <p className="mono" style={{ color: 'var(--burgundy)' }}>{fmtDate(e.date, e.approx)}{e.endDate ? ` – ${fmtDate(e.endDate)}` : ''}{e.location ? <> · <EntityLink id={e.location} /></> : ' · place not established'}</p>
      <p><Badge c={e.classification} rec={{ title: e.title, evidence: e.evidence, finding: e.finding, notes: e.notes }} /></p>
      <p className="lede">{e.summary}</p>
      {e.finding && <div className="notice"><b>Finding:</b> {e.finding}</div>}
      {e.notes && <div className="notice warn" style={{ marginTop: '.6rem' }}><b>Research note:</b> {e.notes}</div>}
      {g.story.get(e.id) && <OrgProfile profile={g.story.get(e.id)!} name={e.title} heading="The full account" sideToc={false} />}
      {e.participants.length > 0 && <>
        <div className="section-title"><h2>People and their documented roles</h2></div>
        <table className="tbl stack"><tbody>{e.participants.map((p) => (
          <tr key={p.person}><td className="lead"><span className="who"><Face id={p.person} /><EntityLink id={p.person} /></span></td><td className="small grow">{p.role}{p.note && <div className="muted">{p.note}</div>}</td>
            <td className="end" style={{ textAlign: 'right' }}><Badge c={p.classification} short rec={{ title: `${g.name(p.person)}: ${p.role}`, subtitle: e.title, evidence: p.evidence ?? e.evidence, finding: p.classification === 'judicial' ? e.finding : undefined, notes: p.note }} /></td></tr>
        ))}</tbody></table>
        <p className="small muted">A role shown as “alleged” has not been established by a court or by corroborated sources. It is reported, not proven.</p>
      </>}
      {e.orgs.length > 0 && <p className="small">Organizations: {e.orgs.map((o, i) => <span key={o}>{i ? ', ' : ''}<EntityLink id={o} /></span>)}</p>}
      {cases.length > 0 && <p className="small">In case files: {cases.map((c, i) => <span key={c.id}>{i ? ', ' : ''}<Link className="link" to={`/cases/${c.id}`}>{c.title}</Link></span>)}</p>}
    </div>
  );
}
