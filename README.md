# OMERTÀ — The Italian Underworld

An interactive, evidence-based historical atlas of Italian organized crime and its international connections.

**Status:** Phase 1 (foundation) complete. Phase 2 (Sicily / Cosa Nostra): first 29 people, 36 events and 73 relationships live, with the primary-source upgrade in progress.

## Principles

- Nonfiction only. No invented people, relationships, quotations, images, sources or URLs.
- Every relationship is its own record with its own evidence.
- Unknown stays unknown. Disputed is labelled disputed. An allegation is never shown as a conviction.
- Each claim carries an evidence classification (judicial · official · corroborated · testimony · alleged/disputed · unknown) **and** a sourcing level that says whether the underlying record was actually consulted.

## Stack

- Vite + React + TypeScript, static single-page app
- D3 (d3-geo) for the map of Italy, using ISTAT administrative boundaries (via openpolis/geojson-italy, CC-BY 4.0)
- Cytoscape.js for the relationship graph
- Historical data as JSON files in `public/data/`, loaded at runtime, so corrections need no rebuild
- `npm run validate` — automated data-integrity and evidence checks

## Run it

```bash
npm install
npm run dev        # http://localhost:5173
npm run validate   # evidence and integrity checks on public/data
npm test           # unit + data tests
npm run build      # static site in dist/
```

## Data

`public/data/*.json` is the archive. Edit a record, run `npm run validate`, then publish. The app loads the data at runtime, so no rebuild is needed for corrections. See `docs/ASSESSMENT.md` for the schema, the evidence rules and the roadmap.

## Deploy

Every push to `main` is validated, tested, built and published to GitHub Pages by `.github/workflows/pages.yml` (repository Settings → Pages → Source: GitHub Actions). Live site: https://kcq101.github.io/omerta/
