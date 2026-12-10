#!/usr/bin/env node
// Harvest candidate index cards from Wikidata: people linked to Cosa Nostra (member of / affiliation)
// or with occupation "mafioso". Output is a REVIEW LIST (harvest/wikidata-sicily.json), never imported automatically.
import { writeFileSync, mkdirSync } from 'node:fs';
const UA = 'OMERTA-historical-atlas/0.1 (research harvest; https://github.com/kcq101/omerta)';
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const getJ = async (u) => { for (let i = 0; i < 5; i++) { const r = await fetch(u, { headers: { 'User-Agent': UA, Accept: 'application/sparql-results+json' } }); if (r.ok) return r.json(); await sleep(4000 * (i + 1)); } throw new Error('failed ' + u); };
const search = async (q, lang = 'en') => (await getJ(`https://www.wikidata.org/w/api.php?action=wbsearchentities&format=json&language=${lang}&limit=5&search=${encodeURIComponent(q)}`)).search.map((s) => ({ id: s.id, label: s.label, description: s.description }));
mkdirSync('harvest', { recursive: true });
const orgHits = [...await search('Sicilian Mafia'), ...await search('Cosa Nostra', 'it')];
const occHits = [...await search('mafioso')];
console.log('org candidates', orgHits); console.log('occupation candidates', occHits);
const orgIds = [...new Set(orgHits.filter((h) => /mafia|cosa nostra/i.test(`${h.label} ${h.description}`) && !/film|novel|book|band|album|game|series/i.test(h.description ?? '')).map((h) => h.id))].slice(0, 3);
const occIds = [...new Set(occHits.filter((h) => /^mafios/i.test(h.label)).map((h) => h.id))].slice(0, 2);
console.log('using orgs', orgIds, 'occupations', occIds);
const q = `SELECT ?p ?en ?it ?descEn ?descIt ?birth ?death ?bpLabel ?bpCoord ?dpLabel ?dpCoord ?img ?enwiki ?itwiki (GROUP_CONCAT(DISTINCT ?convLabel; separator="|") AS ?convicted) (GROUP_CONCAT(DISTINCT ?nick; separator="|") AS ?nicks) WHERE {
  { VALUES ?org { ${orgIds.map((x) => 'wd:' + x).join(' ')} } { ?p wdt:P463 ?org } UNION { ?p wdt:P1416 ?org } }
  UNION { VALUES ?occ { ${occIds.map((x) => 'wd:' + x).join(' ')} } ?p wdt:P106 ?occ . ?p wdt:P27|wdt:P19/wdt:P17 wd:Q38 . }
  ?p wdt:P31 wd:Q5 .
  OPTIONAL { ?p rdfs:label ?en FILTER(lang(?en)='en') } OPTIONAL { ?p rdfs:label ?it FILTER(lang(?it)='it') }
  OPTIONAL { ?p schema:description ?descEn FILTER(lang(?descEn)='en') } OPTIONAL { ?p schema:description ?descIt FILTER(lang(?descIt)='it') }
  OPTIONAL { ?p wdt:P569 ?birth } OPTIONAL { ?p wdt:P570 ?death }
  OPTIONAL { ?p wdt:P19 ?bp . ?bp rdfs:label ?bpLabel FILTER(lang(?bpLabel)='it') OPTIONAL { ?bp wdt:P625 ?bpCoord } }
  OPTIONAL { ?p wdt:P20 ?dp . ?dp rdfs:label ?dpLabel FILTER(lang(?dpLabel)='it') OPTIONAL { ?dp wdt:P625 ?dpCoord } }
  OPTIONAL { ?p wdt:P18 ?img }
  OPTIONAL { ?enwiki schema:about ?p ; schema:isPartOf <https://en.wikipedia.org/> }
  OPTIONAL { ?itwiki schema:about ?p ; schema:isPartOf <https://it.wikipedia.org/> }
  OPTIONAL { ?p wdt:P1399 ?conv . ?conv rdfs:label ?convLabel FILTER(lang(?convLabel)='en') }
  OPTIONAL { ?p wdt:P1449 ?nick }
} GROUP BY ?p ?en ?it ?descEn ?descIt ?birth ?death ?bpLabel ?bpCoord ?dpLabel ?dpCoord ?img ?enwiki ?itwiki`;
const j = await getJ(`https://query.wikidata.org/sparql?format=json&query=${encodeURIComponent(q)}`);
const v = (b, k) => b[k]?.value ?? null;
const byId = new Map();
for (const b of j.results.bindings) {
  const id = v(b, 'p').split('/').pop();
  if (byId.has(id)) continue;
  byId.set(id, { qid: id, en: v(b, 'en'), it: v(b, 'it'), descEn: v(b, 'descEn'), descIt: v(b, 'descIt'), birth: v(b, 'birth'), death: v(b, 'death'),
    birthPlace: v(b, 'bpLabel'), birthCoord: v(b, 'bpCoord'), deathPlace: v(b, 'dpLabel'), deathCoord: v(b, 'dpCoord'), image: v(b, 'img'),
    enwiki: v(b, 'enwiki'), itwiki: v(b, 'itwiki'), convicted: v(b, 'convicted') || null, nicknames: v(b, 'nicks') || null });
}
const out = [...byId.values()].sort((a, b) => (a.it ?? a.en ?? '').localeCompare(b.it ?? b.en ?? ''));
writeFileSync('harvest/wikidata-sicily.json', JSON.stringify({ generated: new Date().toISOString(), orgIds, occIds, count: out.length, people: out }, null, 1));
console.log('people:', out.length);
