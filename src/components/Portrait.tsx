import type { Person } from '../data/types';
import { useGraph } from '../data/store';

/** Shows an authentic archival image only when one with recorded provenance and rights exists; otherwise a neutral placeholder. */
export function Portrait({ p, caption = false }: { p: Person; caption?: boolean }) {
  const g = useGraph();
  const m = p.image ? g.mediaById.get(p.image) : null;
  if (m) return (
    <figure style={{ margin: 0 }}>
      <div className="portrait has-img"><img src={m.url} alt={`${p.name}${m.caption ? `: ${m.caption}` : ''}`} loading="lazy" decoding="async" style={{ objectPosition: m.focus ?? '50% 30%' }} /></div>
      {caption && <figcaption className="photo-credit">
        {m.caption && <div>{m.caption}.</div>}
        <div>{m.credit} · {m.licenseUrl ? <a href={m.licenseUrl} target="_blank" rel="noreferrer noopener">{m.license}</a> : m.license} · {m.commonsPage ? <a href={m.commonsPage} target="_blank" rel="noreferrer noopener">Wikimedia Commons</a> : 'source on file'}</div>
      </figcaption>}
    </figure>
  );
  const initials = p.name.split(' ').map((w) => w[0]).slice(0, 2).join('');
  return (
    <div className="portrait" aria-label="No licensed photograph on file">
      <div className="ph">
        <svg width="54" height="54" viewBox="0 0 54 54" aria-hidden><rect x="1" y="1" width="52" height="52" fill="none" stroke="#6b5d4b" strokeDasharray="3 3" /><text x="27" y="34" textAnchor="middle" fontFamily="Georgia,serif" fontSize="20" fill="#6b5d4b">{initials}</text></svg>
        No licensed<br />photograph on file
        {caption && p.externalImage && <div style={{ marginTop: '.7rem', textTransform: 'none', letterSpacing: 0, fontFamily: 'var(--sans)', fontSize: '.72rem' }}>
          <a href={p.externalImage.url} target="_blank" rel="noreferrer noopener" style={{ color: '#8e2a2a', borderBottom: '1px solid rgba(142,42,42,.3)' }}>View image at {p.externalImage.label} ↗</a>
          <div style={{ marginTop: '.3rem' }}>{p.externalImage.note}</div></div>}
      </div>
    </div>
  );
}
