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
      <FamilyGrid parent="cosa-nostra" kinds={['family']} />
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

/** Cards for each family, clan or body under an organisation, with the faces of its documented heads. */
export function FamilyGrid({ parent, kinds }: { parent: string; kinds: string[] }) {
  const g = useGraph();
  const units = g.organizations.filter((o) => o.parent === parent && kinds.includes(o.kind));
  const headOf = (oid: string) => (g.relsOf.get(oid) || []).filter((r) => r.category === 'hierarchy' && r.to === oid && ['boss', 'capomandamento', 'regent', 'head'].includes(r.rank ?? '') && g.person.has(r.from))
    .sort((a, b) => (b.end?.date ?? b.start?.date ?? '0').localeCompare(a.end?.date ?? a.start?.date ?? '0'));
  return (
    <div className="fam-grid">
      {units.map((o) => { const hs = headOf(o.id); const h = hs[0]; return (
        <Link key={o.id} to={`/organizations/${o.id}`} className="fam-card">
          <div className="fam-faces">{hs.slice(0, 4).map((r) => <Face key={r.id} id={r.from} />)}</div>
          <b>{o.name}</b>
          <span className="small muted">{h ? `Latest documented head: ${g.name(h.from)}${h.start ? ` (from ${yearOf(h.start.date)})` : ''}` : 'No head documented'}</span>
        </Link>); })}
    </div>
  );
}

const CAM_SRC = [{ source: 'wp-camorra', note: 'Organisation section; cites notes 15, 21, 35, 41, 58 of the article.' }, { source: 'wp-cutolo', note: 'Cites Behan, The Camorra (1996), pp. 52–58.' }];
const NDR_SRC = [{ source: 'wp-ndrangheta', note: 'Structure section; no author or page given.' }, { source: 'wp-piromalli', note: 'Cites Paoli, Mafia Brotherhoods (2003), p. 60.' }, { source: 'wp-oppedisano', note: 'Cites Corriere della Sera, 8 March 2012.' }];

/** How the Camorra is organised: independent clans, shifting alliances. */
export function CamorraStructure() {
  return (
    <section className="structure">
      <div className="section-title"><h2>How the Camorra is organised</h2><Badge c="corroborated" short rec={{ title: 'Structure of the Camorra', evidence: CAM_SRC }} /></div>
      <div className="pyramid flat">
        <div className="pyr-level l1"><b>No central leadership</b><span>The Camorra is a loose confederation of independent clans. There is no Commission. Clans coordinate only to stay out of each other’s way, and alliances form and break.</span></div>
        <div className="pyr-arrow" aria-hidden>▼</div>
        <div className="pyr-level l2"><b>Alliances</b><span>Groups of clans that fight or trade together: Cutolo’s <i>Nuova Camorra Organizzata</i> tried to impose one hierarchy in the 1970s and lost to the <i>Nuova Famiglia</i>; today the <i>Secondigliano Alliance</i> is one of the strongest.</span></div>
        <div className="pyr-arrow" aria-hidden>▼</div>
        <div className="pyr-level l3"><b>Clan</b><span>Led by a boss, usually built on kinship, with tens or hundreds of affiliates in its own territory. Its “horizontal” structure makes it prone to feuds but quick to recover when leaders are arrested.</span></div>
      </div>
      <p className="small muted">The nineteenth-century Camorra had a formal head, the <i>capintesta</i>, chosen by twelve district heads; that structure did not survive.</p>
      <div className="section-title"><h2>Alliances and clans in this archive</h2></div>
      <FamilyGrid parent="camorra" kinds={['faction', 'family']} />
    </section>
  );
}

/** How the 'Ndrangheta is organised: 'ndrine, locali, mandamenti and La Provincia. */
export function NdranghetaStructure() {
  const g = useGraph();
  const heads = (g.relsOf.get('ndrangheta-provincia') || []).filter((r) => r.category === 'hierarchy' && r.to === 'ndrangheta-provincia' && r.rank === 'head' && g.person.has(r.from))
    .sort((a, b) => (a.end?.date ?? a.start?.date ?? '9').localeCompare(b.end?.date ?? b.start?.date ?? '9'));
  return (
    <section className="structure">
      <div className="section-title"><h2>How the ’Ndrangheta is organised</h2><Badge c="corroborated" short rec={{ title: 'Structure of the ’Ndrangheta', evidence: NDR_SRC }} /></div>
      <div className="pyramid">
        <div className="pyr-level l1"><b>La Provincia (the Crimine)</b><span>Set up in 1991 after the Second ’Ndrangheta War. Its head, the <i>capo crimine</i>, is elected for a limited term at the yearly meeting near the sanctuary of Polsi, and has limited power over the families.</span></div>
        <div className="pyr-arrow" aria-hidden>▼</div>
        <div className="pyr-level l2"><b>Three mandamenti</b><span>The Ionian coast (with Aspromonte and the Locride), the Tyrrhenian plain of Gioia Tauro, and the city of Reggio Calabria.</span></div>
        <div className="pyr-arrow" aria-hidden>▼</div>
        <div className="pyr-level l2"><b>Locale</b><span>The local unit with authority over a town or district. It can include several ’ndrine, some of them abroad.</span></div>
        <div className="pyr-arrow" aria-hidden>▼</div>
        <div className="pyr-level l3"><b>’Ndrina</b><span>A family unit, usually bound by blood and marriage, ruling a small town or neighbourhood. Its head is the <i>capobastone</i>.</span>
          <ol className="ranks">
            <li><b>Picciotto</b> soldier</li>
            <li><b>Camorrista</b> can command his own soldiers</li>
            <li><b>Santista</b></li>
            <li><b>Vangelista</b> sworn on the Bible</li>
            <li><b>Quintino / padrino</b> one of five privileged members reporting to the boss</li>
          </ol>
        </div>
      </div>
      {heads.length > 0 && <>
        <div className="section-title"><h2><Link to="/organizations/ndrangheta-provincia">Capi crimine</Link> in this archive</h2><span className="small muted">pentiti say the post rotated between the Piromalli and Nirta families from the mid-1970s</span></div>
        <div className="cm-seats">{heads.map((r) => <Seat key={r.id} pid={r.from} label={`${r.role ?? 'Capo crimine'}${r.end ? ` until ${yearOf(r.end.date)}` : ''}`} />)}</div>
      </>}
      <div className="section-title"><h2>’Ndrine in this archive</h2></div>
      <FamilyGrid parent="ndrangheta" kinds={['family']} />
    </section>
  );
}
