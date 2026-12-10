import { useMemo, useState } from 'react';
import { Link, useParams } from 'react-router-dom';
import { useGraph } from '../data/store';
import { Portrait } from '../components/Portrait';
import { Badge, useEvidence } from '../components/Evidence';
import { FactList, RelationshipList, EventList, EntityLink } from '../components/bits';
import { fmtDate, yearOf } from '../data/dates';
import { CATEGORY_LABEL, CAT_LABEL } from '../data/labels';
import type { RelCategory } from '../data/types';

export function People() {
  const g = useGraph();
  const [q, setQ] = useState(''); const [cat, setCat] = useState('all'); const [org, setOrg] = useState('all'); const [sort, setSort] = useState('name'); const [photo, setPhoto] = useState(false);
  const list = useMemo(() => {
    const s = q.trim().toLowerCase();
    return g.people.filter((p) => (cat === 'all' || p.category === cat) && (org === 'all' || p.orgs.includes(org)) && (!photo || !!p.image)
      && (!s || [p.name, p.fullName, p.role, ...p.aliases.map((a) => a.name)].join(' ').toLowerCase().includes(s)))
      .sort((a, b) => sort === 'born' ? (a.born?.date ?? '9999').localeCompare(b.born?.date ?? '9999') : a.name.split(' ').slice(-1)[0].localeCompare(b.name.split(' ').slice(-1)[0]));
  }, [g, q, cat, org, sort, photo]);
  const cats = [...new Set(g.people.map((p) => p.category))];
  return (
    <div className="page wide">
      <div className="kicker">The dossier archive</div>
      <h1>People</h1>
      <p className="muted" style={{ maxWidth: '70ch' }}>Mafia figures, cooperating witnesses, and the magistrates, officers and victims whose stories are bound up with them. A photograph appears only when its licence and provenance are recorded: public-domain or openly licensed files from Wikimedia Commons, each credited on the dossier. Where no such image exists, a neutral placeholder is shown.</p>
      <div className="toolbar">
        <input className="field" placeholder="Filter by name or alias" value={q} onChange={(e) => setQ(e.target.value)} />
        <select className="field" value={cat} onChange={(e) => setCat(e.target.value)}><option value="all">All roles</option>{cats.map((c) => <option key={c} value={c}>{CATEGORY_LABEL[c] ?? c}</option>)}</select>
        <select className="field" value={org} onChange={(e) => setOrg(e.target.value)}><option value="all">All affiliations</option>{g.organizations.filter((o) => g.peopleOfOrg.has(o.id)).map((o) => <option key={o.id} value={o.id}>{o.name}</option>)}</select>
        <select className="field" value={sort} onChange={(e) => setSort(e.target.value)}><option value="name">Sort: surname</option><option value="born">Sort: birth</option></select>
        <button className={`chip ${photo ? 'on' : ''}`} onClick={() => setPhoto(!photo)}>With photograph ({g.people.filter((x) => x.image).length})</button>
        <span className="small muted">{list.length} records</span>
      </div>
      <div className="mugs">
        {list.map((p) => (
          <Link key={p.id} to={`/people/${p.id}`} className="mug">
            <Portrait p={p} />
            <div className="n">{p.name}</div>
            <div className="r">{p.role}</div>
            <div className="y">{p.born?.date ? yearOf(p.born.date) : '?'} – {p.died?.date ? yearOf(p.died.date) : p.died ? '?' : ''}</div>
          </Link>
        ))}
      </div>
    </div>
  );
}

const CATS: RelCategory[] = ['family', 'hierarchy', 'association', 'succession'];

