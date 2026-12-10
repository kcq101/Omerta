# OMERTÀ: first assessment and development plan

_Written 10 December 2026 at the start of the build. It covers the nine items of the commission's "first assignment"._

## 1. The product vision

OMERTÀ is three products sharing one dataset:

1. **An atlas.** Geography is the entry point.
2. **A dossier archive.** People and their documented histories.
3. **An evidence system.** Every claim can be inspected.

The third is what makes it different from an encyclopedia or a true-crime site. It is also the hardest part, because the commission's own rules (no invention, unknowns left unknown, allegations never shown as convictions) make data entry slow and visual completeness impossible to fake. The design accepts this: an empty area is shown as empty, and an unknown birth date reads "Not established".

The main tension is with the requests for imagery and population targets. Authentic, legally usable mugshots are rare, and twenty to thirty people per region is achievable only if their research depth is honestly labelled. Both are handled below.

## 2. Architecture

- **Static single-page application with runtime-loaded data.** The historical knowledge graph is a set of JSON files (`public/data/*.json`) that the app fetches on load. The app code and the data are independent. A correction is a data change, validated automatically and published without rebuilding the app.
- **The knowledge graph lives in the data, not in a database.** People, organizations, locations, events, relationships, sources, case files, glossary and media are separate collections that reference one another by id. On load, the app builds in-memory indexes (relationships per entity, events per place, sources and the records that cite them). At the projected scale of a few thousand records this is instant, and it needs no server.
- **There is no backend yet.** There is nothing for a server to do until there are user accounts or in-app editing. See the Firebase evaluation below.

## 3. Technical stack

| Need | Choice | Why |
| --- | --- | --- |
| App | Vite + React 18 + TypeScript | Mature, fast, and easy to maintain |
| Map | d3-geo (SVG) + d3-zoom, using ISTAT boundaries (openpolis, CC-BY 4.0) | No tile server, API key or subscription. The map can take the archival styling, and it works offline |
| Relationship graph | Cytoscape.js + fcose layout | Handles thousands of nodes, supports per-edge styling and filtering, MIT licence. Loaded only on the graph page |
| Search | Fuse.js (client-side) | Covers names, aliases, events, places and sources with no search service |
| Fonts | Cormorant Garamond, Inter, IBM Plex Mono, self-hosted via Fontsource | No third-party font requests |
| Quality | `scripts/validate.mjs`, Vitest, GitHub Actions CI | Evidence rules are enforced on every push |

**Firebase evaluation.** Firebase **Hosting** is a good fit. It serves static files with a global CDN, and the free allowance on the Blaze plan comfortably covers a site like this, so it would cost nothing in practice. **Firestore and Authentication are not needed yet.** They become worthwhile only when one of these is wanted:
- (a) an in-app editor so corrections can be made without touching files, or
- (b) public submissions or user accounts.

Adding them now would introduce cost exposure, security rules and a second source of truth before the experience itself is finished. `firebase.json` is already in the repo, and deployment needs one-time sign-in by the owner. **Recommendation:** Firebase Hosting now, and Firestore later only for an editorial workflow.

**Decision (10 Dec 2026):** the owner chose GitHub Pages and no user accounts, because this is a project shared among friends. Firebase is not used. Deployment runs through GitHub Actions on every push to `main`.

## 4. The knowledge graph and source infrastructure

- **Every relationship is its own record.** Each has a category (family / hierarchy / association / succession), a type, start and end dates with an approximate flag, a classification, evidence, notes and an optional `dispute`. Competing accounts are stored as parallel records, each marked disputed. An example is who succeeded Riina.
- **Every fact on a person is its own record**, with date, text, classification, evidence and, for judicial claims, a mandatory `finding` stating what the court actually established. A conviction, an acquittal and "the press blamed him" are therefore stored and displayed differently.
- **Evidence references** point to a source record and can carry a locator (page or section), a verbatim quote and a note.
- **Source records** carry title, author or issuing body, date, URL, language, tier (primary / secondary / tertiary), kind (judicial, parliamentary, law enforcement, reference and so on), access status (consulted directly, or cited but not consulted), retrieval date and limitations.
- **Two separate axes are shown to the user:**
  - the *classification*, which says what kind of evidence supports the claim, using the six classes from the commission;
  - the *sourcing level*, which says how directly OMERTÀ has checked it.
  This avoids the trap of a "judicial" label that actually rests on an encyclopedia's summary of a newspaper report of a verdict.
- **Dates are partial strings** (`1958`, `1958-08`, `1958-08-02`) and are never padded into false precision.
- **Images** go in `media.json` and require source, licence, credit and URL. The validator rejects any image without them. At present there are none.

## 5. Research sources

Sources reached in this session:
- **Primary sources:**
  - The Corte d'Assise di Palermo judgment of 12 April 1995 (sentenza n. 9/95), from the Archivio Pio La Torre at the Camera dei Deputati.
  - The FBI's Pizza Connection case history.
