import { useMemo, useState } from 'react';
import { Link } from 'react-router-dom';
import { useGraph } from '../data/store';
import type { Relationship } from '../data/types';
import { activeIn, yearOf } from '../data/dates';
import { Badge } from './Evidence';
import { Face } from './Face';

export const RANK_LABEL: Record<string, string> = {
  head: 'Head', secretary: 'Secretary', triumvir: 'Triumvir', capomandamento: 'Capomandamento', boss: 'Boss (capofamiglia)', regent: 'Regent (reggente)',
  underboss: 'Underboss (sottocapo)', consigliere: 'Consigliere', capodecina: 'Capodecina', soldier: 'Soldier (uomo d’onore)', member: 'Member, rank not documented', founder: 'Founder',
};
type Tier = { key: string; title: string; ranks: string[]; note: string };
const FAMILY_TIERS: Tier[] = [
  { key: 'top', title: 'Boss', ranks: ['boss', 'capomandamento', 'regent', 'head'], note: 'Head of the family. A capomandamento also represents neighbouring families on the Commission; a regent stands in for a boss in prison or in hiding.' },
  { key: 'under', title: 'Underboss', ranks: ['underboss'], note: 'Sottocapo, the boss’s deputy.' },
  { key: 'cons', title: 'Consigliere', ranks: ['consigliere'], note: 'Adviser who checks the boss and settles internal disputes.' },
  { key: 'capi', title: 'Capidecina', ranks: ['capodecina'], note: 'Each leads a decina, a crew of soldiers.' },
  { key: 'sold', title: 'Soldiers', ranks: ['soldier'], note: 'Initiated men of honour.' },
  { key: 'mem', title: 'Members, rank not documented', ranks: ['member'], note: 'The sources place them in the family without saying what post they held.' },
];
const BODY_TIERS: Tier[] = [
  { key: 'lead', title: 'Leadership', ranks: ['head', 'secretary', 'triumvir'], note: 'Who chaired or coordinated the Commission.' },
  { key: 'seats', title: 'Capimandamento', ranks: ['capomandamento', 'member'], note: 'Each represents a mandamento of three or four neighbouring families.' },
];
const CLAN_TIERS: Tier[] = [
  { key: 'top', title: 'Boss', ranks: ['boss', 'capomandamento', 'regent', 'head'], note: 'Head of the clan. Camorra clans are independent and usually built on kinship; a regent stands in for a boss in prison or on the run.' },
  { key: 'under', title: 'Second in command', ranks: ['underboss', 'consigliere'], note: 'Deputy, co-head of operations or right-hand man.' },
  { key: 'capi', title: 'Lieutenants', ranks: ['capodecina'], note: 'Military chiefs and lieutenants.' },
  { key: 'mem', title: 'Members, rank not documented', ranks: ['member', 'soldier'], note: 'The sources place them in the clan without saying what post they held.' },
];
const NDRINA_TIERS: Tier[] = [
  { key: 'top', title: 'Capobastone', ranks: ['boss', 'capomandamento', 'regent', 'head'], note: 'Head of the ’ndrina, usually the senior man of the family.' },
  { key: 'under', title: 'Second in command', ranks: ['underboss', 'consigliere'], note: '' },
  { key: 'mem', title: 'Members, rank not documented', ranks: ['member', 'soldier', 'capodecina'], note: 'Ranks such as picciotto, camorrista or santista are rarely documented in the sources.' },
];
const FACTION_TIERS: Tier[] = [
  { key: 'top', title: 'Leadership', ranks: ['boss', 'head', 'capomandamento', 'regent'], note: '' },
  { key: 'under', title: 'Second in command', ranks: ['underboss'], note: '' },
  { key: 'mem', title: 'Members', ranks: ['member', 'soldier', 'capodecina', 'consigliere'], note: '' },
];

const span = (r: Relationship) => `${r.start ? (r.start.approx ? 'c. ' : '') + yearOf(r.start.date) : '?'}–${r.end ? yearOf(r.end.date) : ''}`;

