#!/usr/bin/env node
// For harvested Sicilian candidates, fetch the plain-text lead section of their Wikipedia article (it preferred),
// so each index card can be written by hand from a cited source. Output: harvest/intros-sicily.json (review only).
import { readFileSync, writeFileSync } from 'node:fs';
const UA = 'OMERTA-historical-atlas/0.1 (research harvest; https://github.com/kcq101/omerta)';
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const getJ = async (u) => { for (let i = 0; i < 6; i++) { await sleep(800); const r = await fetch(u, { headers: { 'User-Agent': UA } }); if (r.ok) return r.json(); await sleep(5000 * (i + 1)); } throw new Error('failed ' + u); };
const SET = process.env.HARVEST_SET || 'sicily';
const { people } = JSON.parse(readFileSync(`harvest/categories-${SET}.json`, 'utf8'));
const inSicily = (c) => c && c[0] >= 12.3 && c[0] <= 15.7 && c[1] >= 36.5 && c[1] <= 38.35;
const SOUTH = /camorr|ndrangh|sacra corona|calabr|napol|campan|pugli|salent/;
const pick = SET === 'south' ? people.filter((p) => SOUTH.test(`${p.descIt ?? ''} ${p.descEn ?? ''} ${p.cats.join(' ')}`.toLowerCase())) : people.filter((p) => {
  const cats = p.cats.join(' '); const desc = `${p.descIt ?? ''} ${p.descEn ?? ''}`.toLowerCase();
  if (cats.includes('Vittime di Cosa nostra') || cats.includes('Victims of the Sicilian Mafia')) return true;
  if (/camorr|ndrangh|sacra corona|statunitens|american/.test(desc + cats.toLowerCase()) && !/cosa nostra|sicil/.test(desc)) return false;
  return cats.includes('Sicilian') || cats.includes('legati a Cosa nostra') || /cosa nostra|sicil/.test(desc) || inSicily(p.birthPlace?.coords);
});
console.log('selected', pick.length);
for (const lang of ['it', 'en']) {
  const todo = pick.filter((p) => (lang === 'it' ? p.itwiki : !p.itwiki && p.enwiki));
  for (let i = 0; i < todo.length; i += 20) {
    const chunk = todo.slice(i, i + 20); const key = lang === 'it' ? 'itwiki' : 'enwiki';
    const j = await getJ(`https://${lang}.wikipedia.org/w/api.php?format=json&action=query&prop=extracts|info&inprop=url&exintro=1&explaintext=1&exlimit=20&redirects=1&titles=${encodeURIComponent(chunk.map((c) => c[key]).join('|'))}`);
    const norm = Object.fromEntries((j.query.redirects ?? []).concat(j.query.normalized ?? []).map((r) => [r.to, r.from]));
    for (const pg of Object.values(j.query.pages)) {
      const orig = norm[pg.title] ?? pg.title;
      const p = chunk.find((c) => c[key] === orig || c[key] === pg.title); if (!p) continue;
      p.intro = (pg.extract ?? '').slice(0, 1500); p.introLang = lang; p.introUrl = pg.fullurl; p.introRev = pg.lastrevid;
    }
    console.log(lang, i);
  }
}
writeFileSync(`harvest/intros-${SET}.json`, JSON.stringify({ generated: new Date().toISOString(), count: pick.length, people: pick }, null, 1));
