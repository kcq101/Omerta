import { Fragment, useEffect, useMemo, useState } from 'react';
import { Link, useLocation, useParams } from 'react-router-dom';
import { useGraph } from '../data/store';
import { CLASS_LABEL, CLASS_HELP, TIER_LABEL, REL_LABEL } from '../data/labels';
import type { Classification, EvidenceRef } from '../data/types';
import { Badge } from '../components/Evidence';

const CLASSES: Classification[] = ['judicial', 'official', 'corroborated', 'testimony', 'alleged', 'unknown'];

export function EvidenceRoom() {
  const g = useGraph();
  const [tier, setTier] = useState('all');
  const { hash } = useLocation();
  useEffect(() => { if (hash) setTimeout(() => document.getElementById(hash.slice(1))?.scrollIntoView(), 50); }, [hash]);
  const stats = useMemo(() => {
    const claims: { c: Classification; ev: EvidenceRef[] }[] = [
      ...g.people.flatMap((p) => p.facts.map((f) => ({ c: f.classification, ev: f.evidence }))),
      ...g.events.map((e) => ({ c: e.classification, ev: e.evidence })),
      ...g.relationships.map((r) => ({ c: r.classification, ev: r.evidence })),
    ];
    const byClass = Object.fromEntries(CLASSES.map((c) => [c, claims.filter((x) => x.c === c).length])) as Record<Classification, number>;
    const best = (ev: EvidenceRef[]) => ev.map((e) => g.source.get(e.source)?.tier).includes('primary') ? 'primary' : ev.map((e) => g.source.get(e.source)?.tier).includes('secondary') ? 'secondary' : 'tertiary';
    const byTier = { primary: 0, secondary: 0, tertiary: 0 } as Record<string, number>;
    claims.forEach((x) => byTier[best(x.ev)]++);
    return { total: claims.length, byClass, byTier };
  }, [g]);
  const disputes = [
    ...g.people.flatMap((p) => (p.conflicts || []).map((c) => ({ text: c, to: `/people/${p.id}`, label: p.name }))),
    ...g.relationships.filter((r) => r.dispute).map((r) => ({ text: r.dispute!, to: `/people/${g.person.has(r.from) ? r.from : r.to}`, label: `${g.name(r.from)} — ${g.name(r.to)} (${REL_LABEL[r.type] ?? r.type})` })),
    ...g.events.filter((e) => e.notes && /disput|differ|conflict/i.test(e.notes)).map((e) => ({ text: e.notes!, to: `/timeline/${e.id}`, label: e.title })),
  ];
  const sources = g.sources.filter((s) => tier === 'all' || s.tier === tier);
  return (
    <div className="page">
      <div className="page-head">
      <div className="kicker">Transparency</div>
      <h1>The Evidence Room</h1>
      </div>
      <p className="lede">OMERTÀ should show not only what it claims, but why. Every fact, event and relationship is a separate record with its own sources, a classification of what kind of evidence supports it, and an honest account of the gaps.</p>

      <div className="section-title"><h2>How evidence is classified</h2><span className="small muted">{stats.total} classified claims</span></div>
      <table className="tbl stack"><tbody>{CLASSES.map((c) => (
        <tr key={c}><td className="lead" style={{ width: '13rem' }}><span className={`badge b-${c}`} style={{ cursor: 'default' }}>{CLASS_LABEL[c]}</span></td><td className="small grow">{CLASS_HELP[c]}</td><td className="mono end" style={{ textAlign: 'right' }}>{stats.byClass[c]}</td></tr>
      ))}</tbody></table>
      <p className="small muted">The classification describes the kind of evidence (for example, a court finding). It is separate from how directly OMERTÀ has checked that evidence, which is measured next. No numerical confidence scores are used.</p>

      <div className="section-title"><h2>How directly the evidence has been checked</h2></div>
      <div className="grid cols-3">
        <div className="card"><div className="stat" style={{ color: 'var(--c-judicial)' }}>{stats.byTier.primary}</div><div className="small">claims citing at least one <b>primary</b> source consulted directly (court judgments, official records)</div></div>
        <div className="card"><div className="stat">{stats.byTier.secondary}</div><div className="small">claims whose best source is <b>secondary</b> (scholarship, journalism)</div></div>
        <div className="card"><div className="stat" style={{ color: 'var(--ink-3)' }}>{stats.byTier.tertiary}</div><div className="small">claims that so far rest on <b>tertiary references</b> (encyclopedia articles and the works they cite)</div></div>
      </div>
      <div className="notice warn" style={{ marginTop: '1rem' }}>Current state of research: most claims rest on encyclopedia articles used as a research index. Each entry records the newspaper, book or court reference the article cites, but those have not yet been consulted directly. Replacing them with primary sources (judgments, Antimafia Commission reports, DIA reports) is the main ongoing research task.</div>

      <div className="section-title"><h2>Disputed and conflicting accounts</h2><span className="small muted">{disputes.length}</span></div>
      <ul className="list">{disputes.map((d, i) => <li key={i} style={{ padding: '.6rem 0' }}><Link className="link" to={d.to}>{d.label}</Link><div className="small muted">{d.text}</div></li>)}</ul>

      <div className="section-title"><h2>Sources</h2><span className="small muted">{g.sources.length}</span></div>
      <div className="toolbar">{['all', 'primary', 'secondary', 'tertiary'].map((t) => <button key={t} className={`chip ${tier === t ? 'on' : ''}`} onClick={() => setTier(t)}>{t}</button>)}</div>
      <div className="tbl-wrap"><table className="tbl">
        <thead><tr><th>Source</th><th>Type</th><th>Cited by</th></tr></thead>
        <tbody>{sources.map((s) => (
          <tr key={s.id}><td><Link className="link" to={`/evidence/source/${s.id}`}>{s.title}</Link><div className="small muted">{[s.author, s.date].filter(Boolean).join(' · ')}</div></td>
            <td><span className={`tier ${s.tier}`}>{TIER_LABEL[s.tier]}</span> <span className="small muted">{s.kind}</span></td>
            <td className="mono small">{g.citedBy.get(s.id)?.length ?? 0} records</td></tr>
        ))}</tbody>
      </table></div>

      <div className="section-title"><h2 id="glossary">Glossary</h2></div>
      <dl className="dl glossary">
        {g.glossary.map((t) => <Fragment key={t.term}><dt>{t.term}</dt>
          <dd className="small">{t.def} {t.evidence.length > 0 && <Badge c="corroborated" short rec={{ title: t.term, evidence: t.evidence }} />}{!t.evidence.length && <span className="muted">(editorial definition)</span>}</dd></Fragment>)}
      </dl>

      <div className="section-title"><h2 id="photo-credits">Photo credits</h2><span className="small muted">{g.media.length}</span></div>
      <p className="small muted">Every photograph is credited here with its licence or public-domain status. Openly licensed and public-domain images are preferred. Italian photographs taken before 1976 are public domain in Italy as simple photographs. Where no free image exists, a small low-resolution copy is shown for identification under fair use in this non-commercial project, and will be removed on request.</p>
      <ul className="credits">{g.media.map((m) => (
        <li key={m.id}><img className="face" src={m.url} alt="" loading="lazy" style={{ objectPosition: m.focus ?? '50% 30%' }} />
          <div>{m.person ? <Link to={`/people/${m.person}`}><b>{g.name(m.person)}</b></Link> : null}{m.caption ? `${m.caption}. ` : ''}{m.credit} · {m.licenseUrl ? <a href={m.licenseUrl} target="_blank" rel="noreferrer noopener">{m.license}</a> : m.license}{m.commonsPage && <> · <a href={m.commonsPage} target="_blank" rel="noreferrer noopener">source page</a></>}{m.rights === 'fair-use' && <span className="tier" style={{ marginLeft: '.4rem' }}>fair use</span>}</div></li>
      ))}</ul>

      <div className="section-title"><h2>Corrections</h2></div>
      <p className="small">The archive is stored as plain data files, separate from the application. A correction is a change to one record: a source added, a date fixed, a classification downgraded. It is checked automatically before publication. Every relationship must cite evidence, judicial classifications must state what the court found, and no one may hold a position before birth or after death. The application loads the data at runtime, so a correction does not require rebuilding the site.</p>
    </div>
  );
}

