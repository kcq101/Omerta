#!/usr/bin/env node
// Finds candidate portraits for every person on Wikimedia Commons.
// Sources: the image (P18) on the person's Wikidata item, and the lead images of the
// English and Italian Wikipedia articles. Only files hosted on Commons are considered,
// because Commons accepts only free licences and public-domain works; local non-free
// ("fair use") Wikipedia uploads are skipped. Nothing is added to the archive automatically:
// the output is a review list (candidates/candidates.json + thumbnails) for a human/editor pass.
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';

const UA = 'OMERTA-historical-atlas/0.1 (image provenance check; https://github.com/kcq101/omerta)';
const people = JSON.parse(readFileSync('public/data/people.json', 'utf8'));
const titles = JSON.parse(readFileSync('scripts/wiki-titles.json', 'utf8'));
const get = async (url) => { const r = await fetch(url, { headers: { 'User-Agent': UA } }); if (!r.ok) throw new Error(`${r.status} ${url}`); return r.json(); };
const strip = (h) => (h ?? '').replace(/<[^>]+>/g, '').replace(/\s+/g, ' ').trim();
mkdirSync('candidates', { recursive: true });

async function pageInfo(lang, title) {
  const u = `https://${lang}.wikipedia.org/w/api.php?action=query&format=json&redirects=1&prop=pageimages|pageprops&piprop=name&ppprop=wikibase_item&titles=${encodeURIComponent(title)}`;
  const j = await get(u); const p = Object.values(j.query.pages)[0];
  if (p.missing !== undefined) return null;
  return { title: p.title, image: p.pageimage ?? null, qid: p.pageprops?.wikibase_item ?? null };
}
async function wikidataImages(qid) {
  const j = await get(`https://www.wikidata.org/w/api.php?action=wbgetclaims&format=json&property=P18&entity=${qid}`);
  return (j.claims?.P18 ?? []).map((c) => c.mainsnak?.datavalue?.value).filter(Boolean);
}
async function commonsInfo(file) {
  const u = `https://commons.wikimedia.org/w/api.php?action=query&format=json&prop=imageinfo&iiprop=url|extmetadata|size|mime&iiurlwidth=640&titles=${encodeURIComponent('File:' + file)}`;
  const j = await get(u); const p = Object.values(j.query.pages)[0];
  if (p.missing !== undefined || !p.imageinfo) return null; // not on Commons (likely local non-free)
  const i = p.imageinfo[0]; const m = i.extmetadata ?? {};
  return {
    file, page: i.descriptionurl, original: i.url, thumb: i.thumburl, width: i.width, height: i.height, mime: i.mime,
    license: strip(m.LicenseShortName?.value), licenseUrl: m.LicenseUrl?.value ?? null, usageTerms: strip(m.UsageTerms?.value),
    artist: strip(m.Artist?.value), credit: strip(m.Credit?.value), date: strip(m.DateTimeOriginal?.value),
    description: strip(m.ImageDescription?.value).slice(0, 600), attributionRequired: m.AttributionRequired?.value ?? null,
    restrictions: strip(m.Restrictions?.value), nonFree: m.NonFree?.value ?? null,
  };
}

const out = [];
for (const p of people) {
  const t = titles[p.id] ?? {}; const found = new Map(); const notes = [];
  for (const lang of ['en', 'it']) {
    if (!t[lang]) continue;
    try {
      const pi = await pageInfo(lang, t[lang]);
      if (!pi) { notes.push(`${lang}: article "${t[lang]}" not found`); continue; }
      if (pi.image) found.set(pi.image, [...(found.get(pi.image) ?? []), `${lang}.wikipedia lead image (${pi.title})`]);
      if (pi.qid) for (const f of await wikidataImages(pi.qid)) { const k = f.replace(/ /g, '_'); found.set(k, [...(found.get(k) ?? []), `Wikidata ${pi.qid} P18`]); }
    } catch (e) { notes.push(`${lang}: ${e.message}`); }
  }
  const cands = [];
  for (const [file, via] of found) {
    try {
      const info = await commonsInfo(file.replace(/_/g, ' '));
      if (!info) { notes.push(`${file}: not on Commons (local, probably non-free) — skipped`); continue; }
      if (info.thumb) {
        const r = await fetch(info.thumb, { headers: { 'User-Agent': UA } });
        if (r.ok) { const ext = info.thumb.split('.').pop().split('?')[0].toLowerCase(); const name = `${p.id}--${cands.length}.${ext}`; writeFileSync(`candidates/${name}`, Buffer.from(await r.arrayBuffer())); info.localThumb = name; }
      }
      cands.push({ ...info, foundVia: [...new Set(via)] });
    } catch (e) { notes.push(`${file}: ${e.message}`); }
  }
  out.push({ person: p.id, name: p.name, candidates: cands, notes });
  console.log(`${p.id}: ${cands.length} candidate(s)${notes.length ? ' · ' + notes.join(' | ') : ''}`);
  await new Promise((r) => setTimeout(r, 300));
}
writeFileSync('candidates/candidates.json', JSON.stringify(out, null, 1));