- **Primary sources found but not yet read:**
  - The Antimafia Commission documents on camera.it and parlamento.it (many PDFs).
  - The Maxi Trial ordinanza volumes on the Tribunale di Palermo site.
- **Research index:** English Wikipedia, used only as an index. Each fact taken from it records the underlying reference the article cites, flagged as not yet consulted.

Planned priority order:
1. The Maxi Trial ordinanza-sentenza and the 1987 judgment.
2. The Antimafia Commission reports (VI, XI, XIII and XIV Legislature).
3. DIA semi-annual reports, for recent structure.
4. Caltanissetta judgments on Capaci and Via D'Amelio.
5. FBI records and US court opinions for the American connection.
6. Academic works: Dickie, Lupo, Paoli, Gambetta, Schneider & Schneider, Stille.

Bash cannot reach some of these hosts from this environment, but the web-fetch tool can.

## 6. The initial Sicily dataset

Delivered in this first pass: **29 people, 15 organizations and units, 36 events, 73 relationships and 32 sources.**

- **Corleone line:** Navarra, Leggio, Riina, Provenzano, and Leoluca, Calogero and Antonietta Bagarella.
- **The Palermo "losing faction":** Bontade, Inzerillo, Badalamenti.
- **Commission figures:** both Grecos, Calò, Bernardo Brusca.
- **Cooperating witnesses:** Buscetta, Contorno, Giovanni Brusca, Santino Di Matteo.
- **Trapani:** both Messina Denaros.
- **Magistrates and officials:** Falcone, Borsellino, Morvillo, Chinnici, Caponnetto, dalla Chiesa.
- **Victims:** Rizzotto, Giuseppe Di Matteo.
- **Three case files:**
  - Corleone;
  - Buscetta;
  - the Maxi Trial and the 1992 bombings.

**Next people to research:** Michele Cavataio, Rosario Riccobono, Filippo Marchese, Nitto Santapaola, the Graviano brothers, Salvatore Lo Piccolo, Antonino Giuffrè, Gaspare Mutolo, Francesco Marino Mannoia, Cesare Terranova, Boris Giuliano, Peppino Impastato and Pio La Torre. Each will be added only with sources.

## 7. Visual identity

The identity is dark and archival:
- **Colours:** near-black ink backgrounds, aged-paper dossier folders and an evidence drawer styled like a paper slip. A restrained burgundy marks emphasis, and muted gold marks links and dates.
- **Type:** Cormorant Garamond for headlines and narrative, Inter for interface text, and IBM Plex Mono for file numbers, dates and labels.
- **Classification colours:** each evidence class has a consistent colour (green for judicial, blue for official, ochre for corroborated, violet for testimony, rust for alleged, grey for unverified).
- **Restraint:** no gangster iconography and no stylised weapons. Portraits are neutral placeholders marked "No authenticated photograph on file" until a rights-cleared archival image exists.

## 8. Major risks

| Risk | Mitigation |
| --- | --- |
| **Encyclopedia dependence.** Most claims currently rest on Wikipedia's summaries | Labelled on every record and counted in the Evidence Room. Upgrading to primary sources is the main ongoing research task |
| **Fetch-tool summarisation errors.** The web tool summarises pages, so it can misread them | Verbatim quotes are requested for key claims, and conflicts the tool surfaced are recorded, not smoothed over. Human spot-checks are recommended for high-stakes claims |
| **Defamation and living people.** Several people are alive (Brusca, Bagarella, Calò, Contorno) | Only court outcomes and attributed statements are recorded, and allegations are labelled as allegations |
| **Image rights.** Italian "simple photographs" fall into the public domain 20 years after creation (Law 633/1941, art. 92), but establishing that per image is laborious | No image is shown until its provenance is recorded. A per-image rights review is proposed as a separate decision |
| **Territorial maps.** Mapping can imply false precision about criminal territory | Only present-day administrative boundaries and point locations are shown. There are no drawn "territories" |
| **Structural bias.** Imposing the Cosa Nostra model on the Camorra, 'Ndrangheta or SCU | Each organization has its own structure type. They stay empty until researched |
| **Accidental invention.** For example, a source naming a different survivor than memory suggests | When a source and memory disagree, the item is left out until verified. The Capaci survivors' names are deliberately withheld for this reason |

## 9. Implementation sequence

1. ✅ Foundation: architecture, visual identity, navigation, map, data model, evidence infrastructure, validator and CI.
2. 🟡 Sicily: the first 29 people are live. Next comes the primary-source upgrade (Maxi Trial and Antimafia Commission) and 10 to 15 more people.
3. 🟡 Relationship engine: the graph, the four filterable categories, the timeline slider and ego and organization views are live. Still to come are a dedicated hierarchical family-tree layout and an organization chart for a chosen year.
4. ⬜ Camorra, 'Ndrangheta and Sacra Corona Unita. Each needs its own structural model first.
5. ⬜ American connection.
6. ⬜ Refinement: imagery (after the rights decision), an editorial correction workflow (Firestore, if wanted), performance and accessibility.
