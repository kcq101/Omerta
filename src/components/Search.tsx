import { useEffect, useMemo, useRef, useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import Fuse from 'fuse.js';
import { useGraph } from '../data/store';

interface Item { kind: string; label: string; sub: string; to: string; keys: string }
export function SearchOverlay({ onClose }: { onClose: () => void }) {
  const g = useGraph(); const nav = useNavigate();
  const [q, setQ] = useState(''); const [hl, setHl] = useState(0); const ref = useRef<HTMLInputElement>(null);
  const fuse = useMemo(() => {
    const items: Item[] = [
      ...g.people.map((p) => ({ kind: 'Person', label: p.name, sub: p.role, to: `/people/${p.id}`, keys: [p.fullName, ...p.aliases.map((a) => a.name)].join(' ') })),
      ...g.organizations.map((o) => ({ kind: 'Organization', label: o.name, sub: o.nativeName || '', to: `/organizations/${o.id}`, keys: o.nativeName || '' })),
      ...g.events.map((e) => ({ kind: 'Event', label: e.title, sub: e.date, to: `/timeline/${e.id}`, keys: e.summary })),
      ...g.locations.map((l) => ({ kind: 'Place', label: l.name, sub: l.region, to: `/explore/place/${l.id}`, keys: l.nativeName || '' })),
      ...g.casefiles.map((c) => ({ kind: 'Case file', label: c.title, sub: c.dek, to: `/cases/${c.id}`, keys: '' })),
      ...g.sources.map((s) => ({ kind: 'Source', label: s.title, sub: s.kind, to: `/evidence/source/${s.id}`, keys: s.author || '' })),
    ];
    return new Fuse(items, { keys: [{ name: 'label', weight: 3 }, { name: 'keys', weight: 1 }, 'sub'], threshold: 0.35, ignoreLocation: true });
  }, [g]);
  const res = q.trim() ? fuse.search(q).slice(0, 14).map((r) => r.item) : [];
  useEffect(() => { ref.current?.focus(); }, []);
  useEffect(() => setHl(0), [q]);
  return (
    <div className="search-pop" onClick={onClose}>
      <div className="search-box" onClick={(e) => e.stopPropagation()}>
        <input ref={ref} value={q} placeholder="Search people, aliases, places, events, sources…" onChange={(e) => setQ(e.target.value)}
          onKeyDown={(e) => {
            if (e.key === 'Escape') onClose();
            if (e.key === 'ArrowDown') { e.preventDefault(); setHl((h) => Math.min(h + 1, res.length - 1)); }
            if (e.key === 'ArrowUp') { e.preventDefault(); setHl((h) => Math.max(h - 1, 0)); }
            if (e.key === 'Enter' && res[hl]) { nav(res[hl].to); onClose(); }
          }} />
        <ul className="list">
          {res.map((r, i) => (
            <li key={r.to}><Link to={r.to} className={i === hl ? 'hl' : ''} onClick={onClose}><span className="t">{r.label}<br /><span className="small muted">{r.sub}</span></span><span className="d">{r.kind}</span></Link></li>
          ))}
          {q && !res.length && <li style={{ padding: '1rem' }} className="muted small">No match. The archive only contains researched records.</li>}
        </ul>
      </div>
    </div>
  );
}
