import { useGraph } from '../data/store';
/** Small thumbnail for lists; neutral initials when no licensed photograph exists. */
export function Face({ id }: { id: string }) {
  const g = useGraph(); const p = g.person.get(id); if (!p) return null;
  const m = p.image ? g.mediaById.get(p.image) : null;
  if (m) return <img className="face" src={m.url} alt="" loading="lazy" style={{ objectPosition: m.focus }} />;
  return <span className="face ph" aria-hidden>{p.name.split(' ').map((w) => w[0]).slice(0, 2).join('')}</span>;
}