export function SourcePage() {
  const { id } = useParams(); const g = useGraph();
  const s = id ? g.source.get(id) : undefined;
  if (!s) return <div className="page"><h1>No such source</h1></div>;
  const cited = g.citedBy.get(s.id) || [];
  const route = (k: string, i: string) => k === 'person' ? `/people/${i}` : k === 'event' ? `/timeline/${i}` : k === 'org' ? `/organizations/${i}` : k === 'casefile' ? `/cases/${i}` : null;
  return (
    <div className="page">
      <div className="kicker"><Link to="/evidence">Evidence Room</Link> / Source record</div>
      <h1 style={{ fontSize: '2.2rem' }}>{s.title}</h1>
      <p><span className={`tier ${s.tier}`}>{TIER_LABEL[s.tier]}</span> <span className="tier">{s.kind}</span> <span className="tier">{s.access === 'accessed' ? 'consulted directly' : 'cited, not consulted'}</span></p>
      <dl className="dl">
        {s.author && <><dt>Author / issuer</dt><dd>{s.author}</dd></>}
        {s.publisher && <><dt>Publisher</dt><dd>{s.publisher}</dd></>}
        {s.date && <><dt>Date</dt><dd>{s.date}</dd></>}
        {s.language && <><dt>Language</dt><dd>{s.language}</dd></>}
        {s.url && <><dt>URL</dt><dd><a className="link" href={s.url} target="_blank" rel="noreferrer noopener" style={{ wordBreak: 'break-all' }}>{s.url}</a></dd></>}
        {s.retrieved && <><dt>Retrieved</dt><dd>{s.retrieved}</dd></>}
      </dl>
      {s.notes && <div className="notice" style={{ marginTop: '1rem' }}><b>Limitations and notes:</b> {s.notes}</div>}
      <div className="section-title"><h2>Records citing this source</h2><span className="small muted">{cited.length}</span></div>
      <ul className="list">{cited.map((c) => { const to = route(c.kind, c.id); return <li key={`${c.kind}${c.id}`}>{to ? <Link to={to}><span className="t">{c.label}</span><span className="d">{c.kind}</span></Link> : <div style={{ display: 'flex', justifyContent: 'space-between', padding: '.55rem 0' }}><span className="t">{c.label}</span><span className="d">{c.kind}</span></div>}</li>; })}</ul>
    </div>
  );
}
