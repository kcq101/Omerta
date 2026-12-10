import { Link } from 'react-router-dom';
import type { Profile as ProfileT, ProfileParagraph } from '../data/types';
import { useGraph } from '../data/store';
import { useEvidence } from './Evidence';
import { CLASS_LABEL } from '../data/labels';

/** Renders "{{id|label}}" as links to the person, organization, event or place. */
function Rich({ text }: { text: string }) {
  const g = useGraph();
  const parts = text.split(/(\{\{[^|}]+\|[^}]+\}\})/g);
  return <>{parts.map((p, i) => {
    const m = p.match(/^\{\{([^|}]+)\|([^}]+)\}\}$/);
    if (!m) return <span key={i}>{p}</span>;
    const [, id, label] = m;
    const to = g.person.has(id) ? `/people/${id}` : g.org.has(id) ? `/organizations/${id}` : g.event.has(id) ? `/timeline?event=${id}` : `/explore/place/${id}`;
    return <Link key={i} className="link" to={to}>{label}</Link>;
  })}</>;
}

function Para({ p, n, title }: { p: ProfileParagraph; n: number; title: string }) {
  const open = useEvidence();
  const c = p.classification ?? 'corroborated';
  return (
    <p className="prof-p">
      <Rich text={p.text} />
      <button className={`cite b-${c}`} title={`${CLASS_LABEL[c]}: ${p.evidence.length} source${p.evidence.length === 1 ? '' : 's'}`}
        onClick={() => open({ title, subtitle: `Paragraph ${n}`, classification: c, evidence: p.evidence, notes: p.note })}>
        {n}
      </button>
    </p>
  );
}

export function OrgProfile({ profile, name, heading = 'Profile', sideToc = true }: { profile: ProfileT; name: string; heading?: string; sideToc?: boolean }) {
  const words = profile.sections.reduce((a, s) => a + s.paragraphs.reduce((b, p) => b + p.text.split(/\s+/).length, 0), 0);
  let n = 0;
  return (
    <section className="profile">
      <div className="section-title"><h2>{heading}</h2><span className="small muted">{words.toLocaleString()} words · about {Math.max(1, Math.round(words / 230))} min read · every paragraph sourced</span></div>
      {profile.dek && <p className="prof-dek">{profile.dek}</p>}
      <div className={sideToc ? 'prof-wrap' : 'prof-wrap one'}>
        {profile.sections.length > 2 && (
          <nav className={sideToc ? 'prof-toc' : 'prof-toc inline'} aria-label="Contents">
            <div className="kicker">Contents</div>
            <ol>{profile.sections.map((s) => <li key={s.id}><a href={`#prof-${s.id}`} onClick={(e) => { e.preventDefault(); document.getElementById(`prof-${s.id}`)?.scrollIntoView({ behavior: 'smooth', block: 'start' }); }}>{s.heading}</a></li>)}</ol>
          </nav>
        )}
        <div className="prof-body">
          {profile.sections.map((s) => (
            <div key={s.id} id={`prof-${s.id}`} className="prof-sec">
              <h3>{s.heading}</h3>
              {s.paragraphs.map((p, i) => { n += 1; return <Para key={i} p={p} n={n} title={`${name}: ${s.heading}`} />; })}
            </div>
          ))}
          <p className="small muted prof-foot">Numbered markers open the sources behind each paragraph. Most of this text rests on English Wikipedia articles and the books, newspapers and court records they cite; where a sentence in those articles had no footnote, the source note says so. Updated {profile.updated}.</p>
        </div>
      </div>
    </section>
  );
}
