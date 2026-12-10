import { useEffect, useMemo, useRef, useState } from 'react';
import { Link, useNavigate, useParams } from 'react-router-dom';
import { geoMercator, geoPath, geoGraticule, type GeoPermissibleObjects } from 'd3-geo';
import { select } from 'd3-selection';
import { zoom, zoomIdentity, type ZoomBehavior } from 'd3-zoom';
import 'd3-transition';
import { feature, merge } from 'topojson-client';
import type { FeatureCollection, Feature, Geometry, MultiPolygon } from 'geojson';
import { useGraph } from '../data/store';
import { fmtDate, yearOf } from '../data/dates';
import { EventList } from '../components/bits';
import { Face } from '../components/Face';
import type { HistEvent } from '../data/types';

const W = 800, H = 920;
const REGION_SLUG: Record<number, string> = { 1: 'piedmont', 2: 'aosta-valley', 3: 'lombardy', 4: 'trentino', 5: 'veneto', 6: 'friuli', 7: 'liguria', 8: 'emilia-romagna', 9: 'tuscany', 10: 'umbria', 11: 'marche', 12: 'lazio', 13: 'abruzzo', 14: 'molise', 15: 'campania', 16: 'apulia', 17: 'basilicata', 18: 'calabria', 19: 'sicily', 20: 'sardinia' };
const REGION_EN: Record<string, string> = { sicily: 'Sicily', campania: 'Campania', calabria: 'Calabria', apulia: 'Puglia', lazio: 'Lazio', lombardy: 'Lombardy' };
const EVENT_TYPES = ['murder', 'massacre', 'arrest', 'trial', 'verdict', 'cooperation', 'meeting', 'war', 'organizational', 'kidnapping', 'legal'];
const REGION_IT: Record<string, string> = { sicily: 'Sicilia', campania: 'Campania', calabria: 'Calabria', apulia: 'Puglia' };
function useNarrow() {
  const q = '(max-width: 900px)';
  const [n, setN] = useState(() => window.matchMedia(q).matches);
  useEffect(() => { const m = window.matchMedia(q); const f = () => setN(m.matches); m.addEventListener('change', f); return () => m.removeEventListener('change', f); }, []);
  return n;
}
type Props = { reg_name: string; reg_istat_code_num: number };

