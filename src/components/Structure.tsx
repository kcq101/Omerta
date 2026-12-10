import { useMemo, useState } from 'react';
import { Link } from 'react-router-dom';
import { useGraph } from '../data/store';
import { activeIn, yearOf } from '../data/dates';
import { Badge } from './Evidence';
import { Face } from './Face';

const SRC = [{ source: 'wp-sicilian-mafia', note: 'Section on structure. Cites Dickie, Cosa Nostra (2007); Paoli, Mafia Brotherhoods (2003), p. 53; Gambetta, The Sicilian Mafia, p. 114; Lupo, History of the Mafia.' }];

/** How Cosa Nostra is organised, then who sat on the Commission in a chosen year. */
export function CosaNostraStructure() {
  const g = useGraph();
  const seats = useMemo(() => (g.relsOf.get('commission') || []).filter((r) => r.category === 'hierarchy' && r.to === 'commission' && g.person.has(r.from)), [g]);
  const [year, setYear] = useState(1982);
  const active = seats.filter((r) => activeIn(year, r.start, r.end, false));
  const lead = active.filter((r) => ['head', 'secretary', 'triumvir'].includes(r.rank ?? ''));
  const members = active.filter((r) => !['head', 'secretary', 'triumvir'].includes(r.rank ?? ''));
  const undated = seats.filter((r) => !r.start && !r.end);
  const familyOf = (pid: string) => (g.relsOf.get(pid) || []).find((r) => r.category === 'hierarchy' && r.from === pid && r.to !== 'commission' && g.org.get(r.to)?.kind === 'family' && activeIn(year, r.start, r.end, true));
  const families = g.organizations.filter((o) => o.parent === 'cosa-nostra' && o.kind === 'family');
  const headOf = (oid: string) => (g.relsOf.get(oid) || []).filter((r) => r.category === 'hierarchy' && r.to === oid && ['boss', 'capomandamento', 'regent', 'head'].includes(r.rank ?? '') && g.person.has(r.from))
    .sort((a, b) => (b.end?.date ?? b.start?.date ?? '0').localeCompare(a.end?.date ?? a.start?.date ?? '0'));
  return (
    <section className="structure">
      <div className="section-title"><h2>How Cosa Nostra is organised</h2><Badge c="corroborated" short rec={{ title: 'Structure of Cosa Nostra', evidence: SRC }} /></div>
      <div className="pyramid">
        <div className="pyr-level l1"><b>Provincial Commission</b><span>Each province has one. Its main job is to regulate violence; it is not a central government. The Palermo Commission dates from the late 1950s.</span></div>
        <div className="pyr-arrow" aria-hidden>▼</div>
        <div className="pyr-level l2"><b>Mandamenti</b><span>Districts of three or four neighbouring families. Each elects a <i>capomandamento</i> to sit on the Commission.</span></div>
        <div className="pyr-arrow" aria-hidden>▼</div>
        <div className="pyr-level l3"><b>Family (cosca)</b><span>Rules a town or a city district. Members are usually not related by blood. About one hundred families in all.</span>
          <ol className="ranks">
            <li><b>Boss</b> <i>capofamiglia</i> or <i>rappresentante</i>, elected by the soldiers</li>
            <li><b>Underboss</b> <i>sottocapo</i></li>
            <li><b>Consigliere</b> adviser, checks the boss</li>
            <li><b>Capidecina</b> each leads a <i>decina</i> of 5 to 30 men</li>
            <li><b>Soldiers</b> <i>uomini d’onore</i>, men of honour</li>
          </ol>
        </div>
      </div>
      <p className="small muted">There is no formal “boss of bosses”. Cooperating witnesses such as Tommaso Buscetta said the post does not exist, and historians treat the title as a media invention.</p>

      <div className="section-title"><h2>The Commission, year by year</h2><span className="small muted">documented seats only; empty places are gaps in the record, not vacancies</span></div>
      <div className="oc-time">
        <input type="range" min={1958} max={2008} value={year} onChange={(e) => setYear(+e.target.value)} aria-label="Year" />
        <span className="oc-year">{year}</span>
      </div>
      <div className="commission">
        <div className="cm-lead">{lead.length ? lead.map((r) => <Seat key={r.id} pid={r.from} label={r.role || r.rank || ''} />) : <div className="post vacant">No chair documented in {year}</div>}</div>
        <div className="cm-seats">
          {members.length ? members.map((r) => { const f = familyOf(r.from); return <Seat key={r.id} pid={r.from} label={r.role || 'Capomandamento'} family={f ? f.to : undefined} />; })
            : <div className="post vacant">No seats documented in {year}</div>}
        </div>
        {undated.length > 0 && <p className="small muted">Also recorded as Commission members, dates unknown: {undated.map((r, i) => <span key={r.id}>{i ? ', ' : ''}<Link className="link" to={`/people/${r.from}`}>{g.name(r.from)}</Link></span>)}.</p>}
      </div>

      <div className="section-title"><h2>Families and mandamenti in this archive</h2></div>
      <div className="fam-grid">
        {families.map((o) => { const hs = headOf(o.id); const h = hs[0]; return (
          <Link key={o.id} to={`/organizations/${o.id}`} className="fam-card">
            <div className="fam-faces">{hs.slice(0, 4).map((r) => <Face key={r.id} id={r.from} />)}</div>
            <b>{o.name}</b>
            <span className="small muted">{h ? `Latest documented head: ${g.name(h.from)}${h.start ? ` (from ${yearOf(h.start.date)})` : ''}` : 'No head documented'}</span>
          </Link>); })}
      </div>
    </section>
  );
}

function Seat({ pid, label, family }: { pid: string; label: string; family?: string }) {
  const g = useGraph();
  return (
    <Link to={`/people/${pid}`} className="seat">
      <Face id={pid} />
      <b>{g.name(pid)}</b>
      <span>{label}</span>
      {family && <span className="seat-fam">{g.org.get(family)?.name}</span>}
    </Link>
  );
}