export function PersonPage() {
  const { id } = useParams(); const g = useGraph(); const open = useEvidence();
  const p = id ? g.person.get(id) : undefined;
  if (!p) return <div className="page"><h1>No such record</h1><p>This person is not in the archive. OMERTÀ only includes people with an identifiable historical record.</p></div>;
  const rels = g.relsOf.get(p.id) || [];
  const events = g.eventsOf.get(p.id) || [];
  const cases = g.casefiles.filter((c) => c.people.includes(p.id));
  const life = (k: 'born' | 'died') => {
    const e = p[k];
    if (!e) return <span className="muted">{k === 'died' ? 'No death recorded' : 'Not established'}</span>;
    return <>
      {fmtDate(e.date)}{e.place ? <>, <EntityLink id={e.place} /></> : ''}
      {' '}<button className="small" style={{ color: '#8e2a2a', textDecoration: 'underline' }} onClick={() => open({ title: `${p.name}: ${k === 'born' ? 'birth' : 'death'}`, evidence: e.evidence, notes: e.circumstances })}>source</button>
      {e.circumstances && <div className="small" style={{ color: '#5b4c3a' }}>{e.circumstances}</div>}
    </>;
  };
  return (
    <div className="page wide">
      <div className="kicker"><Link to="/people">People</Link> / Dossier</div>
      <div className="dossier" style={{ marginTop: '1rem' }}>
        <div>
          <div className="folder">
            <Portrait p={p} caption />
            <div className="kicker" style={{ marginTop: '.8rem' }}>File no. {p.id.toUpperCase().replace(/-/g, '·')}</div>
            <dl className="dl">
              <dt>Born</dt><dd>{life('born')}</dd>
              <dt>Died</dt><dd>{life('died')}</dd>
              <dt>Category</dt><dd>{CATEGORY_LABEL[p.category] ?? p.category}</dd>
              {p.orgs.length > 0 && <><dt>Affiliations</dt><dd>{p.orgs.map((o, i) => <span key={o}>{i ? ', ' : ''}<EntityLink id={o} /></span>)}</dd></>}
            </dl>
            <div className="stamp">{p.research.status === 'tertiary-index' ? 'Primary sources pending' : 'Reviewed'}</div>
          </div>
          <p style={{ marginTop: '1rem' }}><Link className="link small" to={`/network?focus=${p.id}`}>Open in relationship graph →</Link></p>
        </div>
        <div>
          <div className="kicker">{p.role}</div>
          <h1>{p.name}</h1>
          {p.fullName && p.fullName !== p.name && <p className="muted" style={{ marginTop: '-.4rem' }}>{p.fullName}</p>}
          {p.aliases.length > 0 && (
            <p className="small">Known as {p.aliases.map((a, i) => (
              <span key={a.name}>{i ? ' · ' : ''}<button style={{ fontFamily: 'var(--serif)', fontStyle: 'italic', fontSize: '1.05rem', color: 'var(--paper-2)' }} onClick={() => open({ title: `Alias: ${a.name}`, subtitle: a.gloss, evidence: a.evidence })}>“{a.name}”</button>{a.gloss && <span className="muted"> ({a.gloss})</span>}</span>
            ))}</p>
          )}
          <p style={{ fontFamily: 'var(--serif)', fontSize: '1.25rem', lineHeight: 1.55, maxWidth: '62ch' }}>{p.summary}</p>
          <p className="small muted">The summary above is an editorial digest of the sourced entries below. Select any badge to see the evidence for it.</p>

          {p.conflicts && p.conflicts.length > 0 && (
            <div className="notice warn" style={{ margin: '1rem 0' }}><b>Conflicting or uncertain information</b>
              <ul style={{ margin: '.3rem 0 0', paddingLeft: '1.1rem' }}>{p.conflicts.map((c, i) => <li key={i}>{c}</li>)}</ul></div>
          )}

          <div className="section-title"><h2>Chronology</h2><span className="small muted">{p.facts.length} entries</span></div>
          {p.facts.length ? <FactList facts={p.facts} title={p.name} /> : <p className="muted">No dated entries yet.</p>}

          {CATS.map((c) => {
            const rs = rels.filter((r) => r.category === c);
            return rs.length ? <div key={c}><div className="section-title"><h2>{CAT_LABEL[c]}</h2><span className="small muted">{rs.length}</span></div><RelationshipList rels={rs} self={p.id} /></div> : null;
          })}

          <div className="section-title"><h2>Events</h2></div>
          <EventList events={events} />
          {cases.length > 0 && <><div className="section-title"><h2>Case files</h2></div>
            <ul className="list">{cases.map((c) => <li key={c.id}><Link to={`/cases/${c.id}`}><span className="t">{c.title}</span></Link></li>)}</ul></>}

          <div className="section-title"><h2>Research status</h2></div>
          <p className="small">
            <Badge c="unknown" short /> Gaps, left blank instead of guessed:
          </p>
          <ul className="small muted">{(p.research.gaps.length ? p.research.gaps : ['None noted']).map((x, i) => <li key={i}>{x}</li>)}
            {p.research.status === 'tertiary-index' && <li>The entries currently rest on encyclopedia articles and the references they cite. Primary judicial and archival sources are still to be consulted.</li>}
          </ul>
        </div>
      </div>
    </div>
  );
}