export function ExploreItaly() {
  const g = useGraph(); const nav = useNavigate();
  const { region, place } = useParams();
  const [geo, setGeo] = useState<{ regions: Feature<Geometry, Props>[]; provinces: Feature<Geometry>[]; land: MultiPolygon } | null>(null);
  const [org, setOrg] = useState<string>('all');
  const [from, setFrom] = useState(1940); const [to, setTo] = useState(2030);
  const [types, setTypes] = useState<Set<string>>(new Set());
  const svgRef = useRef<SVGSVGElement>(null); const gRef = useRef<SVGGElement>(null);
  const zoomRef = useRef<ZoomBehavior<SVGSVGElement, unknown>>();
  const [k, setK] = useState(1); const [filtersOpen, setFiltersOpen] = useState(false);
  const narrow = useNarrow(); const tf = narrow ? 1.6 : 1; // text factor: the map is drawn smaller on phones

  useEffect(() => {
    Promise.all(['regions', 'provinces'].map((n) => fetch(`${import.meta.env.BASE_URL}geo/${n}.topo.json`).then((r) => r.json()))).then(([r, p]) => {
      setGeo({
        regions: (feature(r, r.objects.regions) as unknown as FeatureCollection<Geometry, Props>).features,
        provinces: (feature(p, p.objects.provinces) as unknown as FeatureCollection<Geometry>).features,
        land: merge(r, r.objects.regions.geometries),
      });
    });
  }, []);

  const { path, project } = useMemo(() => {
    const proj = geoMercator();
    if (geo) proj.fitExtent([[20, 20], [W - 20, H - 20]], { type: 'FeatureCollection', features: geo.regions } as GeoPermissibleObjects);
    return { path: geoPath(proj), project: (c: [number, number]) => proj(c) as [number, number] };
  }, [geo]);

  useEffect(() => {
    if (!svgRef.current) return;
    const z = zoom<SVGSVGElement, unknown>().scaleExtent([1, 14]).translateExtent([[-200, -200], [W + 200, H + 200]])
      .on('zoom', (ev) => { select(gRef.current).attr('transform', ev.transform.toString()); setK(ev.transform.k); });
    zoomRef.current = z; select(svgRef.current).call(z);
  }, [geo]);

  const selRegionSlug = region ?? (place ? g.loc.get(place)?.region : undefined);
  const selRegion = geo?.regions.find((r) => REGION_SLUG[r.properties.reg_istat_code_num] === selRegionSlug);
  const graticule = useMemo(() => path(geoGraticule().extent([[4, 34], [21, 49]]).step([1, 1])()) || '', [path]);
  useEffect(() => {
    if (!geo || !svgRef.current || !zoomRef.current) return;
    const svg = select(svgRef.current);
    const target = place ? g.loc.get(place) : null;
    if (target && target.region !== 'international') {
      const [x, y] = project(target.coords); const s = 7;
      svg.transition().duration(750).call(zoomRef.current.transform, zoomIdentity.translate(W / 2 - s * x, H / 2 - s * y).scale(s));
    } else if (selRegionSlug) {
      const f = geo.regions.find((r) => REGION_SLUG[r.properties.reg_istat_code_num] === selRegionSlug);
      if (!f) return;
      const [[x0, y0], [x1, y1]] = path.bounds(f); const s = Math.min(9, 0.85 / Math.max((x1 - x0) / W, (y1 - y0) / H));
      svg.transition().duration(750).call(zoomRef.current.transform, zoomIdentity.translate(W / 2 - s * (x0 + x1) / 2, H / 2 - s * (y0 + y1) / 2).scale(s));
    } else svg.transition().duration(600).call(zoomRef.current.transform, zoomIdentity);
  }, [geo, selRegionSlug, place, path, project, g.loc]);

  const eventPass = (e: HistEvent) => {
    const y = yearOf(e.date)!; if (y < from || y > to) return false;
    if (types.size && !types.has(e.type)) return false;
    if (org !== 'all') {
      const orgMatch = e.orgs.some((o) => o === org || g.org.get(o)?.parent === org) || e.participants.some((p) => g.person.get(p.person)?.orgs.includes(org));
      if (!orgMatch) return false;
    }
    return true;
  };
  const markers = useMemo(() => g.locations.filter((l) => l.region !== 'international' && !l.within).map((l) => {
    const evs = (g.eventsAt.get(l.id) || []).filter(eventPass);
    const seats = g.organizations.filter((o) => o.seat === l.id && o.research !== 'not-started' && (org === 'all' || o.id === org || o.parent === org));
    const lifeYear = (d?: string | null) => { const y = yearOf(d); return y !== null && y >= from && y <= to; };
    const people = g.people.filter((p) => (org === 'all' || p.orgs.includes(org)) && ((p.born?.place === l.id && lifeYear(p.born.date)) || (p.died?.place === l.id && lifeYear(p.died.date))));
    return { l, evs, seats, people, n: evs.length };
  }).filter((m) => m.n > 0 || (!types.size && (m.seats.length > 0 || m.people.length > 0))),
  // eslint-disable-next-line react-hooks/exhaustive-deps
  [g, org, from, to, types]);

  const orgRegions = new Map(g.organizations.filter((o) => o.kind === 'organization').map((o) => [o.region, o]));
  const decades = Array.from({ length: 10 }, (_, i) => 1940 + i * 10);
  const toggleType = (t: string) => setTypes((s) => { const n = new Set(s); if (n.has(t)) n.delete(t); else n.add(t); return n; });
  const zoomBy = (f: number) => svgRef.current && zoomRef.current && select(svgRef.current).transition().duration(300).call(zoomRef.current.scaleBy, f);

  return (
    <div className="map-wrap">
      <div className="map-stage">
        {!geo && <div className="loading" style={{ height: '100%' }}>DRAWING THE MAP…</div>}
        <svg ref={svgRef} viewBox={`0 0 ${W} ${H}`} preserveAspectRatio="xMidYMid meet" role="img" aria-label="Map of Italy">
          <defs>{geo && <clipPath id="land-clip"><path d={path(geo.land) || ''} /></clipPath>}</defs>
          <g ref={gRef}>
            {geo && <>
              <path className="graticule" d={graticule} />
              {/* Engraved waterlines: concentric rings offset from the coast, as on hand-engraved atlases */}
              <path id="land-shape" d={path(geo.land) || ''} fill="none" />
              {(narrow ? [18, 12, 7, 3] : [30, 21, 13, 6]).map((w, i) => <g key={w}>
                <use href="#land-shape" className="waterline" style={{ strokeWidth: w, strokeOpacity: 0.22 + i * 0.1 }} />
                <use href="#land-shape" className="waterline" style={{ strokeWidth: w - 1.4, stroke: 'var(--sea)', strokeOpacity: 1 }} />
              </g>)}
              {[[395, 625, 'MAR TIRRENO'], [585, 430, 'MARE ADRIATICO'], [610, 860, 'MAR IONIO'], [80, 300, 'MAR LIGURE']].map(([x, y, t]) => <text key={t} className="sea-label" x={x} y={y} style={{ fontSize: tf * 15 / Math.sqrt(k) }}>{t}</text>)}
              {geo.regions.map((f) => {
                const slug = REGION_SLUG[f.properties.reg_istat_code_num]; const o = orgRegions.get(slug);
                return <path key={slug} d={path(f) || ''} className={`region ${o && o.research !== 'not-started' ? 'org' : ''} ${slug === selRegionSlug ? 'active' : ''}`}
                  onClick={() => nav(`/explore/region/${slug}`)}><title>{f.properties.reg_name}</title></path>;
              })}
              <use href="#land-shape" className="land-shade" clipPath="url(#land-clip)" style={{ strokeWidth: narrow ? 4 : 6 }} />
              {k > 2.2 && geo.provinces.map((f, i) => <path key={i} d={path(f) || ''} className="province" />)}
              <use href="#land-shape" className="coast" />
              {selRegion && <path className="region-outline" d={path(selRegion) || ''} />}
              {geo.regions.map((f) => {
                const slug = REGION_SLUG[f.properties.reg_istat_code_num]; const o = orgRegions.get(slug);
                const [x, y] = path.centroid(f); const fs = tf * 17 / Math.sqrt(k);
                const dy = slug === 'apulia' ? (narrow ? 22 : -30) : slug === 'calabria' ? 10 : slug === 'sicily' ? 26 : 0;
                const dx = slug === 'apulia' && narrow ? 22 : 0;
                return o ? <g key={slug}>
                    <text className={`org-label ${o.research === 'not-started' ? 'pending' : ''} ${slug === selRegionSlug ? 'active' : ''}`} x={x + dx} y={y + dy} textAnchor="middle" style={{ opacity: k > 3 ? 0.5 : 1, fontSize: fs, strokeWidth: 3 / Math.sqrt(k) }}>{narrow && o.name.includes(' ') && slug === 'apulia' ? o.name.split(/ (?=\S+$)/).map((t, i) => <tspan key={i} x={x + dx} dy={i ? fs * 0.95 : 0}>{t}</tspan>) : o.name}</text>
                    <text className="org-sub" x={x + dx} y={y + dy + fs * (narrow && slug === 'apulia' ? 1.8 : 0.85)} textAnchor="middle" style={{ fontSize: tf * 7 / Math.sqrt(k), strokeWidth: 2.5 / Math.sqrt(k) }}>{o.research === 'not-started' ? 'not yet researched' : REGION_IT[slug] ?? ''}</text>
                  </g>
                  : k < 2 ? <text key={slug} className="region-label" x={x} y={y} textAnchor="middle">{f.properties.reg_name.split(/[-/]/)[0]}</text> : null;
              })}
              {markers.map(({ l, n, seats, people }) => {
                const [x, y] = project(l.coords); const s = Math.pow(k, 0.8);
                const r = n ? (2.4 + Math.sqrt(n) * 1.6) / s : 2.6 / s; const seat = seats.length > 0;
                const showLabel = n >= Math.max(1, 9 - k) || (seat && k > 3);
                return (
                  <g key={l.id} className={`marker ${seat ? 'seat' : ''} ${place === l.id ? 'sel' : ''}`} transform={`translate(${x},${y})`} onClick={(e) => { e.stopPropagation(); nav(`/explore/place/${l.id}`); }}>
                    <circle className="hit" r={Math.max(r + 4 / s, 9 / k)} />
                    {seat && <circle className="ring" r={r + 3.2 / s} />}
                    {n > 0 ? <circle className="dot" r={r} /> : <circle className="person" r={r} />}
                    {showLabel && <text x={r + (seat ? 6 : 3.5) * tf / k} y={(seat ? 3.6 : 4.5) * tf / k} style={{ fontSize: tf * (seat ? 10.5 : 13) / k, strokeWidth: 3 / k }}>{l.name}</text>}
                    <title>{l.name}: {n} event{n === 1 ? '' : 's'}{seat ? `; seat of ${seats.map((o) => o.name).join(', ')}` : ''}{people.length ? `; ${people.length} birth or death record${people.length === 1 ? '' : 's'}` : ''}</title>
                  </g>
                );
              })}
            </>}
          </g>
        </svg>
        {geo && <svg className="map-overlay" viewBox={`0 0 ${W} ${H}`} preserveAspectRatio="xMidYMid meet" aria-hidden>
          <g className="cartouche" transform={`translate(${narrow ? 40 : 36},${narrow ? 820 : 776})`}>
            <rect className="frame" width={narrow ? 190 : 232} height={narrow ? 62 : 104} />
            <rect className="frame-in" x={4} y={4} width={(narrow ? 190 : 232) - 8} height={(narrow ? 62 : 104) - 8} />
            <text className="title" x={(narrow ? 190 : 232) / 2} y={narrow ? 42 : 44} textAnchor="middle" style={narrow ? { fontSize: 34 } : undefined}>ITALIA</text>
            {!narrow && <>
              <line x1={40} x2={192} y1={56} y2={56} stroke="var(--ink)" strokeWidth={0.5} />
              <text className="sub" x={116} y={74} textAnchor="middle">Atlante delle organizzazioni criminali</text>
              <text className="key" x={116} y={91} textAnchor="middle">Regioni ISTAT odierne · present-day boundaries</text>
            </>}
          </g>
          {!narrow && <g className="compass" transform="translate(730,150)">
            <circle r={34} fill="none" stroke="var(--ink)" strokeOpacity={0.5} strokeWidth={0.6} />
            <circle r={28} fill="none" stroke="var(--ink)" strokeOpacity={0.35} strokeWidth={0.4} strokeDasharray="1 2" />
            <path d="M0,-40 L5,0 L0,40 L-5,0 Z" fill="var(--ivory)" stroke="var(--ink)" strokeWidth={0.6} />
            <path d="M0,-40 L5,0 L0,0 Z M0,40 L-5,0 L0,0 Z" fill="var(--ink)" />
            <path d="M-30,0 L0,-4 L30,0 L0,4 Z" fill="var(--ivory)" stroke="var(--ink)" strokeWidth={0.5} />
            <path d="M-30,0 L0,-4 L0,0 Z M30,0 L0,4 L0,0 Z" fill="var(--olive)" />
            <circle r={2} fill="var(--burgundy)" />
            <text y={-46} textAnchor="middle" style={{ fontFamily: 'var(--display)', fontSize: 13, fontWeight: 700, fill: 'var(--ink)' }}>N</text>
          </g>}
        </svg>}
        <div className={`map-controls ${filtersOpen ? 'open' : ''}`}>
          <div className="row">
            <span className="ctl-label">Filter</span>
            <button className="chip filters-toggle" onClick={() => setFiltersOpen(!filtersOpen)}>{filtersOpen ? 'Hide' : 'Event types'}{types.size ? ` (${types.size})` : ''}</button>
            <select className="field" value={org} onChange={(e) => setOrg(e.target.value)} aria-label="Organization">
              <option value="all">All organizations</option>
              {g.organizations.filter((o) => o.kind === 'organization' || o.kind === 'faction').map((o) => <option key={o.id} value={o.id} disabled={o.research === 'not-started'}>{o.name}{o.research === 'not-started' ? ' (not yet researched)' : ''}</option>)}
            </select>
            <select className="field" value={from} onChange={(e) => setFrom(+e.target.value)} aria-label="From decade">{decades.map((d) => <option key={d} value={d}>from {d}s</option>)}</select>
            <select className="field" value={to} onChange={(e) => setTo(+e.target.value)} aria-label="To decade">{decades.map((d) => <option key={d} value={d + 9}>to {d}s</option>)}<option value={2030}>to present</option></select>
          </div>
          <div className="row types">{EVENT_TYPES.map((t) => <button key={t} className={`chip ${types.has(t) ? 'on' : ''}`} onClick={() => toggleType(t)}>{t}</button>)}</div>
        </div>
        <div className="zoom-btns"><button onClick={() => zoomBy(1.6)} aria-label="Zoom in">+</button><button onClick={() => zoomBy(1 / 1.6)} aria-label="Zoom out">−</button><button onClick={() => nav('/')} aria-label="Reset">⌂</button></div>
        <div className="map-key">
          <span><svg width="14" height="14" aria-hidden><circle cx="7" cy="7" r="4.5" fill="var(--burgundy)" stroke="var(--ivory)" /></svg>Events, sized by count</span>
          <span><svg width="14" height="14" aria-hidden><circle cx="7" cy="7" r="6" fill="none" stroke="var(--ink)" /><circle cx="7" cy="7" r="3" fill="var(--burgundy)" /></svg>Organization seat</span>
          <span><svg width="14" height="14" aria-hidden><circle cx="7" cy="7" r="3.6" fill="var(--ivory)" stroke="var(--olive)" strokeWidth="1.3" /></svg>Birth or death place</span>
        </div>
      </div>
      <aside className="map-panel">
        {place ? <PlacePanel id={place} pass={eventPass} /> : selRegionSlug ? <RegionPanel slug={selRegionSlug} pass={eventPass} markers={markers.map((m) => m.l.id)} /> : <Intro />}
        <p className="map-legend">Boundaries are present-day ISTAT regions, not historical criminal territories. Marker size reflects the number of events that match the filters.</p>
      </aside>
    </div>
  );
}