function Post({ r }: { r: Relationship }) {
  const g = useGraph();
  return (
    <div className={`post c-${r.classification}`}>
      <Link to={`/people/${r.from}`} className="post-face"><Face id={r.from} /></Link>
      <div className="post-body">
        <Link to={`/people/${r.from}`} className="post-name">{g.name(r.from)}</Link>
        <div className="post-rank">{r.role || RANK_LABEL[r.rank ?? 'member']}</div>
        <div className="post-meta"><span className="mono">{span(r)}</span>
          <Badge c={r.classification} short rec={{ title: `${g.name(r.from)}: ${RANK_LABEL[r.rank ?? 'member']}`, evidence: r.evidence, notes: r.notes, dispute: r.dispute, finding: r.finding }} /></div>
      </div>
    </div>
  );
}

export function OrgChart({ orgId, kind, root }: { orgId: string; kind: string; root?: string }) {
  const g = useGraph();
  const rels = useMemo(() => (g.relsOf.get(orgId) || []).filter((r) => r.category === 'hierarchy' && r.to === orgId && g.person.has(r.from)), [g, orgId]);
  const years = rels.flatMap((r) => [r.start && yearOf(r.start.date), r.end && yearOf(r.end.date)]).filter((y): y is number => !!y);
  const lo = years.length ? Math.min(...years) : 1950; const hi = Math.min(2026, Math.max(...years, lo + 1));
  const [year, setYear] = useState<number | null>(null);
  const tiers = kind === 'body' ? BODY_TIERS : kind === 'faction' ? FACTION_TIERS : root === 'camorra' ? CLAN_TIERS : root === 'ndrangheta' ? NDRINA_TIERS : FAMILY_TIERS;
  const shown = year == null ? rels : rels.filter((r) => activeIn(year, r.start, r.end, false));
  const undated = year == null ? [] : rels.filter((r) => !r.start && !r.end);
  const linked = year == null && kind === 'family'
    ? [...(g.peopleOfOrg.get(orgId) ?? [])].filter((pid) => !rels.some((r) => r.from === pid)) : [];
  const key = (r: Relationship) => r.start?.date ?? r.end?.date ?? '9999';
  const sortR = (a: Relationship, b: Relationship) => key(a).localeCompare(key(b));
  if (!rels.length && !linked.length) return null;
  return (
    <section className="orgchart">
      <div className="section-title"><h2>Chain of command</h2><span className="small muted">every post is its own sourced record</span></div>
      <div className="oc-time">
        <button className={`chip ${year == null ? 'on' : ''}`} onClick={() => setYear(null)}>All periods</button>
        <input type="range" min={lo} max={hi} value={year ?? hi} onChange={(e) => setYear(+e.target.value)} aria-label="Year" />
        <span className="oc-year">{year ?? `${lo}–${hi}`}</span>
      </div>
      <div className="oc-tiers">
        {tiers.map((t) => {
          const rs = shown.filter((r) => t.ranks.includes(r.rank ?? 'member')).sort(sortR);
          if (!rs.length && (kind !== 'family' || t.key === 'mem')) return null;
          return (
            <div key={t.key} className={`oc-tier t-${t.key}`}>
              <div className="oc-label"><b>{t.title}</b>{t.note && <span>{t.note}</span>}</div>
              <div className="oc-posts">
                {rs.length ? rs.map((r) => <Post key={r.id} r={r} />) : <div className="post vacant">{year == null ? 'No one documented in this post' : `No one documented in ${year}`}</div>}
              </div>
            </div>
          );
        })}
      </div>
      {undated.length > 0 && <p className="small muted">Undated posts not shown for {year}: {undated.map((r) => g.name(r.from)).join(', ')}.</p>}
      {linked.length > 0 && <div className="oc-linked"><div className="small muted">Also linked to this family in the records, with no post documented:</div>
        <div className="oc-chips">{linked.map((pid) => <Link key={pid} to={`/people/${pid}`} className="oc-chip"><Face id={pid} /><span>{g.name(pid)}</span></Link>)}</div></div>}
    </section>
  );
}
