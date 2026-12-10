#!/usr/bin/env node
// Broad pass (Kevin, 2026-12-10: "photo search across all index cards and faces"): for people with no
// accepted image, collect (1) the Wikidata image (P18), (2) lead images of every Wikipedia language
// edition linked from the person's Wikidata item, and (3) Commons file-search hits for the exact name.
// Output is a review list only (candidates-broad/); nothing is added to the site without human review.
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
const UA = 'OMERTA-historical-atlas/0.1 (image provenance check; https://github.com/kcq101/omerta)';
const only = (process.env.PEOPLE || '').split(',').filter(Boolean);
const [shard, shards] = [Number(process.env.SHARD || 0), Number(process.env.SHARDS || 1)];
const people = JSON.parse(readFileSync('public/data/people.json', 'utf8')).filter((p) => !p.image && (!only.length || only.includes(p.id))).filter((_, i) => i % shards === shard);
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const fetchPaced = async (u) => { for (let i = 0; i < 6; i++) { await sleep(1000); const r = await fetch(u, { headers: { 'User-Agent': UA } }); if (r.status !== 429) return r; await sleep(5000 * (i + 1)); } throw new Error('429 after retries'); };
const get = async (u) => { const r = await fetchPaced(u); if (!r.ok) throw new Error(`${r.status}`); return r.json(); };
const strip = (h) => (h ?? '').replace(/<[^>]+>/g, '').replace(/\s+/g, ' ').trim();
const SKIP = /(Flag|Coat_of_arms|Stemma|Logo|Icon|Commons-logo|Wiki|Edit-clear|Question_book|Disambig|Map|Mappa|Locator|\.svg$)/i;
const titles = JSON.parse(readFileSync('scripts/wiki-titles.json', 'utf8'));
const qidOf = (p) => (JSON.stringify(p).match(/"locator":\s*"(Q\d+)"/) || [])[1];
const CAPI = 'https://commons.wikimedia.org/w/api.php?format=json&action=query';
mkdirSync('candidates-broad', { recursive: true });
const out = [];
for (const p of people) {
  const files = new Map(); // title -> { api, via }
  let q = qidOf(p);
  if (!q && titles[p.id]?.en) { // no Wikidata locator recorded: resolve the item from the English Wikipedia title
    try { const j = await get(`https://www.wikidata.org/w/api.php?format=json&action=wbgetentities&props=info&sites=enwiki&titles=${encodeURIComponent(titles[p.id].en)}`); q = Object.keys(j.entities).find((k) => /^Q\d+$/.test(k)); } catch (err) { console.log(p.id, 'qid', err.message); }
  }
  if (q) {
    try {
      const j = await get(`https://www.wikidata.org/w/api.php?format=json&action=wbgetentities&props=claims|sitelinks&ids=${q}`);
      const e = j.entities[q];
      for (const c of e.claims?.P18 ?? []) { const f = c.mainsnak?.datavalue?.value; if (f) files.set(`File:${f}`, { api: CAPI, via: `wikidata P18 (${q})` }); }
      for (const [site, sl] of Object.entries(e.sitelinks ?? {})) {
        const m = site.match(/^([a-z_]+)wiki$/); if (!m || m[1] === 'commons' || m[1] === 'species') continue;
        const lang = m[1].replace(/_/g, '-');
        const api = `https://${lang}.wikipedia.org/w/api.php?format=json&action=query&redirects=1`;
        try {
          const r = await get(`${api}&prop=pageimages|images&imlimit=30&piprop=name&titles=${encodeURIComponent(sl.title)}`);
          for (const pg of Object.values(r.query.pages)) {
            if (pg.pageimage && !SKIP.test(pg.pageimage)) files.set(`File:${pg.pageimage}`, { api, via: `${lang}wiki lead image (${sl.title})` });
            for (const im of pg.images ?? []) if (!SKIP.test(im.title) && !files.has(im.title)) files.set(im.title, { api, via: `${lang}wiki:${sl.title}` });
          }
        } catch (err) { console.log(p.id, lang, err.message); }
      }
    } catch (err) { console.log(p.id, 'wikidata', err.message); }
  }
  try {
    const name = p.name.replace(/\s*\([^)]*\)/g, '').replace(/["“”][^"“”]*["“”]\s*/g, '').trim();
    const s = await get(`${CAPI}&list=search&srnamespace=6&srlimit=8&srsearch=${encodeURIComponent(`"${name}"`)}`);
    for (const h of s.query.search) if (!files.has(h.title)) files.set(h.title, { api: CAPI, via: 'commons name search' });
  } catch (err) { console.log(p.id, 'commons', err.message); }
  const cands = [];
  for (const [title, { api, via }] of [...files].slice(0, 15)) {
    try {
      const j = await get(`${api}&prop=imageinfo&iiprop=url|extmetadata|user|mime|size&iiurlwidth=640&titles=${encodeURIComponent(title)}`);
      const pg = Object.values(j.query.pages)[0]; const i = pg.imageinfo?.[0]; if (!i || !/image\/(jpeg|png)/.test(i.mime)) continue;
      const m = i.extmetadata ?? {};
      const c = { file: title, via, repo: pg.imagerepository, page: i.descriptionurl, thumb: i.thumburl, width: i.width, height: i.height, uploader: i.user,
        license: strip(m.LicenseShortName?.value), licenseUrl: m.LicenseUrl?.value ?? null, artist: strip(m.Artist?.value), credit: strip(m.Credit?.value).slice(0, 300),
        date: strip(m.DateTimeOriginal?.value), description: strip(m.ImageDescription?.value).slice(0, 500), categories: strip(m.Categories?.value).slice(0, 300), usageTerms: strip(m.UsageTerms?.value) };
      const r = await fetchPaced(i.thumburl);
      if (r.ok) { c.localThumb = `${p.id}--${cands.length}.jpg`; writeFileSync(`candidates-broad/${c.localThumb}`, Buffer.from(await r.arrayBuffer())); }
      cands.push(c);
    } catch (err) { console.log(p.id, title, err.message); }
  }
  out.push({ person: p.id, qid: q ?? null, candidates: cands });
  console.log(`${p.id}: ${cands.length}`);
  writeFileSync('candidates-broad/candidates.json', JSON.stringify(out, null, 1));
}
writeFileSync('candidates-broad/candidates.json', JSON.stringify(out, null, 1));