function Intro() {
  const g = useGraph();
  const orgs = g.organizations.filter((o) => o.kind === 'organization');
  return (
    <div>
      <div className="kicker">Explore Italy</div>
      <h2>Four regions, four different histories</h2>
      <p className="small muted">Select a region or a marker. Every place, person and event links to its evidence. Sicily is the first region researched; the other three organizations are scheduled for later phases and are shown here without content rather than with guesses.</p>
      <div className="grid" style={{ marginTop: '1rem' }}>
        {orgs.map((o) => (
          <Link key={o.id} to={`/explore/region/${o.region}`} className="card">
            <div className="kicker">{REGION_EN[o.region] ?? o.region}</div>
            <h3 style={{ margin: '.2rem 0' }}>{o.name}</h3>
            <div className="small muted">{o.research === 'not-started' ? 'Not yet researched' : `${g.peopleOfOrg.get(o.id)?.size ?? 0} people · ${(g.eventsOf.get(o.id) || []).length + g.events.filter((e) => e.orgs.some((x) => g.org.get(x)?.parent === o.id)).length} linked events`}</div>
          </Link>
        ))}
      </div>
    </div>
  );
}

function RegionPanel({ slug, pass, markers }: { slug: string; pass: (e: HistEvent) => boolean; markers: string[] }) {
  const g = useGraph();
  const orgs = g.organizations.filter((o) => o.region === slug);
  const places = g.locations.filter((l) => l.region === slug && markers.includes(l.id));
  const events = g.events.filter((e) => e.location && (g.loc.get(e.location)?.region === slug) && pass(e));
  return (
    <div>
      <div className="kicker"><Link to="/">Italy</Link> / Region</div>
      <h2>{REGION_EN[slug] ?? slug}</h2>
      {orgs.length === 0 && <p className="small muted">No organization research is attached to this region. Places here appear only where Sicilian or other events took place.</p>}
      {orgs.map((o) => (
        <div key={o.id} className="card" style={{ marginBottom: '.8rem' }}>
          <div className="kicker">{o.kind}</div>
          <Link to={`/organizations/${o.id}`}><h3 style={{ margin: '.2rem 0' }}>{o.name}</h3></Link>
          <p className="small" style={{ margin: 0 }}>{o.summary}</p>
        </div>
      ))}
      {places.length > 0 && <><div className="section-title"><h3>Places</h3></div>
        <ul className="list">{places.map((l) => <li key={l.id}><Link to={`/explore/place/${l.id}`}><span className="t">{l.name}</span><span className="d">{(g.eventsAt.get(l.id) || []).filter(pass).length} events</span></Link></li>)}</ul></>}
      {events.length > 0 && <><div className="section-title"><h3>Events</h3><span className="small muted">{events.length}</span></div><EventList events={events} /></>}
    </div>
  );
}

