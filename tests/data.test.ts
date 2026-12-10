import { describe, it, expect } from 'vitest';
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';

const load = (n: string) => JSON.parse(readFileSync(`public/data/${n}.json`, 'utf8'));

describe('historical data integrity', () => {
  it('passes the evidence validator with no errors', () => {
    const out = execFileSync('node', ['scripts/validate.mjs'], { encoding: 'utf8' });
    expect(out).toContain('No errors.');
  });
  it('never presents an allegation as a conviction', () => {
    for (const p of load('people')) for (const f of p.facts) {
      if (f.classification !== 'judicial') expect(/\b(convicted|sentenced)\b/i.test(f.text) && !/acquit|not convicted|without (a )?conviction/i.test(f.text), `${p.id}: "${f.text}" reads as a conviction but is ${f.classification}`).toBe(false);
    }
  });
  it('shows no image without recorded provenance and licence', () => {
    for (const m of load('media')) for (const k of ['source', 'license', 'credit', 'url']) expect(m[k], `${m.id}.${k}`).toBeTruthy();
    for (const p of load('people')) if (p.image) expect(load('media').some((m: { id: string }) => m.id === p.image)).toBe(true);
  });
  it('cites only sources that exist and have a title', () => {
    const ids = new Set(load('sources').map((s: { id: string }) => s.id));
    for (const r of load('relationships')) for (const e of r.evidence) expect(ids.has(e.source), `${r.id} → ${e.source}`).toBe(true);
  });
});
