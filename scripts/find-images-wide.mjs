#!/usr/bin/env node
// Wider pass for people with no accepted image: Commons full-text file search and the person's
// Commons category. Output is a review list only (candidates-wide/), never added automatically.
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
const UA = 'OMERTA-historical-atlas/0.1 (image provenance check; https://github.com/kcq101/omerta)';
const people = JSON.parse(readFileSync('public/data/people.json', 'utf8')).filter((p) => !p.image);
const get = async (u) => { const r = await fetch(u, { headers: { 'User-Agent': UA } }); if (!r.ok) throw new Error(`${r.status}`); return r.json(); };
const strip = (h) => (h ?? '').replace(/<[^>]+>/g, '').replace(/\s+/g, ' ').trim();
const API = 'https://commons.wikimedia.org/w/api.php?format=json&action=query';
mkdirSync('candidates-wide', { recursive: true });
const names = { 'giuseppe-greco-scarpuzzedda': ['Pino Greco', 'Giuseppe Greco Scarpuzzedda'], 'salvatore-greco-ciaschiteddu': ['Salvatore Greco Ciaschiteddu'], 'stefano-bontade': ['Stefano Bontade', 'Stefano Bontate'], 'giuseppe-calo': ['Pippo Calò', 'Giuseppe Calò'], 'antonietta-bagarella': ['Ninetta Bagarella', 'Antonietta Bagarella'] };
const out = [];
for (const p of people) {
  const queries = names[p.id] ?? [p.name];
  const files = new Map();
  for (const q of queries) {
    try {
      const s = await get(`${API}&list=search&srnamespace=6&srlimit=12&srsearch=${encodeURIComponent(`"${q}"`)}`);
      for (const h of s.query.search) files.set(h.title, `search "${q}"`);
      const c = await get(`${API}&list=categorymembers&cmtype=file&cmlimit=20&cmtitle=${encodeURIComponent(`Category:${q}`)}`);
      for (const m of c.query?.categorymembers ?? []) files.set(m.title, `Category:${q}`);
    } catch (e) { console.log(p.id, q, e.message); }
  }
  const cands = [];
  for (const [title, via] of files) {
    try {
      const j = await get(`${API}&prop=imageinfo&iiprop=url|extmetadata|user|mime&iiurlwidth=640&titles=${encodeURIComponent(title)}`);
      const pg = Object.values(j.query.pages)[0]; const i = pg.imageinfo?.[0]; if (!i || !/image\/(jpeg|png)/.test(i.mime)) continue;
      const m = i.extmetadata ?? {};
      const c = { file: title, via, page: i.descriptionurl, thumb: i.thumburl, uploader: i.user, license: strip(m.LicenseShortName?.value), licenseUrl: m.LicenseUrl?.value ?? null,
        artist: strip(m.Artist?.value), credit: strip(m.Credit?.value).slice(0, 200), date: strip(m.DateTimeOriginal?.value), description: strip(m.ImageDescription?.value).slice(0, 400), categories: strip(m.Categories?.value).slice(0, 300) };
      const r = await fetch(i.thumburl, { headers: { 'User-Agent': UA } });
      if (r.ok) { c.localThumb = `${p.id}--${cands.length}.jpg`; writeFileSync(`candidates-wide/${c.localThumb}`, Buffer.from(await r.arrayBuffer())); }
      cands.push(c);
    } catch (e) { console.log(p.id, title, e.message); }
  }
  out.push({ person: p.id, candidates: cands });
  console.log(`${p.id}: ${cands.length}`);
}
writeFileSync('candidates-wide/candidates.json', JSON.stringify(out, null, 1));
