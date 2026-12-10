import { describe, it, expect } from 'vitest';
import { activeIn, fmtDate, dateLo, dateHi } from '../src/data/dates';

describe('partial dates', () => {
  it('formats only the precision the source gives', () => {
    expect(fmtDate('1958')).toBe('1958');
    expect(fmtDate('1958-08')).toBe('August 1958');
    expect(fmtDate('1958-08-02')).toBe('2 August 1958');
    expect(fmtDate('1962', true)).toBe('c. 1962');
    expect(fmtDate(null)).toBe('Unknown');
  });
  it('computes bounds for incomplete dates', () => {
    expect(dateLo('1974')).toBe('1974-01-01');
    expect(dateHi('1974')).toBe('1974-12-31');
    expect(dateHi('1974-05')).toBe('1974-05-31');
  });
});

describe('relationship activity by year', () => {
  const s = (d: string) => ({ date: d });
  it('respects start and end', () => {
    expect(activeIn(1960, s('1943'), s('1958-08-02'), true)).toBe(false);
    expect(activeIn(1950, s('1943'), s('1958-08-02'), true)).toBe(true);
  });
  it('treats an open end as ongoing and an unknown start as open', () => {
    expect(activeIn(1990, s('1974'), null, false)).toBe(true);
    expect(activeIn(1950, null, s('1981-04-23'), false)).toBe(true);
  });
  it('only shows fully undated links when asked', () => {
    expect(activeIn(1980, null, null, false)).toBe(false);
    expect(activeIn(1980, null, null, true)).toBe(true);
  });
});
