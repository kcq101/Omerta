import type { Person } from '../data/types';
import { initialsOf } from '../data/labels';
import { useGraph } from '../data/store';

/** Shows an authentic archival image only when one with recorded provenance and rights exists; otherwise a neutral placeholder. */
export function Portrait({ p, caption = false }: { p: Person; caption?: boolean }) {
  const g = useGraph();
  const m = p.image ? g.mediaById.get(p.image) : null;
  if (m) return (
    <figure style={{ margin: 0 }}>
      <div className="portrait has-img"><img src={m.url} alt={`${p.name}${m.caption ? `: ${m.caption}` : ''}`} loading="lazy" decoding="async" style={{ objectPosition: m.focus ?? '50% 30%' }} /></div>
      {caption && <figcaption className="photo-credit">
        <details>
          <summary>{m.caption ? `${m.caption.replace(/\.$/, '')}. ` : ''}<span className="pc-toggle">Photo credit</span></summary>
          <div className="pc-body">{m.credit} · {m.licenseUrl ? <a href={m.licenseUrl} target="_blank" rel="noreferrer noopener">{m.license}</a> : m.license} · {m.commonsPage ? <a href={m.commonsPage} target="_blank" rel="noreferrer noopener">source page</a> : 'source on file'}</div>
        </details>
      </figcaption>}
    </figure>
  );
  const initials = initialsOf(p.name);
  return (
    <div className="portrait" aria-label="No photograph on file">
      <div className="ph">
        <svg width="54" height="54" viewBox="0 0 54 54" aria-hidden><rect x="1" y="1" width="52" height="52" fill="none" stroke="currentColor" strokeOpacity=".5" strokeDasharray="3 3" /><text x="27" y="34" textAnchor="middle" fontFamily="Bodoni Moda,Georgia,serif" fontSize="20" fill="currentColor">{initials}</text></svg>
        No photograph<br />on file
        {caption && p.externalImage && <div style={{ marginTop: '.7rem', textTransform: 'none', letterSpacing: 0, fontFamily: 'var(--sans)', fontSize: '.72rem' }}>
          <a href={p.externalImage.url} target="_blank" rel="noreferrer noopener">View image at {p.externalImage.label} ↗</a>
          <div style={{ marginTop: '.3rem' }}>{p.externalImage.note}</div></div>}
      </div>
    </div>
  );
}
