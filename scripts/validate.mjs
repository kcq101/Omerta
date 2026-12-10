#!/usr/bin/env node
// OMERTÀ data validator: referential integrity, evidence coverage, classification rules,
// temporal consistency. Exit code 1 on any error. Warnings are research to-dos, not failures.
import { readFileSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const dir = join(dirname(fileURLToPath(import.meta.url)), '..', 'public', 'data');
const load = (n) => JSON.parse(readFileSync(join(dir, `${n}.json`), 'utf8'));
const D = Object.fromEntries(['sources', 'people', 'organizations', 'locations', 'events', 'relationships', 'casefiles', 'glossary', 'media', 'profiles']
  .map((n) => { try { return [n, load(n)]; } catch (e) { if (n === 'media' || n === 'profiles') return [n, []]; throw e; } }));

const errors = []; const warnings = [];
const err = (m) => errors.push(m); const warn = (m) => warnings.push(m);
const CLASSES = ['judicial', 'official', 'corroborated', 'testimony', 'alleged', 'unknown'];
const REL_CATS = { family: ['parent', 'sibling', 'spouse', 'in-law', 'cousin', 'relative'],
  hierarchy: ['boss', 'deputy', 'head', 'secretary', 'leadership-body', 'member', 'founder', 'capo', 'consigliere'],
  association: ['associate', 'ally', 'rival', 'mentor', 'betrayal', 'investigated', 'co-conspirator', 'colleague'],
  succession: ['succeeded'] };
const DATE_RE = /^\d{4}(-\d{2}(-\d{2})?)?$/;

const idx = {};
for (const [k, arr] of Object.entries(D)) {
  if (k === 'glossary' || k === 'profiles') continue;
  idx[k] = new Map();
  for (const r of arr) {
    if (!r.id) { err(`${k}: record without id`); continue; }
    if (idx[k].has(r.id)) err(`${k}: duplicate id ${r.id}`);
    idx[k].set(r.id, r);
  }
}
const isPerson = (id) => idx.people.has(id); const isOrg = (id) => idx.organizations.has(id);
const dateKey = (d) => (d ? d.padEnd(10, d.length === 4 ? '-01-01' : '-01').slice(0, 10) : null);
const dateKeyEnd = (d) => (d ? (d.length === 4 ? `${d}-12-31` : d.length === 7 ? `${d}-31` : d) : null);

function checkDate(where, d) { if (d != null && !DATE_RE.test(d)) err(`${where}: bad date "${d}"`); }
function checkLoc(where, l) { if (l != null && !idx.locations.has(l)) err(`${where}: unknown location ${l}`); }
function checkEvidence(where, ev, { required = true } = {}) {
  if (!Array.isArray(ev) || ev.length === 0) { if (required) err(`${where}: no evidence`); return; }
  for (const e of ev) if (!idx.sources.has(e.source)) err(`${where}: unknown source ${e.source}`);
  const srcs = ev.map((e) => idx.sources.get(e.source)).filter(Boolean);
  if (srcs.length && srcs.every((s) => s.tier === 'tertiary')) warn(`${where}: supported only by tertiary references`);
}
function checkClass(where, c, finding) {
  if (!CLASSES.includes(c)) err(`${where}: invalid classification "${c}"`);
  if (c === 'judicial' && !finding) err(`${where}: judicial classification requires a "finding" describing what the court established`);
}

// Sources
for (const s of D.sources) {
  if (!s.title) err(`source ${s.id}: missing title`);
  if (!['primary', 'secondary', 'tertiary'].includes(s.tier)) err(`source ${s.id}: invalid tier`);
  if (!['accessed', 'cited-not-accessed'].includes(s.access)) err(`source ${s.id}: invalid access`);
  if (s.access === 'accessed' && !s.retrieved) err(`source ${s.id}: accessed source needs a retrieved date`);
  if (s.url && !/^https:\/\//.test(s.url)) err(`source ${s.id}: URL must be https`);
  if (!s.url && s.access === 'accessed') warn(`source ${s.id}: accessed but no URL recorded`);
}
// Locations
for (const l of D.locations) {
  if (!Array.isArray(l.coords) || l.coords.length !== 2) err(`location ${l.id}: bad coords`);
  if (l.within && !idx.locations.has(l.within)) err(`location ${l.id}: unknown parent ${l.within}`);
}
// Organizations
for (const o of D.organizations) {
  if (o.parent && !isOrg(o.parent)) err(`org ${o.id}: unknown parent ${o.parent}`);
  checkLoc(`org ${o.id}`, o.seat);
  if (o.research !== 'not-started') checkEvidence(`org ${o.id}`, o.evidence);
  else if (o.evidence?.length) warn(`org ${o.id}: marked not-started but carries evidence`);
}
// People
const life = new Map();
for (const p of D.people) {
  const w = `person ${p.id}`;
  if (!p.name) err(`${w}: missing name`);
  for (const o of p.orgs || []) if (!isOrg(o)) err(`${w}: unknown org ${o}`);
  for (const k of ['born', 'died']) if (p[k]) {
    checkDate(`${w}.${k}`, p[k].date); checkLoc(`${w}.${k}`, p[k].place); checkEvidence(`${w}.${k}`, p[k].evidence);
  }
  if (!p.born?.date) warn(`${w}: birth date unknown`);
  if (p.image) {
    const m = idx.media.get(p.image);
    if (!m) err(`${w}: image ${p.image} not in media.json`);
  }
  (p.aliases || []).forEach((a, i) => checkEvidence(`${w}.alias[${i}]`, a.evidence));
  const b = dateKey(p.born?.date); const d = dateKeyEnd(p.died?.date);
  if (b && d && b > d) err(`${w}: born after death`);
  life.set(p.id, { b, d });
  (p.facts || []).forEach((f, i) => {
    const fw = `${w}.fact[${i}]`;
    checkDate(fw, f.date); checkClass(fw, f.classification, f.finding); checkEvidence(fw, f.evidence);
    if (f.event && !idx.events.has(f.event)) err(`${fw}: unknown event ${f.event}`);
    if (f.date && b && dateKeyEnd(f.date) < b) err(`${fw}: dated before the person's birth`);
  });
}
// Media (images): every image must carry provenance and rights
for (const m of D.media) {
  for (const k of ['source', 'license', 'credit', 'url']) if (!m[k]) err(`media ${m.id}: missing ${k}`);
  if (m.source && !idx.sources.has(m.source)) err(`media ${m.id}: unknown source ${m.source}`);
}
// Events
for (const e of D.events) {
  const w = `event ${e.id}`;
  checkDate(w, e.date); checkDate(`${w}.end`, e.endDate); checkLoc(w, e.location);
  checkClass(w, e.classification, e.finding); checkEvidence(w, e.evidence);
  if (!e.location) warn(`${w}: no location`);
  for (const o of e.orgs || []) if (!isOrg(o)) err(`${w}: unknown org ${o}`);
  for (const pt of e.participants || []) {
    if (!isPerson(pt.person)) { err(`${w}: unknown participant ${pt.person}`); continue; }
    if (!CLASSES.includes(pt.classification)) err(`${w}: participant ${pt.person} invalid classification`);
    if (pt.classification === 'judicial' && !e.finding) err(`${w}: judicial participant ${pt.person} but event has no finding`);
    if (pt.evidence) checkEvidence(`${w}.participant ${pt.person}`, pt.evidence);
    const L = life.get(pt.person);
    const ek = dateKey(e.date);
    if (L?.b && ek && ek < L.b) err(`${w}: participant ${pt.person} not yet born`);
    if (L?.d && ek && ek > L.d && !/victim|father|posthum/.test(pt.role)) err(`${w}: participant ${pt.person} already dead (${pt.role})`);
  }
}
// Relationships
const ends = (id) => (isPerson(id) ? life.get(id) : null);
for (const r of D.relationships) {
  const w = `relationship ${r.id}`;
  if (!REL_CATS[r.category]) { err(`${w}: invalid category ${r.category}`); continue; }
  if (!REL_CATS[r.category].includes(r.type)) err(`${w}: type ${r.type} not valid for ${r.category}`);
  for (const k of ['from', 'to']) if (!isPerson(r[k]) && !isOrg(r[k])) err(`${w}: unknown ${k} ${r[k]}`);
  if (r.category === 'family' && (!isPerson(r.from) || !isPerson(r.to))) err(`${w}: family links must join two people`);
  if (r.category === 'hierarchy' && (!isPerson(r.from) || !isOrg(r.to))) err(`${w}: hierarchy links run person → organization`);
  if (r.org && !isOrg(r.org)) err(`${w}: unknown org ${r.org}`);
  checkClass(w, r.classification, r.classification === 'judicial' ? (r.notes || r.finding) : true);
  checkEvidence(w, r.evidence);
  checkDate(`${w}.start`, r.start?.date); checkDate(`${w}.end`, r.end?.date);
  const s = dateKey(r.start?.date); const e = dateKeyEnd(r.end?.date);
  if (s && e && s > e) err(`${w}: starts after it ends`);
  for (const k of ['from', 'to']) {
    const L = ends(r[k]); if (!L) continue;
    if (r.category === 'succession' && k === 'from') continue; // predecessor may be dead
    if (s && L.d && s > L.d) err(`${w}: starts after ${r[k]} died`);
    if (e && L.d && dateKey(r.end.date) > L.d) err(`${w}: ends after ${r[k]} died`);
    if (s && L.b && dateKeyEnd(r.start.date) < L.b) err(`${w}: starts before ${r[k]} was born`);
  }
  if (r.evidence?.length === 1) warn(`${w}: single source`);
  if (r.dispute && !['alleged', 'corroborated', 'official', 'testimony'].includes(r.classification)) warn(`${w}: disputed record with classification ${r.classification}`);
}
// Case files
for (const pr of D.profiles) {
  const w = pr.org ? `profile ${pr.org}` : pr.event ? `account ${pr.event}` : `life story ${pr.person}`;
  if (pr.org ? !isOrg(pr.org) : pr.event ? !idx.events.has(pr.event) : !isPerson(pr.person)) err(`${w}: unknown subject`);
  const ids = new Set();
  for (const s of pr.sections) {
    if (ids.has(s.id)) err(`${w}: duplicate section ${s.id}`); ids.add(s.id);
    s.paragraphs.forEach((p, i) => {
      const pw = `${w} §${s.id} ¶${i + 1}`;
      checkEvidence(pw, p.evidence);
      if (p.classification) checkClass(pw, p.classification, 'n/a');
      for (const m of p.text.matchAll(/\{\{([^|}]+)\|[^}]+\}\}/g)) {
        const id = m[1];
        if (!(isPerson(id) || isOrg(id) || idx.events.has(id) || idx.locations.has(id))) err(`${pw}: unknown link target ${id}`);
      }
    });
  }
}
for (const c of D.casefiles) {
  const w = `casefile ${c.id}`;
  for (const p of c.people || []) if (!isPerson(p)) err(`${w}: unknown person ${p}`);
  for (const e of c.events || []) if (!idx.events.has(e)) err(`${w}: unknown event ${e}`);
  for (const l of c.locations || []) if (!idx.locations.has(l)) err(`${w}: unknown location ${l}`);
  for (const o of c.orgs || []) if (!isOrg(o)) err(`${w}: unknown org ${o}`);
  c.sections.forEach((s, i) => checkEvidence(`${w}.section[${i}]`, s.evidence));
}
for (const g of D.glossary) if (g.evidence?.length) checkEvidence(`glossary ${g.term}`, g.evidence);

// Report
const tiers = D.sources.reduce((a, s) => ((a[s.tier] = (a[s.tier] || 0) + 1), a), {});
console.log(`OMERTÀ data: ${D.people.length} people · ${D.organizations.length} organizations · ${D.events.length} events · ${D.relationships.length} relationships · ${D.sources.length} sources (${Object.entries(tiers).map(([k, v]) => `${v} ${k}`).join(', ')}) · ${D.media.length} images`);
const verbose = process.argv.includes('--verbose');
const tertiaryOnly = warnings.filter((w) => w.includes('tertiary')).length;
const singles = warnings.filter((w) => w.includes('single source')).length;
console.log(`Warnings: ${warnings.length} (${tertiaryOnly} claims resting only on tertiary references, ${singles} single-source relationships)`);
if (verbose) warnings.forEach((w) => console.log('  warn  ' + w));
else warnings.filter((w) => !w.includes('tertiary') && !w.includes('single source')).forEach((w) => console.log('  warn  ' + w));
if (errors.length) { errors.forEach((e) => console.error('  ERROR ' + e)); console.error(`${errors.length} error(s).`); process.exit(1); }
console.log('No errors.');
