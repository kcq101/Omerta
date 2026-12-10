import type { PartialDate } from './types';
const MONTHS = ['January','February','March','April','May','June','July','August','September','October','November','December'];
export function fmtDate(d: PartialDate | null | undefined, approx = false): string {
  if (!d) return 'Unknown';
  const [y, m, day] = d.split('-');
  const s = day ? `${+day} ${MONTHS[+m - 1]} ${y}` : m ? `${MONTHS[+m - 1]} ${y}` : y;
  return approx ? `c. ${s}` : s;
}
export const yearOf = (d: PartialDate | null | undefined): number | null => (d ? +d.slice(0, 4) : null);
/** Lower bound of a partial date as a sortable key. */
export const dateLo = (d: PartialDate) => d.length === 4 ? `${d}-01-01` : d.length === 7 ? `${d}-01` : d;
/** Upper bound of a partial date. */
export const dateHi = (d: PartialDate) => d.length === 4 ? `${d}-12-31` : d.length === 7 ? `${d}-31` : d;
/** Is a relationship active in a given year? Unknown start/end are treated as open; `undated` controls fully undated links. */
export function activeIn(year: number, start: { date: string } | null, end: { date: string } | null, includeUndated: boolean): boolean {
  if (!start && !end) return includeUndated;
  const s = start ? yearOf(start.date)! : -Infinity; const e = end ? yearOf(end.date)! : Infinity;
  return s <= year && year <= e;
}
