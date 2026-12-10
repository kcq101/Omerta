#!/usr/bin/env node
// PD-Italy pass (Kevin's decision, 2026-12-10): for people with no accepted image, list every file used
// on their Italian and English Wikipedia articles (including it.wikipedia local "PD-Italia" files that
// Commons does not host), plus Commons PD-Italy search hits. Output is a review list only (candidates-it/).
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
const UA = 'OMERTA-historical-atlas/0.1 (image provenance check; https://github.com/kcq101/omerta)';
const people = JSON.parse(readFileSync('public/data/people.json', 'utf8')).filter((p) => !p.image);
const titles = JSON.parse(readFileSync('scripts/wiki-titles.json', 'utf8'));
const get = async (u) => { const r = await fetch(u, { headers: { 'User-Agent': UA } }); if (!r.ok) throw new Error(`${r.status}`); return r.json(); };
const strip = (h) => (h ?? '').replace(/<[^>]+>/g, '').replace(/\s+/g, ' ').trim();
const SKIP = /(Flag|Coat_of_arms|Stemma|Logo|Icon|Commons-logo|Wiki|Edit-clear|Question_book|Disambig|Map|Mappa|Locator|\.svg$)/i;
mkdirSync('candidates-it', { recursive: true });
const out = [];
for (const p of people) {
  const files = new Map(); // title -> { api, via }
  for (const lang of ['it', 'en']) {
    const t = titles[p.id]?.[lang]; if (!t) continue;
    const api = `https://${lang}.wikipedia.org/w/api.php?format=json&action=query&redirects=1`;
    try {
      const j = await get(`${api}&prop=images|pageimages&imlimit=50&piprop=name&titles=${encodeURIComponent(t)}`);
      for (const pg of Object.values(j.query.pages)) {
        for (const im of pg.images ?? []) if (!SKIP.test(im.title)) files.set(im.title, { api, via: `${lang}wiki:${t}` });
        if (pg.pageimage) files.set(`File:${pg.pageimage}`, { api, via: `${lang}wiki lead image` });
      }
    } catch (e) { console.log(p.id, lang, e.message); }
  }
  try {
    const capi = 'https://commons.wikimedia.org/w/api.php?format=json&action=query';
    const s = await get(`${capi}&list=search&srnamespace=6&srlimit=10&srsearch=${encodeURIComponent(`"${p.name}" incategory:PD_Italy`)}`);
    for (const h of s.query.search) if (!files.has(h.title)) files.set(h.title, { api: capi, via: 'commons PD-Italy search' });
  } catch (e) { console.log(p.id, 'commons', e.message); }
  const cands = [];
  for (const [title, { api, via }] of files) {
    try {
      const j = await get(`${api}&prop=imageinfo&iiprop=url|extmetadata|user|mime|size&iiurlwidth=640&titles=${encodeURIComponent(title)}`);
      const pg = Object.values(j.query.pages)[0]; const i = pg.imageinfo?.[0]; if (!i || !/image\/(jpeg|png)/.test(i.mime)) continue;
      const m = i.extmetadata ?? {};
      const c = { file: title, via, repo: pg.imagerepository, page: i.descriptionurl, thumb: i.thumburl, width: i.width, height: i.height, uploader: i.user,
        license: strip(m.LicenseShortName?.value), licenseUrl: m.LicenseUrl?.value ?? null, artist: strip(m.Artist?.value), credit: strip(m.Credit?.value).slice(0, 300),
        date: strip(m.DateTimeOriginal?.value), description: strip(m.ImageDescription?.value).slice(0, 500), categories: strip(m.Categories?.value).slice(0, 300), usageTerms: strip(m.UsageTerms?.value) };
      const r = await fetch(i.thumburl, { headers: { 'User-Agent': UA } });
      if (r.ok) { c.localThumb = `${p.id}--${cands.length}.jpg`; writeFileSync(`candidates-it/${c.localThumb}`, Buffer.from(await r.arrayBuffer())); }
      cands.push(c);
    } catch (e) { console.log(p.id, title, e.message); }
  }
  out.push({ person: p.id, candidates: cands });
  console.log(`${p.id}: ${cands.length}`);
}
writeFileSync('candidates-it/candidates.json', JSON.stringify(out, null, 1));
