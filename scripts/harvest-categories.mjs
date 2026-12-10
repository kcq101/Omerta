#!/usr/bin/env node
// Harvest candidate index cards from Wikipedia categories of Sicilian mafiosi (it + en), then enrich each
// with Wikidata (dates, places, description). Output is a REVIEW LIST (harvest/categories-sicily.json).
import { writeFileSync, mkdirSync } from 'node:fs';
const UA = 'OMERTA-historical-atlas/0.1 (research harvest; https://github.com/kcq101/omerta)';
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const getJ = async (u) => { for (let i = 0; i < 6; i++) { await sleep(700); const r = await fetch(u, { headers: { 'User-Agent': UA } }); if (r.ok) return r.json(); await sleep(5000 * (i + 1)); } throw new Error('failed ' + u); };
mkdirSync('harvest', { recursive: true });
const SET = process.env.HARVEST_SET || 'sicily';
const ROOT_SETS = {
  sicily: { it: ['Categoria:Mafiosi italiani', 'Categoria:Collaboratori di giustizia', 'Categoria:Vittime di Cosa nostra'], en: ['Category:Sicilian mafiosi', 'Category:Pentiti', 'Category:Victims of the Sicilian Mafia'] },
  // Camorra, 'Ndrangheta and Sacra Corona Unita: members, cooperating witnesses and victims. Missing categories simply return nothing.
  south: { it: ['Categoria:Camorristi', "Categoria:'Ndranghetisti", 'Categoria:Membri della Sacra Corona Unita', 'Categoria:Vittime della camorra', "Categoria:Vittime della 'ndrangheta", 'Categoria:Collaboratori di giustizia'],
           en: ['Category:Camorristi', "Category:'Ndranghetisti", 'Category:Sacra Corona Unita members', 'Category:Victims of the Camorra', "Category:Victims of the 'Ndrangheta", 'Category:Pentiti'] },
};
const ROOTS = ROOT_SETS[SET];
const members = new Map(); // key lang:title -> {lang,title,cats:Set}
for (const [lang, roots] of Object.entries(ROOTS)) {
  const api = `https://${lang}.wikipedia.org/w/api.php?format=json&action=query`;
  const queue = roots.map((r) => [r, 0]); const seen = new Set();
  while (queue.length) {
    const [cat, depth] = queue.shift(); if (seen.has(cat)) continue; seen.add(cat);
    let cont = '';
    do {
      const j = await getJ(`${api}&list=categorymembers&cmlimit=500&cmtitle=${encodeURIComponent(cat)}${cont}`);
      for (const m of j.query.categorymembers) {
        if (m.ns === 14 && depth < 1) queue.push([m.title, depth + 1]);
        if (m.ns === 0) { const k = `${lang}:${m.title}`; if (!members.has(k)) members.set(k, { lang, title: m.title, cats: new Set() }); members.get(k).cats.add(cat); }
      }
      cont = j.continue ? `&cmcontinue=${encodeURIComponent(j.continue.cmcontinue)}` : '';
    } while (cont);
    console.log(lang, cat, members.size);
  }
}
// Map to Wikidata ids (50 titles per call)
const byQ = new Map();
for (const lang of ['it', 'en']) {
  const titles = [...members.values()].filter((m) => m.lang === lang);
  for (let i = 0; i < titles.length; i += 50) {
    const chunk = titles.slice(i, i + 50);
    const j = await getJ(`https://${lang}.wikipedia.org/w/api.php?format=json&action=query&prop=pageprops&ppprop=wikibase_item&redirects=1&titles=${encodeURIComponent(chunk.map((c) => c.title).join('|'))}`);
    for (const pg of Object.values(j.query.pages)) {
      const q = pg.pageprops?.wikibase_item; if (!q) continue;
      const m = chunk.find((c) => c.title === pg.title) ?? { cats: new Set() };
      if (!byQ.has(q)) byQ.set(q, { qid: q, cats: new Set(), titles: {} });
      const e = byQ.get(q); e.titles[lang] = pg.title; m.cats.forEach((c) => e.cats.add(c));
    }
  }
}
console.log('wikidata items', byQ.size);
const ids = [...byQ.keys()];
const claim = (ent, p) => ent.claims?.[p]?.[0]?.mainsnak?.datavalue?.value;
const placeIds = new Set();
for (let i = 0; i < ids.length; i += 50) {
  const j = await getJ(`https://www.wikidata.org/w/api.php?action=wbgetentities&format=json&props=labels|descriptions|claims|sitelinks&languages=it|en&ids=${ids.slice(i, i + 50).join('|')}`);
  for (const [q, ent] of Object.entries(j.entities)) {
    const e = byQ.get(q);
    const isHuman = (ent.claims?.P31 ?? []).some((c) => c.mainsnak?.datavalue?.value?.id === 'Q5');
    Object.assign(e, { human: isHuman, it: ent.labels?.it?.value, en: ent.labels?.en?.value, descIt: ent.descriptions?.it?.value, descEn: ent.descriptions?.en?.value,
      birth: claim(ent, 'P569')?.time ?? null, birthPrec: claim(ent, 'P569')?.precision ?? null, death: claim(ent, 'P570')?.time ?? null, deathPrec: claim(ent, 'P570')?.precision ?? null,
      birthPlaceQ: claim(ent, 'P19')?.id ?? null, deathPlaceQ: claim(ent, 'P20')?.id ?? null, image: claim(ent, 'P18') ?? null,
      itwiki: ent.sitelinks?.itwiki?.title ?? null, enwiki: ent.sitelinks?.enwiki?.title ?? null, cats: [...e.cats] });
    if (e.birthPlaceQ) placeIds.add(e.birthPlaceQ); if (e.deathPlaceQ) placeIds.add(e.deathPlaceQ);
  }
}
const places = {};
const pids = [...placeIds];
for (let i = 0; i < pids.length; i += 50) {
  const j = await getJ(`https://www.wikidata.org/w/api.php?action=wbgetentities&format=json&props=labels|claims&languages=it|en&ids=${pids.slice(i, i + 50).join('|')}`);
  for (const [q, ent] of Object.entries(j.entities)) { const c = claim(ent, 'P625'); places[q] = { it: ent.labels?.it?.value, en: ent.labels?.en?.value, coords: c ? [c.longitude, c.latitude] : null }; }
}
const out = [...byQ.values()].filter((e) => e.human).map((e) => ({ ...e, birthPlace: places[e.birthPlaceQ] ?? null, deathPlace: places[e.deathPlaceQ] ?? null }));
out.sort((a, b) => (a.it ?? a.en ?? '').localeCompare(b.it ?? b.en ?? ''));
writeFileSync(`harvest/categories-${SET}.json`, JSON.stringify({ generated: new Date().toISOString(), roots: ROOTS, count: out.length, people: out }, null, 1));
console.log('people:', out.length);
