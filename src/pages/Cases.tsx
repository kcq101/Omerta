import { Link, useParams } from 'react-router-dom';
import { useGraph } from '../data/store';
import { Badge } from '../components/Evidence';
import { EventList, EntityLink } from '../components/bits';
import { Portrait } from '../components/Portrait';

export function Cases() {
  const g = useGraph();
  return (
    <div className="page">
      <div className="page-head"><div className="kicker">The case files</div>
      <h1>Stories from the record</h1>
      <p className="muted" style={{ maxWidth: '68ch', margin: 0 }}>Curated narratives built only from sourced claims. There is no invented dialogue and there are no reconstructed scenes. Every paragraph carries its evidence, and open questions are marked as open.</p></div>
      <div className="grid cols-3" style={{ marginTop: '1.5rem' }}>
        {g.casefiles.map((c, i) => (
          <Link key={c.id} to={`/cases/${c.id}`} className="casecard">
            <div><div className="kicker">Case file {i + 1}</div><h3 style={{ marginTop: '.5rem' }}>{c.title}</h3><p className="dek" style={{ margin: 0 }}>{c.dek}</p></div>
            <div className="meta">{c.people.length} people · {c.events.length} events · {c.sections.length} sections</div>
          </Link>
        ))}
      </div>
      <p className="small muted" style={{ marginTop: '2rem' }}>In research: the historical development of the Camorra, the family structure of the 'Ndrangheta, and the evolution of Italian-American organized crime.</p>
    </div>
  );
}

export function CasePage() {
  const { id } = useParams(); const g = useGraph();
  const c = id ? g.casefile.get(id) : undefined;
  if (!c) return <div className="page"><h1>No such case file</h1></div>;
  return (
    <div className="page wide">
      <div className="case-hero">
        <div className="kicker"><Link to="/cases">The case files</Link><span aria-hidden>·</span><span>{c.sections.length} sections · {c.events.length} events</span></div>
        <h1>{c.title}</h1>
        <p className="dek">{c.dek}</p>
      </div>
      <div className="case-body">
        <article className="prose">
          {c.sections.map((s, i) => (
            <section key={i}>
              <h2>{s.heading}</h2>
              <p>{s.body}</p>
              <div className="ev-row">
                <Badge c="corroborated" short rec={{ title: s.heading, subtitle: c.title, evidence: s.evidence, notes: s.note }} />
                <span className="small muted">{s.evidence.length} source{s.evidence.length === 1 ? '' : 's'} for this section{s.note ? ` · ${s.note}` : ''}</span>
              </div>
            </section>
          ))}
          <p className="prose-foot">The section badges open the sources. The classification of each individual claim appears on the linked person and event records.</p>
        </article>
        <aside className="case-side">
          <div className="section-title" style={{ marginTop: 0 }}><h3>People in this file</h3></div>
          <div className="mugs" style={{ gridTemplateColumns: 'repeat(auto-fill, minmax(110px, 1fr))', marginTop: '.6rem' }}>
            {c.people.map((p) => { const P = g.person.get(p)!; return <Link key={p} to={`/people/${p}`} className="mug"><Portrait p={P} /><div className="n" style={{ fontSize: '.95rem' }}>{P.name}</div></Link>; })}
          </div>
          <div className="section-title"><h3>Chronology</h3></div>
          <EventList events={c.events.map((e) => g.event.get(e)!).filter(Boolean)} />
          <div className="section-title"><h3>Places & organizations</h3></div>
          <p className="small">{[...c.locations, ...c.orgs].map((x, i) => <span key={x}>{i ? ' · ' : ''}<EntityLink id={x} /></span>)}</p>
          <p className="small"><Link className="link" to={`/network?focus=${c.people[0]}`}>Explore these relationships in the graph →</Link></p>
        </aside>
      </div>
    </div>
  );
}
