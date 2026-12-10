import { createContext, useContext } from 'react';
import type { Dataset, Person, Organization, Location, HistEvent, Relationship, Source, CaseFile, Media, Profile } from './types';

export interface Graph extends Dataset {
  person: Map<string, Person>; org: Map<string, Organization>; loc: Map<string, Location>; event: Map<string, HistEvent>;
  source: Map<string, Source>; casefile: Map<string, CaseFile>; profile: Map<string, Profile>; bio: Map<string, Profile>; story: Map<string, Profile>; media: Media[]; mediaById: Map<string, Media>;
  relsOf: Map<string, Relationship[]>; eventsOf: Map<string, HistEvent[]>; eventsAt: Map<string, HistEvent[]>;
  peopleOfOrg: Map<string, Set<string>>; citedBy: Map<string, { kind: string; id: string; label: string }[]>;
  name: (id: string) => string;
}

const FILES = ['sources', 'people', 'organizations', 'locations', 'events', 'relationships', 'casefiles', 'glossary', 'media', 'profiles'] as const;

export async function loadDataset(base = `${import.meta.env.BASE_URL}data/`): Promise<Dataset> {
  // Data is fetched at runtime (not bundled) so corrections can be published without rebuilding the app.
  const entries = await Promise.all(FILES.map(async (f) => {
    const r = await fetch(`${base}${f}.json`, { cache: 'no-cache' });
    if (!r.ok) throw new Error(`Could not load ${f}.json (${r.status})`);
    return [f, await r.json()] as const;
  }));
  return Object.fromEntries(entries) as unknown as Dataset;
}

const push = <K, V>(m: Map<K, V[]>, k: K, v: V) => { const a = m.get(k); if (a) a.push(v); else m.set(k, [v]); };

export function buildGraph(d: Dataset): Graph {
  const byId = <T extends { id: string }>(a: T[]) => new Map(a.map((x) => [x.id, x]));
  const person = byId(d.people), org = byId(d.organizations), loc = byId(d.locations), event = byId(d.events);
  const source = byId(d.sources), casefile = byId(d.casefiles), mediaById = byId(d.media);
  const relsOf = new Map<string, Relationship[]>();
  for (const r of d.relationships) { push(relsOf, r.from, r); push(relsOf, r.to, r); if (r.org && r.org !== r.to) push(relsOf, r.org, r); }
  const eventsOf = new Map<string, HistEvent[]>(); const eventsAt = new Map<string, HistEvent[]>();
  for (const e of d.events) {
    for (const p of e.participants) push(eventsOf, p.person, e);
    for (const o of e.orgs) push(eventsOf, o, e);
    if (e.location) {
      push(eventsAt, e.location, e);
      const parent = loc.get(e.location)?.within; if (parent) push(eventsAt, parent, e);
    }
  }
  const peopleOfOrg = new Map<string, Set<string>>();
  for (const p of d.people) for (const o of p.orgs) { if (!peopleOfOrg.has(o)) peopleOfOrg.set(o, new Set()); peopleOfOrg.get(o)!.add(p.id); }
  const citedBy = new Map<string, { kind: string; id: string; label: string }[]>();
  const cite = (ev: { source: string }[] | undefined, kind: string, id: string, label: string) => {
    for (const e of ev || []) { const arr = citedBy.get(e.source) || []; if (!arr.some((x) => x.id === id && x.kind === kind)) arr.push({ kind, id, label }); citedBy.set(e.source, arr); }
  };
  for (const p of d.people) {
    cite(p.born?.evidence, 'person', p.id, p.name); cite(p.died?.evidence, 'person', p.id, p.name);
    p.facts.forEach((f) => cite(f.evidence, 'person', p.id, p.name)); p.aliases.forEach((a) => cite(a.evidence, 'person', p.id, p.name));
  }
  for (const e of d.events) cite(e.evidence, 'event', e.id, e.title);
  for (const o of d.organizations) cite(o.evidence, 'org', o.id, o.name);
  for (const c of d.casefiles) c.sections.forEach((s) => cite(s.evidence, 'casefile', c.id, c.title));
  const profile = new Map((d.profiles || []).filter((p) => p.org).map((p) => [p.org as string, p]));
  const bio = new Map((d.profiles || []).filter((p) => p.person).map((p) => [p.person as string, p]));
  const story = new Map((d.profiles || []).filter((p) => p.event).map((p) => [p.event as string, p]));
  const name = (id: string) => person.get(id)?.name ?? org.get(id)?.name ?? loc.get(id)?.name ?? event.get(id)?.title ?? id;
  for (const r of d.relationships) cite(r.evidence, 'relationship', r.id, `${name(r.from)} — ${name(r.to)}`);
  for (const p of d.profiles || []) p.sections.forEach((s) => s.paragraphs.forEach((x) => p.org ? cite(x.evidence, 'org', p.org, `${name(p.org)} — profile`) : p.event ? cite(x.evidence, 'event', p.event, `${name(p.event)} — full account`) : cite(x.evidence, 'person', p.person as string, `${name(p.person as string)} — life story`)));
  return { ...d, person, org, loc, event, source, casefile, profile, bio, story, mediaById, relsOf, eventsOf, eventsAt, peopleOfOrg, citedBy, name };
}

export const GraphContext = createContext<Graph | null>(null);
export function useGraph(): Graph { const g = useContext(GraphContext); if (!g) throw new Error('Graph not loaded'); return g; }
