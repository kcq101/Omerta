export type Classification = 'judicial' | 'official' | 'corroborated' | 'testimony' | 'alleged' | 'unknown';
export type PartialDate = string; // YYYY | YYYY-MM | YYYY-MM-DD

export interface EvidenceRef { source: string; locator?: string; note?: string; quote?: string }
export interface Source {
  id: string; title: string; kind: string; tier: 'primary' | 'secondary' | 'tertiary';
  author?: string; publisher?: string; date?: string; url?: string | null; language?: string;
  access: 'accessed' | 'cited-not-accessed'; retrieved?: string; notes?: string;
}
export interface Fact { date: PartialDate | null; text: string; classification: Classification; evidence: EvidenceRef[]; finding?: string; approx?: boolean; event?: string }
export interface Alias { name: string; gloss?: string; evidence: EvidenceRef[] }
export interface LifeEvent { date: PartialDate | null; place: string | null; evidence: EvidenceRef[]; circumstances?: string }
export interface Person {
  id: string; name: string; fullName?: string; category: string; role: string; orgs: string[]; summary: string;
  born: LifeEvent | null; died: LifeEvent | null; aliases: Alias[]; facts: Fact[]; image: string | null;
  research: { status: string; gaps: string[] }; conflicts?: string[]; externalImage?: { url: string; label: string; note: string };
}
export interface Organization {
  id: string; name: string; nativeName?: string; kind: string; parent?: string; region: string; seat?: string; color?: string;
  structure?: string; structureNote?: string; summary: string; evidence: EvidenceRef[]; research: string;
}
export interface Location { id: string; name: string; nativeName?: string; coords: [number, number]; region: string; kind: string; note?: string; within?: string; coordsNote?: string }
export interface Participant { person: string; role: string; classification: Classification; evidence?: EvidenceRef[]; note?: string }
export interface HistEvent {
  id: string; title: string; date: PartialDate; endDate?: PartialDate; approx?: boolean; location: string | null; type: string; summary: string;
  classification: Classification; evidence: EvidenceRef[]; participants: Participant[]; orgs: string[]; finding?: string; notes?: string;
}
export type RelCategory = 'family' | 'hierarchy' | 'association' | 'succession';
export interface Relationship {
  id: string; category: RelCategory; type: string; from: string; to: string; classification: Classification; evidence: EvidenceRef[];
  start: { date: PartialDate; approx: boolean } | null; end: { date: PartialDate; approx: boolean } | null;
  role?: string; org?: string; notes?: string; dispute?: string; finding?: string;
  /** Position held, for hierarchy links: boss, capomandamento, regent, underboss, consigliere, capodecina, soldier, member (rank not documented), head, secretary, triumvir. */
  rank?: string;
}
export interface CaseSection { heading: string; body: string; evidence: EvidenceRef[]; note?: string }
export interface CaseFile { id: string; title: string; dek: string; people: string[]; events: string[]; locations: string[]; orgs: string[]; sections: CaseSection[] }
export interface GlossaryEntry { term: string; def: string; evidence: EvidenceRef[] }
export interface Media { id: string; person?: string; url: string; source: string; license: string; licenseUrl?: string | null; credit: string; caption?: string; commonsPage?: string; focus?: string; original?: string; rights?: 'free' | 'pd-italy' | 'fair-use' }

/** Long-form, cited prose about an organization. Each paragraph carries its own evidence and classification. Inline links: {{id|label}} to a person, organization, event or place. */
export interface ProfileParagraph { text: string; evidence: EvidenceRef[]; classification?: Classification; note?: string }
export interface ProfileSection { id: string; heading: string; paragraphs: ProfileParagraph[] }
export interface Profile { org?: string; person?: string; event?: string; dek?: string; updated: string; sections: ProfileSection[]; furtherReading?: string[] }

export interface Dataset {
  sources: Source[]; people: Person[]; organizations: Organization[]; locations: Location[]; events: HistEvent[];
  relationships: Relationship[]; casefiles: CaseFile[]; glossary: GlossaryEntry[]; media: Media[]; profiles: Profile[];
}
