import { Link } from 'react-router-dom';
import { useGraph, type Graph } from '../data/store';
import { Portrait } from '../components/Portrait';
import { yearOf } from '../data/dates';
import type { Person, Profile } from '../data/types';

const GROUPS: [string, string, (p: Person) => boolean][] = [
  ['cosa-nostra', 'Cosa Nostra', (p) => p.orgs.includes('cosa-nostra')],
  ['camorra', 'Camorra', (p) => p.orgs.includes('camorra')],
  ['ndrangheta', "'Ndrangheta", (p) => p.orgs.includes('ndrangheta')],
  ['american', 'American Mafia', (p) => p.orgs.includes('american-mafia')],
  ['against', 'Those who stood against them', (p) => ['magistrate', 'law-enforcement', 'victim', 'journalist', 'politician'].includes(p.category)],
  ['other', 'Other lives', () => true],
];

export interface StoryGroup { id: string; title: string; items: { p: Person; bio: Profile; words: number }[] }

/** Life stories grouped by organization, each group in order of birth. */
export function storyGroups(g: Graph): StoryGroup[] {
  const seen = new Set<string>();
  return GROUPS.map(([id, title, test]) => {
    const items = [...g.bio.entries()].map(([pid, bio]) => ({ p: g.person.get(pid)!, bio }))
      .filter(({ p }) => p && !seen.has(p.id) && test(p))
      .sort((a, b) => (a.p.born?.date ?? '9999').localeCompare(b.p.born?.date ?? '9999'))
      .map(({ p, bio }) => { seen.add(p.id); return { p, bio, words: bio.sections.reduce((n, s) => n + s.paragraphs.reduce((m, x) => m + x.text.split(/\s+/).length, 0), 0) }; });
    return { id, title, items };
  }).filter((x) => x.items.length);
}

const life = (p: Person) => `${p.born?.date ? yearOf(p.born.date) : '?'}–${p.died?.date ? yearOf(p.died.date) : p.died ? '?' : ''}`;

export function Stories() {
  const g = useGraph();
  const groups = storyGroups(g);
  const total = groups.reduce((n, x) => n + x.items.length, 0);
  return (
    <div className="page wide">
      <div className="page-head"><div className="kicker">Long-form</div>
        <h1>Life stories</h1>
        <p className="muted" style={{ maxWidth: '72ch', margin: 0 }}>{total} lives told at length, from the bosses to the magistrates, priests and activists they killed. Each paragraph carries its sources. A story runs as long as the sources allow, and some are short because little reliable material exists. Within each group, people are ordered by birth.</p>
        <nav className="story-jump">{groups.map((x) => <a key={x.id} href={`#/stories`} onClick={(e) => { e.preventDefault(); document.getElementById(`sg-${x.id}`)?.scrollIntoView({ behavior: 'smooth' }); }}>{x.title} <span className="muted">({x.items.length})</span></a>)}</nav>
      </div>
      {groups.map((x) => (
        <section key={x.id} id={`sg-${x.id}`}>
          <div className="section-title"><h2>{x.title}</h2><span className="small muted">{x.items.length} {x.items.length === 1 ? 'story' : 'stories'}</span></div>
          <div className="story-grid">
            {x.items.map(({ p, bio, words }) => (
              <Link key={p.id} to={`/people/${p.id}`} className="story-card">
                <Portrait p={p} />
                <div className="sc-body">
                  <div className="n">{p.name}</div>
                  <div className="y mono small">{life(p)} · {words} words</div>
                  {bio.dek && <p className="dek">{bio.dek}</p>}
                </div>
              </Link>
            ))}
          </div>
        </section>
      ))}
    </div>
  );
}

/** Previous / next links shown under a life story, within its group. */
export function StoryNav({ id }: { id: string }) {
  const g = useGraph();
  const grp = storyGroups(g).find((x) => x.items.some((i) => i.p.id === id));
  if (!grp) return null;
  const i = grp.items.findIndex((x) => x.p.id === id);
  const prev = grp.items[i - 1]?.p, next = grp.items[i + 1]?.p;
  return (
    <nav className="story-nav">
      <span>{prev && <Link className="link" to={`/people/${prev.id}`}>← {prev.name}</Link>}</span>
      <Link className="link small" to="/stories">All life stories · {grp.title}</Link>
      <span style={{ textAlign: 'right' }}>{next && <Link className="link" to={`/people/${next.id}`}>{next.name} →</Link>}</span>
    </nav>
  );
}