function PlacePanel({ id, pass }: { id: string; pass: (e: HistEvent) => boolean }) {
  const g = useGraph(); const l = g.loc.get(id);
  if (!l) return <p>Unknown place.</p>;
  const evs = (g.eventsAt.get(id) || []);
  const shown = evs.filter(pass);
  const born = g.people.filter((p) => p.born?.place === id); const died = g.people.filter((p) => p.died?.place === id);
  const orgs = g.organizations.filter((o) => o.seat === id && o.research !== 'not-started');
  const cases = g.casefiles.filter((c) => c.locations.includes(id));
  const subs = g.locations.filter((x) => x.within === id);
  return (
    <div>
      <div className="kicker"><Link to="/">Italy</Link> / <Link to={`/explore/region/${l.region}`}>{REGION_EN[l.region] ?? l.region}</Link></div>
      <h2>{l.name}</h2>
      {l.note && <p className="small muted">{l.note}</p>}
      {orgs.length > 0 && <><div className="section-title"><h3>Organizations based here</h3></div>
        <ul className="list">{orgs.map((o) => <li key={o.id}><Link to={`/organizations/${o.id}`}><span className="t">{o.name}</span><span className="d">{o.kind}</span></Link></li>)}</ul></>}
      <div className="section-title"><h3>Events</h3><span className="small muted">{shown.length}{shown.length !== evs.length ? ` of ${evs.length} (filtered)` : ''}</span></div>
      <EventList events={shown} />
      {subs.length > 0 && <p className="small muted">Includes: {subs.map((s) => s.name).join(', ')}.</p>}
      {(born.length > 0 || died.length > 0) && <><div className="section-title"><h3>People</h3></div>
        <ul className="list">
          {born.map((p) => <li key={`b${p.id}`}><Link to={`/people/${p.id}`}><span className="t who"><Face id={p.id} />{p.name}</span><span className="d">born {fmtDate(p.born?.date)}</span></Link></li>)}
          {died.map((p) => <li key={`d${p.id}`}><Link to={`/people/${p.id}`}><span className="t who"><Face id={p.id} />{p.name}</span><span className="d">died {fmtDate(p.died?.date)}</span></Link></li>)}
        </ul></>}
      {cases.length > 0 && <><div className="section-title"><h3>Case files</h3></div>
        <ul className="list">{cases.map((c) => <li key={c.id}><Link to={`/cases/${c.id}`}><span className="t">{c.title}</span></Link></li>)}</ul></>}
      <p className="small muted" style={{ marginTop: '1.5rem' }}>{l.coordsNote}</p>
    </div>
  );
}
