import type { Person } from '../data/types';
import { useGraph } from '../data/store';

/** Shows an authentic archival image only when one with recorded provenance and rights exists; otherwise a neutral placeholder. */
export function Portrait({ p }: { p: Person }) {
  const g = useGraph();
  const m = p.image ? g.mediaById.get(p.image) : null;
  if (m) return (
    <figure style={{ margin: 0 }}>
      <div className="portrait"><img src={m.url} alt={`${p.name}${m.caption ? `: ${m.caption}` : ''}`} loading="lazy" /></div>
      <figcaption className="small" style={{ color: '#6b5d4b', marginTop: '.3rem' }}>{m.credit} · {m.license}</figcaption>
    </figure>
  );
  const initials = p.name.split(' ').map((w) => w[0]).slice(0, 2).join('');
  return (
    <div className="portrait" aria-label="No authenticated photograph on file">
      <div className="ph">
        <svg width="54" height="54" viewBox="0 0 54 54" aria-hidden><rect x="1" y="1" width="52" height="52" fill="none" stroke="#6b5d4b" strokeDasharray="3 3" /><text x="27" y="34" textAnchor="middle" fontFamily="Georgia,serif" fontSize="20" fill="#6b5d4b">{initials}</text></svg>
        No authenticated<br />photograph on file
      </div>
    </div>
  );
}
