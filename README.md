# OMERTÀ — The Italian Underworld

An interactive, evidence-based historical atlas of Italian organized crime and its international connections.

**Status:** Phase 1 (foundation) in progress, Phase 2 (Sicily / Cosa Nostra) research under way.

## Principles

- Nonfiction only. No invented people, relationships, quotations, images, sources or URLs.
- Every relationship is its own record with its own evidence.
- Unknown stays unknown. Disputed is labelled disputed. An allegation is never shown as a conviction.
- Each claim carries an evidence classification (judicial · official · corroborated · testimony · alleged/disputed · unknown) **and** a sourcing level that says whether the underlying record was actually consulted.

## Stack (planned)

- Vite + React + TypeScript, static single-page app
- D3 (d3-geo) for the map of Italy, using ISTAT administrative boundaries (via openpolis/geojson-italy, CC-BY 4.0)
- Cytoscape.js for the relationship graph
- Historical data as JSON files in `public/data/`, loaded at runtime, so corrections need no rebuild
- `npm run validate` — automated data-integrity and evidence checks
