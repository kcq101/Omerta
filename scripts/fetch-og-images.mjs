#!/usr/bin/env node
// News-photo pass (fair use, Kevin 2026-12-10): for each {person, url} in scripts/og-targets.json — a news
// article about that person, chosen by hand — fetch the article's lead image (og:image) and title for review.
// Review list only (candidates-og/); identity is checked by eye against the article before anything is used.
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
const UA = 'Mozilla/5.0 (compatible; OMERTA-historical-atlas/0.1; +https://github.com/kcq101/omerta)';
const targets = JSON.parse(readFileSync('scripts/og-targets.json', 'utf8'));
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const meta = (h, k) => (h.match(new RegExp(`<meta[^>]+(?:property|name)=["']${k}["'][^>]*>`, 'i')) || [''])[0].match(/content=["']([^"']+)["']/i)?.[1];
const dec = (s) => (s ?? '').replace(/&amp;/g, '&').replace(/&quot;/g, '"').replace(/&#039;|&#39;/g, "'");
mkdirSync('candidates-og', { recursive: true });
const out = new Map();
for (const t of targets) {
  await sleep(800);
  const e = out.get(t.person) ?? { person: t.person, candidates: [] }; out.set(t.person, e);
  try {
    const r = await fetch(t.url, { headers: { 'User-Agent': UA, 'Accept-Language': 'it,en' }, redirect: 'follow' });
    const h = await r.text();
    const img = dec(meta(h, 'og:image') || meta(h, 'twitter:image'));
    const title = dec(meta(h, 'og:title') || (h.match(/<title>([^<]*)<\/title>/i) || [])[1]);
    const site = dec(meta(h, 'og:site_name')) || new URL(t.url).hostname.replace(/^www\./, '');
    const date = meta(h, 'article:published_time') || '';
    if (!img) { console.log(t.person, 'no og:image', t.url); continue; }
    const abs = new URL(img, t.url).href;
    const ir = await fetch(abs, { headers: { 'User-Agent': UA, Referer: t.url } });
    if (!ir.ok) { console.log(t.person, 'image', ir.status); continue; }
    const c = { file: abs, via: `news article: ${site}`, repo: 'news', page: t.url, thumb: abs, uploader: site, license: 'Fair use', licenseUrl: null,
      artist: site, credit: site, date, description: title.slice(0, 300), categories: '', usageTerms: 'Fair use', localThumb: `${t.person}--og${e.candidates.length}.jpg` };
    writeFileSync(`candidates-og/${c.localThumb}`, Buffer.from(await ir.arrayBuffer()));
    e.candidates.push(c); console.log(t.person, 'ok', site);
  } catch (err) { console.log(t.person, err.message); }
}
writeFileSync('candidates-og/candidates.json', JSON.stringify([...out.values()], null, 1));
