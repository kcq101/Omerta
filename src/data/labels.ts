import type { Classification } from './types';
export const CLASS_LABEL: Record<Classification, string> = {
  judicial: 'Judicially established', official: 'Officially documented', corroborated: 'Corroborated account',
  testimony: 'Attributed testimony', alleged: 'Alleged or disputed', unknown: 'Unknown / unverified',
};
export const CLASS_SHORT: Record<Classification, string> = {
  judicial: 'Judicial', official: 'Official', corroborated: 'Corroborated', testimony: 'Testimony', alleged: 'Alleged', unknown: 'Unverified',
};
export const CLASS_HELP: Record<Classification, string> = {
  judicial: 'Supported by a court finding, conviction, acquittal or other formal legal determination. The finding states exactly what was established.',
  official: 'Supported by government, law-enforcement or parliamentary records (arrests, official reports, hearings).',
  corroborated: 'Reported as fact by credible historical or journalistic sources. This does not mean a court has ruled on it.',
  testimony: 'Rests on the statement of an identifiable witness or cooperating witness (pentito). Testimony can be self-serving or mistaken.',
  alleged: 'An allegation, a suspicion, or a claim with conflicting accounts. It is not proven.',
  unknown: 'Insufficient reliable evidence.',
};
export const REL_LABEL: Record<string, string> = {
  parent: 'Parent of', sibling: 'Sibling', spouse: 'Spouse', 'in-law': 'In-law', cousin: 'Cousin', relative: 'Relative',
  boss: 'Head', deputy: 'Deputy', head: 'Head', secretary: 'Secretary', 'leadership-body': 'Triumvir', member: 'Member', founder: 'Founder', consigliere: 'Consigliere',
  associate: 'Associate', ally: 'Ally', rival: 'Rival', mentor: 'Mentor of', betrayal: 'Cooperated against', investigated: 'Investigated',
  'co-conspirator': 'Co-conspirator', colleague: 'Colleague', succeeded: 'Succeeded by',
};
export const CAT_LABEL = { family: 'Family', hierarchy: 'Hierarchy', association: 'Associations', succession: 'Succession' } as const;
export const CAT_COLOR = { family: '#77745C', hierarchy: '#813D3B', association: '#777F80', succession: '#292720' } as const;
export const CAT_LINE = { family: 'solid', hierarchy: 'solid', association: 'dashed', succession: 'dotted' } as const;
export const TIER_LABEL = { primary: 'Primary', secondary: 'Secondary', tertiary: 'Tertiary reference' } as const;
export const CATEGORY_LABEL: Record<string, string> = {
  mafia: 'Mafia figure', cooperator: 'Cooperating witness', magistrate: 'Magistrate', 'law-enforcement': 'Law enforcement', victim: 'Victim', family: 'Family member', official: 'Official', other: 'Other',
};

/** "Antonino "Nenè" Geraci" → "AG": first and last name, skipping quoted nicknames. */
export function initialsOf(name: string): string {
  const w = name.split(/\s+/).filter((x) => /^[\p{L}]/u.test(x));
  if (!w.length) return '';
  return (w.length === 1 ? w[0][0] : w[0][0] + w[w.length - 1][0]).toUpperCase();
}
