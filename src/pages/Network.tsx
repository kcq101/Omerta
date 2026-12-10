import { useEffect, useMemo, useRef, useState } from 'react';
import { Link, useSearchParams } from 'react-router-dom';
import cytoscape, { type Core } from 'cytoscape';
// @ts-expect-error: no bundled types
import fcose from 'cytoscape-fcose';
cytoscape.use(fcose);
import { useGraph } from '../data/store';
import { useEvidence } from '../components/Evidence';
import { activeIn, yearOf, fmtDate } from '../data/dates';
import { CAT_COLOR, CAT_LINE, CAT_LABEL, REL_LABEL, CLASS_SHORT } from '../data/labels';
import type { RelCategory, Relationship } from '../data/types';
import { relPeriod } from '../components/bits';

const CATS: RelCategory[] = ['family', 'hierarchy', 'association', 'succession'];

export default function Network() {
  const g = useGraph(); const open = useEvidence();
  const [params, setParams] = useSearchParams();
  const focus = params.get('focus'); const orgFocus = params.get('org');
  const [cats, setCats] = useState<Set<RelCategory>>(new Set(CATS));
  const [year, setYear] = useState(1982); const [allTime, setAllTime] = useState(true); const [undated, setUndated] = useState(true);
  const [hideWeak, setHideWeak] = useState(false);
  const [sel, setSel] = useState<string | null>(focus);
  const ref = useRef<HTMLDivElement>(null); const cyRef = useRef<Core>();

  // Scope: whole archive, an ego network (2 steps) or an organization's network
  const scopeRels = useMemo(() => {
    let rels = g.relationships;
    if (orgFocus) {
      const members = new Set([...(g.peopleOfOrg.get(orgFocus) || [])]);
      g.organizations.filter((o) => o.parent === orgFocus).forEach((o) => g.peopleOfOrg.get(o.id)?.forEach((p) => members.add(p)));
      rels = rels.filter((r) => members.has(r.from) || members.has(r.to) || r.to === orgFocus || r.org === orgFocus);
    } else if (focus) {
      const n1 = new Set([focus]); g.relsOf.get(focus)?.forEach((r) => { n1.add(r.from); n1.add(r.to); });
      const n2 = new Set(n1); [...n1].forEach((n) => g.person.has(n) && g.relsOf.get(n)?.forEach((r) => { n2.add(r.from); n2.add(r.to); }));
      rels = rels.filter((r) => n2.has(r.from) && n2.has(r.to));
    }
    return rels;
  }, [g, focus, orgFocus]);

  useEffect(() => {
    if (!ref.current) return;
    const nodes = new Set<string>(); scopeRels.forEach((r) => { nodes.add(r.from); nodes.add(r.to); });
    if (focus) nodes.add(focus);
    const cy = cytoscape({
      container: ref.current, minZoom: 0.15, maxZoom: 3,
      elements: [
        ...[...nodes].map((id) => { const m = g.person.get(id)?.image ? g.mediaById.get(g.person.get(id)!.image!) : null; return { data: { id, label: g.name(id), kind: g.person.has(id) ? 'person' : 'org', cat: g.person.get(id)?.category ?? 'org', ...(m ? { img: m.url, focus: m.focus ?? '50% 30%' } : {}) }, classes: m ? 'photo' : '' }; }),
        ...scopeRels.map((r) => ({ data: { id: r.id, source: r.from, target: r.to, cat: r.category, cls: r.classification, label: r.category === 'hierarchy' ? (r.role ?? '') : (REL_LABEL[r.type] ?? r.type) } })),
      ],
      style: [
        { selector: 'node', style: { 'background-color': '#F2EBDD', 'border-width': 1.2, 'border-color': '#292720', label: 'data(label)', color: '#292720', 'font-size': 10.5, 'font-family': 'Inter, sans-serif', 'text-valign': 'bottom', 'text-margin-y': 4, width: 20, height: 20, 'text-outline-color': '#E8DFC9', 'text-outline-width': 2.5 } },
        { selector: 'node[cat="mafia"]', style: { 'background-color': '#E9D7CF', 'border-color': '#813D3B' } },
        { selector: 'node[cat="cooperator"]', style: { 'background-color': '#E6E3D2', 'border-color': '#77745C' } },
        { selector: 'node[cat="magistrate"], node[cat="law-enforcement"]', style: { 'background-color': '#E1E3DF', 'border-color': '#5c6566' } },
        { selector: 'node.photo', style: { 'background-image': 'data(img)', 'background-fit': 'cover', 'background-image-containment': 'inside', width: 36, height: 36, 'border-width': 2.5, 'background-position-y': '30%', 'background-image-opacity': 1 } as cytoscape.Css.Node },
        { selector: 'node[kind="org"]', style: { shape: 'rectangle', width: (n: cytoscape.NodeSingular) => String(n.data('label')).length * 6.6 + 18, height: 24, 'background-color': '#F2EBDD', 'border-width': 1, 'border-color': '#292720', 'border-style': 'double', 'text-valign': 'center', 'text-margin-y': 0, color: '#292720', 'font-family': 'Bodoni Moda, Georgia, serif', 'font-style': 'italic', 'font-size': 13, 'text-outline-width': 0 } },
        { selector: 'edge', style: { width: 1.3, 'curve-style': 'bezier', 'line-color': '#777F80', opacity: 0.9, 'target-arrow-shape': 'none', 'arrow-scale': 0.8, label: '', 'font-size': 9, 'font-family': 'Source Serif 4, Georgia, serif', 'font-style': 'italic', color: '#292720', 'text-rotation': 'autorotate', 'text-outline-color': '#F2EBDD', 'text-outline-width': 2.5 } },
        ...CATS.map((c) => ({ selector: `edge[cat="${c}"]`, style: { 'line-color': CAT_COLOR[c], 'target-arrow-color': CAT_COLOR[c], 'line-style': CAT_LINE[c] } })),
        { selector: 'edge[cat="hierarchy"]', style: { 'target-arrow-shape': 'triangle-backcurve', width: 1.5 } },
        { selector: 'edge[cat="family"]', style: { width: 1.8 } },
        { selector: 'edge[cat="succession"]', style: { 'target-arrow-shape': 'triangle', width: 1.8 } },
        { selector: 'edge[cls="alleged"], edge[cls="testimony"]', style: { opacity: 0.45 } },
        { selector: 'edge:selected, edge.hover', style: { label: 'data(label)', width: 2.6, opacity: 1 } },
        { selector: 'node:selected', style: { 'border-width': 3, 'border-color': '#813D3B', 'overlay-opacity': 0 } },
        { selector: '.dead', style: { opacity: 0.3 } },
        { selector: '.hidden', style: { display: 'none' } },
      ],
      layout: { name: 'fcose', animate: false, quality: 'proof', randomize: true, nodeRepulsion: () => 12000, idealEdgeLength: (e: cytoscape.EdgeSingular) => (e.data('cat') === 'hierarchy' ? 130 : 90), edgeElasticity: () => 0.3, gravity: 0.15, gravityRange: 2.4, nodeSeparation: 90, padding: 40, packComponents: true } as unknown as cytoscape.LayoutOptions,
    });
    cy.on('tap', 'node', (e) => setSel(e.target.id()));
    cy.on('tap', 'edge', (e) => {
      const r = g.relationships.find((x) => x.id === e.target.id()); if (!r) return;
      open({ title: `${g.name(r.from)} — ${g.name(r.to)}`, subtitle: `${CAT_LABEL[r.category]}: ${r.role ?? REL_LABEL[r.type] ?? r.type} · ${relPeriod(r)}`, classification: r.classification, evidence: r.evidence, notes: r.notes, dispute: r.dispute });
    });
    cy.on('mouseover', 'edge', (e) => e.target.addClass('hover')); cy.on('mouseout', 'edge', (e) => e.target.removeClass('hover'));
    if (focus) cy.$id(focus).select();
    // Phones: a whole-network fit makes faces dot-sized, so start closer in and let people pan.
    if (cy.width() < 600 && cy.zoom() < 0.75) {
      const f = focus ? cy.$id(focus) : cy.collection();
      cy.zoom(0.75); cy.center(f.nonempty() ? f : cy.nodes().sort((a, b) => b.degree(false) - a.degree(false)).first());
    }
    cyRef.current = cy;
    return () => cy.destroy();
  }, [g, scopeRels, focus, open]);

  // Apply filters and the timeline without re-running layout, so positions stay stable as the year changes
  useEffect(() => {
    const cy = cyRef.current; if (!cy) return;
    cy.batch(() => {
      cy.edges().forEach((e) => {
        const r = g.relationships.find((x) => x.id === e.id()) as Relationship;
        const show = cats.has(r.category) && (allTime || activeIn(year, r.start, r.end, undated)) && !(hideWeak && (r.classification === 'alleged' || r.classification === 'testimony'));
        e.toggleClass('hidden', !show);
      });
      cy.nodes().forEach((n) => {
        const visibleEdges = n.connectedEdges().filter((e) => !e.hasClass('hidden')).length;
        n.toggleClass('hidden', visibleEdges === 0 && n.id() !== focus);
        const p = g.person.get(n.id());
        const by = yearOf(p?.born?.date), dy = yearOf(p?.died?.date);
        n.toggleClass('dead', !allTime && !!p && ((dy !== null && dy < year) || (by !== null && by > year)));
      });
    });
  }, [cats, year, allTime, undated, hideWeak, g, scopeRels, focus]);

  const toggle = (c: RelCategory) => setCats((s) => { const n = new Set(s); if (n.has(c)) n.delete(c); else n.add(c); return n; });
  const sp = sel ? g.person.get(sel) : null; const so = sel ? g.org.get(sel) : null;
  const selRels = sel ? (g.relsOf.get(sel) || []).filter((r) => cats.has(r.category) && (allTime || activeIn(year, r.start, r.end, undated))) : [];

  return (
    <div className="graph-wrap">
      <div className="graph-stage">
        <div className="cy" ref={ref} />
        <div className="map-controls">
          <div className="row">{CATS.map((c) => <button key={c} className={`chip ${cats.has(c) ? 'on' : ''}`} onClick={() => toggle(c)}><span className="swatch" style={{ borderTopColor: CAT_COLOR[c], borderTopStyle: CAT_LINE[c] }} />{CAT_LABEL[c]}</button>)}</div>
          <div className="row">
            <button className={`chip ${hideWeak ? 'on' : ''}`} onClick={() => setHideWeak(!hideWeak)}>Hide alleged & testimony-only</button>
            <button className={`chip ${undated ? 'on' : ''}`} onClick={() => setUndated(!undated)}>Include undated links</button>
            {(focus || orgFocus) && <button className="chip" onClick={() => { setParams({}); setSel(null); }}>Show whole archive ✕</button>}
          </div>
          <div className="row">
            <select className="field" value={orgFocus ?? ''} onChange={(e) => { setSel(null); setParams(e.target.value ? { org: e.target.value } : {}); }} aria-label="Start from a family">
              <option value="">Start from a family or clan…</option>
              {g.organizations.filter((o) => o.kind !== 'organization' && (g.peopleOfOrg.get(o.id)?.size ?? 0) >= 4).sort((a, b) => a.name.localeCompare(b.name)).map((o) => <option key={o.id} value={o.id}>{o.name} ({g.peopleOfOrg.get(o.id)!.size})</option>)}
            </select>
          </div>
        </div>
        <div className="timebar">
          <button className={`chip ${allTime ? 'on' : ''}`} onClick={() => setAllTime(!allTime)}>{allTime ? 'All periods' : 'By year'}</button>
          <span className="yr" style={{ opacity: allTime ? 0.35 : 1 }}>{year}</span>
          <input type="range" min={1940} max={2023} value={year} onChange={(e) => { setYear(+e.target.value); setAllTime(false); }} aria-label="Year" />
        </div>
      </div>
      <aside className="graph-side">
        <div className="kicker">Family trees & networks</div>
        <h2 style={{ fontSize: '1.5rem' }}>{focus ? `Around ${g.name(focus)}` : orgFocus ? g.name(orgFocus) : 'The whole archive'}</h2>
        <p className="small muted">Each line is a separately sourced record. Select a line to open its evidence, or a node to see its links. Move the slider to see only the relationships documented as active in that year. Faded people were not alive in the selected year.</p>
        <div className="small" style={{ margin: '.6rem 0 1rem' }}>
          {CATS.map((c) => <div key={c} className="legend-row"><span className="swatch" style={{ borderTopColor: CAT_COLOR[c], borderTopStyle: CAT_LINE[c] }} />{CAT_LABEL[c]}{c === 'association' ? ' (dashed)' : c === 'succession' ? ' (dotted, arrow → successor)' : c === 'hierarchy' ? ' (person → body)' : ''}</div>)}
          <div className="muted">Faint lines rest on testimony or allegation.</div>
        </div>
        {sp && <div className="card">
          <div className="kicker">{sp.role}</div><h3>{sp.name}</h3>
          <div className="small muted">{fmtDate(sp.born?.date)} – {sp.died ? fmtDate(sp.died.date) : ''}</div>
          <p className="small"><Link className="link" to={`/people/${sp.id}`}>Open dossier →</Link> · <Link className="link" to={`/network?focus=${sp.id}`} onClick={() => setSel(sp.id)}>Centre graph here</Link></p>
        </div>}
        {so && <div className="card"><div className="kicker">{so.kind}</div><h3>{so.name}</h3><p className="small"><Link className="link" to={`/organizations/${so.id}`}>Open organization →</Link></p></div>}
        {sel && <ul className="list" style={{ marginTop: '.8rem' }}>
          {selRels.map((r) => {
            const other = r.from === sel ? r.to : r.from;
            return <li key={r.id}><button onClick={() => open({ title: `${g.name(r.from)} — ${g.name(r.to)}`, subtitle: relPeriod(r), classification: r.classification, evidence: r.evidence, notes: r.notes, dispute: r.dispute })}>
              <span className="t"><span className="swatch" style={{ borderTopColor: CAT_COLOR[r.category], borderTopStyle: CAT_LINE[r.category] }} />{r.role ?? REL_LABEL[r.type]}: {g.name(other)}</span>
              <span className="d">{CLASS_SHORT[r.classification]}</span></button></li>;
          })}
        </ul>}
      </aside>
    </div>
  );
}
