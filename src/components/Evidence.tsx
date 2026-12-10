import { createContext, useContext, useState, useCallback, useEffect, type ReactNode } from 'react';
import { Link } from 'react-router-dom';
import type { Classification, EvidenceRef } from '../data/types';
import { useGraph } from '../data/store';
import { CLASS_LABEL, CLASS_SHORT, CLASS_HELP, TIER_LABEL } from '../data/labels';

export interface EvidenceRecord {
  title: string; subtitle?: string; classification?: Classification; evidence: EvidenceRef[];
  finding?: string; notes?: string; dispute?: string; link?: { to: string; label: string };
}
const Ctx = createContext<(r: EvidenceRecord) => void>(() => {});
export const useEvidence = () => useContext(Ctx);

export function EvidenceProvider({ children }: { children: ReactNode }) {
  const [rec, setRec] = useState<EvidenceRecord | null>(null);
  const open = useCallback((r: EvidenceRecord) => setRec(r), []);
  useEffect(() => {
    const k = (e: KeyboardEvent) => e.key === 'Escape' && setRec(null);
    window.addEventListener('keydown', k); return () => window.removeEventListener('keydown', k);
  }, []);
  return (
    <Ctx.Provider value={open}>
      {children}
      {rec && <EvidenceDrawer rec={rec} onClose={() => setRec(null)} />}
    </Ctx.Provider>
  );
}

export function EvidenceList({ evidence }: { evidence: EvidenceRef[] }) {
  const g = useGraph();
  if (!evidence.length) return <p className="small">No source is attached to this item.</p>;
  return <>{evidence.map((e, i) => {
    const s = g.source.get(e.source);
    if (!s) return <div className="src" key={i}>Unknown source record “{e.source}”</div>;
    return (
      <div className="src" key={i}>
        <div style={{ display: 'flex', gap: '.4rem', flexWrap: 'wrap', marginBottom: '.3rem' }}>
          <span className={`tier ${s.tier}`}>{TIER_LABEL[s.tier]}</span>
          <span className="tier">{s.kind}</span>
          {s.access === 'cited-not-accessed' && <span className="tier">not consulted directly</span>}
        </div>
        <div className="t">{s.title}</div>
        {(s.author || s.date) && <div className="small">{[s.author, s.date].filter(Boolean).join(' · ')}</div>}
        {e.locator && <div className="small"><b>Location in source:</b> {e.locator}</div>}
        {e.quote && <blockquote>“{e.quote}”</blockquote>}
        {e.note && <div className="small" style={{ marginTop: '.3rem' }}>{e.note}</div>}
        {s.url && <div className="small" style={{ marginTop: '.3rem' }}><a href={s.url} target="_blank" rel="noreferrer noopener">{s.url}</a></div>}
        {s.retrieved && <div className="small" style={{ color: '#7a6a56' }}>Retrieved {s.retrieved}</div>}
        <div className="small" style={{ marginTop: '.3rem' }}><Link to={`/evidence/source/${s.id}`} style={{ color: '#8e2a2a' }}>Full source record →</Link></div>
      </div>
    );
  })}</>;
}

function EvidenceDrawer({ rec, onClose }: { rec: EvidenceRecord; onClose: () => void }) {
  return (
    <>
      <div className="drawer-bg" onClick={onClose} />
      <aside className="drawer" role="dialog" aria-label="Evidence record">
        <header>
          <div>
            <div className="kicker">Evidence record</div>
            <h3>{rec.title}</h3>
            {rec.subtitle && <div className="small" style={{ color: '#5b4c3a' }}>{rec.subtitle}</div>}
          </div>
          <button className="close" onClick={onClose} aria-label="Close">CLOSE ✕</button>
        </header>
        <div className="body" onClick={(e) => { if ((e.target as HTMLElement).closest('a')) onClose(); }}>
          {rec.classification && (
            <p className="small"><span className={`badge b-${rec.classification}`}>{CLASS_LABEL[rec.classification]}</span><br />{CLASS_HELP[rec.classification]}</p>
          )}
          {rec.finding && <div className="finding"><b>Judicial / official finding:</b> {rec.finding}</div>}
          {rec.dispute && <div className="dispute"><b>Disputed:</b> {rec.dispute}</div>}
          {rec.notes && <p className="small"><b>Research note:</b> {rec.notes}</p>}
          <div className="kicker" style={{ marginTop: '1rem' }}>Sources ({rec.evidence.length})</div>
          <EvidenceList evidence={rec.evidence} />
          {rec.link && <p><Link to={rec.link.to} style={{ color: '#8e2a2a' }}>{rec.link.label} →</Link></p>}
        </div>
      </aside>
    </>
  );
}

export function Badge({ c, rec, short }: { c: Classification; rec?: Omit<EvidenceRecord, 'classification'>; short?: boolean }) {
  const open = useEvidence();
  return (
    <button className={`badge b-${c}`} title={`${CLASS_LABEL[c]}: view evidence`} onClick={(e) => { e.preventDefault(); e.stopPropagation(); if (rec) open({ ...rec, classification: c }); }}>
      {short ? CLASS_SHORT[c] : CLASS_LABEL[c]}{rec ? ` · ${rec.evidence.length}` : ''}
    </button>
  );
}
