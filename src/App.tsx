import { useEffect, useState, lazy, Suspense } from 'react';
import { HashRouter, NavLink, Route, Routes, Link, useLocation } from 'react-router-dom';
import { buildGraph, GraphContext, loadDataset, type Graph } from './data/store';
import { EvidenceProvider } from './components/Evidence';
import { SearchOverlay } from './components/Search';
import { Soundtrack } from './components/Soundtrack';
import { ExploreItaly } from './pages/ExploreItaly';
import { People, PersonPage } from './pages/People';
import { Organizations, OrgPage } from './pages/Organizations';
import { Cases, CasePage } from './pages/Cases';
import { Timeline, EventPage } from './pages/Timeline';
import { American } from './pages/American';
import { EvidenceRoom, SourcePage } from './pages/EvidenceRoom';
import { Stories } from './pages/Stories';
const Network = lazy(() => import('./pages/Network')); // Cytoscape is loaded only when the graph is opened

const NAV = [
  ['/', 'Explore Italy'], ['/organizations', 'Organizations'], ['/people', 'People'], ['/stories', 'Life Stories'], ['/network', 'Family Trees'],
  ['/cases', 'Case Files'], ['/timeline', 'Timeline'], ['/american-connection', 'American Connection'], ['/evidence', 'Evidence Room'],
] as const;

function ScrollTop() { const { pathname } = useLocation(); useEffect(() => { window.scrollTo(0, 0); }, [pathname]); return null; }

function Shell() {
  const [search, setSearch] = useState(false);
  const loc = useLocation();
  useEffect(() => setSearch(false), [loc.pathname]);
  useEffect(() => { const a = document.querySelector<HTMLElement>('.nav a.active'); const n = a?.parentElement; if (a && n) n.scrollLeft = a.offsetLeft - (n.clientWidth - a.offsetWidth) / 2; }, [loc.pathname]);
  useEffect(() => {
    const k = (e: KeyboardEvent) => { if ((e.key === 'k' && (e.metaKey || e.ctrlKey)) || (e.key === '/' && !(e.target as HTMLElement).closest('input'))) { e.preventDefault(); setSearch(true); } };
    window.addEventListener('keydown', k); return () => window.removeEventListener('keydown', k);
  }, []);
  return (
    <div className="shell">
      <ScrollTop />
      <header className="masthead">
        <div className="mast-top">
          <div className="mast-note"><b>An evidence-based atlas</b>Italian organized crime, from the documents</div>
          <Link to="/" className="brand" aria-label="OMERTÀ, home"><b>OMERT<span>À</span></b></Link>
          <div className="mast-right">
            <Soundtrack />
            <button className="search-btn" onClick={() => setSearch(true)} aria-label="Search the archive">
              <svg width="14" height="14" viewBox="0 0 14 14" aria-hidden><circle cx="6" cy="6" r="4.6" fill="none" stroke="currentColor" strokeWidth="1.3" /><path d="M9.4 9.4 13 13" stroke="currentColor" strokeWidth="1.3" /></svg>
              <span className="lbl">Search the archive</span><kbd>/</kbd>
            </button>
          </div>
        </div>
        <div className="mast-rule" />
        <nav className="nav">{NAV.map(([to, l]) => <NavLink key={to} to={to} end={to === '/'}>{l}</NavLink>)}</nav>
      </header>
      <main>
        <Suspense fallback={<div className="loading">LOADING…</div>}>
          <Routes>
            <Route path="/" element={<ExploreItaly />} />
            <Route path="/explore/region/:region" element={<ExploreItaly />} />
            <Route path="/explore/place/:place" element={<ExploreItaly />} />
            <Route path="/organizations" element={<Organizations />} />
            <Route path="/organizations/:id" element={<OrgPage />} />
            <Route path="/people" element={<People />} />
            <Route path="/people/:id" element={<PersonPage />} />
            <Route path="/stories" element={<Stories />} />
            <Route path="/network" element={<Network />} />
            <Route path="/cases" element={<Cases />} />
            <Route path="/cases/:id" element={<CasePage />} />
            <Route path="/timeline" element={<Timeline />} />
            <Route path="/timeline/:id" element={<EventPage />} />
            <Route path="/american-connection" element={<American />} />
            <Route path="/evidence" element={<EvidenceRoom />} />
            <Route path="/evidence/source/:id" element={<SourcePage />} />
            <Route path="*" element={<div className="page"><h1>Not in the record</h1><p><Link className="link" to="/">Return to the map</Link></p></div>} />
          </Routes>
        </Suspense>
      </main>
      <footer className="footer">
        <span>OMERTÀ is a nonfiction research project. Unknowns are left unknown; allegations are labelled as allegations.</span>
        <span>Boundaries © ISTAT, CC-BY 4.0 (via openpolis). <Link className="link" to="/evidence">How evidence is classified</Link> · <Link className="link" to="/evidence#photo-credits">Photo credits</Link></span>
      </footer>
      {search && <SearchOverlay onClose={() => setSearch(false)} />}
    </div>
  );
}

export function App() {
  const [g, setG] = useState<Graph | null>(null); const [err, setErr] = useState<string | null>(null);
  useEffect(() => { loadDataset().then((d) => setG(buildGraph(d))).catch((e) => setErr(String(e))); }, []);
  if (err) return <div className="loading">Could not load the archive: {err}</div>;
  if (!g) return <div className="loading">OPENING THE ARCHIVE…</div>;
  return (
    <GraphContext.Provider value={g}>
      <HashRouter><EvidenceProvider><Shell /></EvidenceProvider></HashRouter>
    </GraphContext.Provider>
  );
}
