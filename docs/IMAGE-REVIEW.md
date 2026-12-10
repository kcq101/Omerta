# Image review log

Policy (owner's decision, 10 Dec 2026): show only images whose licence can be verified as public domain or open (Creative Commons). In practice that means Wikimedia Commons, with the licence, author and description recorded for each file. Candidates are collected by `scripts/find-images.mjs` (GitHub Actions → "Find image candidates") and reviewed by hand before anything is added.

## Review 1: 10 December 2026

**Accepted (12):** Riina (police identification card, PD), Provenzano (PD), Leggio (1974, PD), Buscetta (1950s, PD), Inzerillo (PD), Michele Greco (1986, PD), Falcone (1984, PD), Borsellino (PD), Chinnici (PD), Caponnetto (group photo with Falcone and Borsellino, PD; framed on Caponnetto), dalla Chiesa (CC0), Rizzotto (PD).

**Rejected:**

| Person | File | Reason |
| --- | --- | --- |
| Riina | Totò Riina il capo dei capi sorride.jpg | A 1993 arrest photo uploaded as the uploader's own work under CC BY-SA. The authorship claim is not credible. |
| Leoluca Bagarella, Badalamenti, Ciaschiteddu Greco, Giovanni Brusca, Contorno, Calò, Morvillo, Santino Di Matteo | uploads by one Commons account, Dec 2025 | Historical press photos (one subject died in 1978) labelled as the uploader's own 2025 work under CC BY-SA 4.0. The licence is unverifiable and probably invalid. |
| Calogero Bagarella | BagarellaCalogero.jpg | A pre-1969 photo uploaded as own work in 2025 under CC BY-SA. Same problem. |
| Francesco Messina Denaro | Francesco Messina Denaro.jpg | Uploaded as own work in 2023 under CC BY-SA. Provenance unclear. |
| Bernardo Brusca | Bernando brusca.jpg | Credit points to a newspaper article (Giornale di Sicilia). The CC BY claim is unsupported. |
| Navarra | Boss Michele Navarra.jpg | Uploaded as own work in 2013. Appears to be a reproduction of a historical photo, so provenance is unclear. |
| Antonietta Bagarella | (Riina's image) | The Italian article redirects to Riina, so the image is of a different person. |
| Giuseppe Di Matteo | (Santino Di Matteo's image) | The Wikidata item belongs to his father, so it is the wrong person. |
| Borsellino (alternative) | Paolo Borsellino.jpg | A pencil drawing, not a photograph. |
| dalla Chiesa (alternative) | Generale-dei-carabinieri-…jpg | Commons metadata is empty. |

Files that exist only on English or Italian Wikipedia (non-free "fair use" uploads, such as the mugshots of Bontade and Pino Greco) are not used, because their licence does not cover this site.

## Review 2: wider Commons search, 10 December 2026

No further acceptances. The candidates were:
- The same doubtful "own work" uploads as in review 1.
- Crime-scene photographs of Stefano Bontade's body, rejected as unsuitable for a portrait and mostly carrying doubtful CC claims.
- A 1952 group photo that includes Gaetano Badalamenti (public domain). The image is too small to identify him reliably, so it is kept for a possible event record.
- Unrelated files.

Where a non-free photograph exists on Wikipedia, the dossier links to it instead of copying it.

## Review 3 (2026-12-10): PD-Italy and fair use

Kevin widened the policy: pre-1976 Italian "simple photographs" (public domain in Italy, art. 92 L. 633/1941) are allowed, and where no free image exists, a small low-resolution credited copy may be shown as fair use (non-commercial site, a handful of readers; removed on request). `media.json` records the basis in `rights` (`pd-italy` or `fair-use`).

Accepted as PD-Italy: Michele Navarra (died 1958), Stefano Bontade (apparently 1960s).
Accepted as fair use: Leoluca Bagarella, Giovanni Brusca, Gaetano Badalamenti, Bernardo Brusca, Matteo Messina Denaro (cropped to the photograph; the age-progressed identikit half is not shown), Francesco Messina Denaro, Giuseppe Calò, Giuseppe "Pino" Greco, Francesca Morvillo, Salvatore Contorno. Several of these carry "public domain" or "own work" tags on their file pages that are implausible for post-1976 or press photographs; OMERTÀ does not rely on those tags.

Rejected: Calogero Bagarella (sole source is a 2025 "own work" upload; identity cannot be checked), Salvatore "Ciaschiteddu" Greco (only photos of Michele Greco found), Giuseppe Di Matteo (only a distant photo on horseback; face not identifiable), Antonietta Bagarella and Santino Di Matteo (nothing found).

## Review 4 (2026-12-10): wave-1 figures

Accepted: Cavataio (L'Ora 1963, PD-Italy), Impastato (1977, PD-Italy, Centro Impastato), Terranova (Camera dei deputati, CC BY-SA 4.0), La Torre (Camera dei deputati, PD-Italy), Giuliano (1940s, PD-Italy), Riccobono (before 1982, PD-Italy), Marino Mannoia (1986, in custody, PD-Italy), Santapaola (police photo, PD-Italy), Lo Piccolo (police photo, PD-Italy), Graviano (fair use), Giuffrè (fair use; 2025 "own work" upload not relied on). Mutolo: nothing found.

## Review 5 (2026-12-10): wave-1 dossiers

| Person | File | Rights | Reason |
|---|---|---|---|
| Calogero Vizzini | Calogero Vizzini in 1935.jpg | PD-Italy | 1935 police ID photo; pre-1976 Italian simple photograph |
| Giuseppe Genco Russo | Giuseppe Genco Russo 1964.jpg | CC0 (Commons) | Dated 24 February 1964 |
| Luigi Impastato | Peppino Impastato - child.jpg | PD-Italy | Family photo, about 1950 |
| Salvo Lima | Salvo Lima 1968.jpg | PD-Italy | 1968; the uploader's CC licence is not relied on |
| Leonardo Vitale, Libero Grassi, Piersanti Mattarella, Vito Ciancimino, Gaspare Spatuzza | (see media.json) | Fair use | Undated or post-1976 press photos |
| Filippo Graviano | none | — | The only candidate was an unrelated stock image of a pistol |

## Review 6 (2026-12-10): wave-2 dossiers

- Free: Emanuele Notarbartolo (before 1893), Joe Petrosino (about 1909).
- PD-Italy (pre-1976 Italian simple photographs): Mauro De Mauro (before 1970), Pietro Scaglione (before 1971).
- Fair use: Boris Giuliano, Giuseppe Di Cristina, Giuseppe Fava, Rita Atria, Rosario Livatino, Salvatore Cancemi. Several carry public-domain tags on Commons or it.wikipedia, but their dates are after 1976 or unverified.
- Rejected: Cancemi file by MartinezEsc21 (untrustworthy licence; the fair-use copy is used instead).

## Review 7 (2026-12-10): wave-3 dossiers

- PD-Italy: Gerlando Alberti (in court, dated 1970).
- Fair use: Francesco Di Carlo, Francesco Madonia, Gaetano Fidanzati, Pietro Aglieri.
- Rejected: Leonardo Messina (only a 2025 "own work" upload by MartinezEsc21). Nothing usable for Raffaele Ganci, Piddu Madonia, Gioacchino La Barbera or Melchiorre Allegra.

## Batch 5 — index cards (2026-12-10)
Search over 265 Sicilian index cards (find-images run 48486600266). 183 had files on their Wikipedia articles; 99 matched the person's name; 8 rejected after visual review (crowd or arrest scenes where the sitter is unclear: Salamone, Capizzi, Arena, Parisi; group/family photo: Dulcetta; non-portraits: Palmeri street inauguration, Panepinto monument; Sindona shown with a co-defendant). 91 added: 19 pd-italy (person died or photo dated before 1976), 3 free (Cuffaro CC BY-SA by Civa61; Famà CC BY-SA by Flavia Famà; Cascio Ferro US Treasury 1902), 69 fair use. Recent CC uploads of older press/police photos (e.g. Filippo and Giuseppe Marchese, Giuseppe Calderone, Aparo, Fragalà) are treated as fair use, not relying on the uploader's licence.

## Batch 6 — southern figures (2026-12-10)
Search over 182 Camorra, 'Ndrangheta and SCU figures (find-images run 48496726191). 62 name-matched files; 7 rejected after visual review (crowd/arrest scenes where the sitter is unclear: Francesco Schiavone, Enrico Alfano at Viterbo, Rocco Lo Presti, Vittorio Nappi; wrong subject: "Omicidio di Stefano Bontade" shown on both Paolo Rosario and Giorgio De Stefano; a hideout photo for Pasquale Condello). 55 added: 6 pd-italy (dated or subject died before 1976: Girolamo Piromalli 1974, Tripodo, Macrì, Mercuri, Simonetti 1955, Ammaturo), 49 fair use. Front-and-profile police photos are cropped to the front view by focus only.

## Batch 7 — broad search (2026-12-10)
Broad search (find-images-broad run 48505190972: Wikidata P18, every linked Wikipedia edition, Commons name search) over 364 people without photos. 173 had some file; 69 name-matched or P18. Rejected after review: homonyms (a footballer Luigi Giuliano, deputy Giovanni Martino Bonomo, cyclist Damiano Caruso, Governor Mario Cuomo, a violinist Salvatore Greco, the bandit Salvatore Giuliano for a 1954-born namesake, the 1916 judge Gaetano Costa for his 1951 namesake, Jesuit Joseph Cataldo, literary critic Antonio Piromalli, photographer Rocco Morabito, a 2013 senator Francesco Campanella, modern photos for men who died in 1982/1992), wrong subject (Cutolo's photo under Schiavone), tombs, churches, street signs, murals, pop-art, group/crowd shots, and files with no description (Leonardo Messina on fa.wikipedia; Salvatore Aversa). 23 added: 2 pd-italy (Giovanni Orcel, d. 1920; Calogero Bagarella, before 1969), 21 fair use.

## Batch 8 — news lead photos (2026-12-10)
For full dossiers without any Wikimedia image, hand-picked news articles about each person (scripts/og-targets.json) and fetched their lead image (fetch-og-images workflow). 28 articles → 15 images fetched (several sites block automated fetches); 10 rejected (site logos, scene or crowd photos, a horse-riding stock image, an arrest scene where the subject is unclear). 5 added as small fair-use copies credited to the publication: Raffaele Ganci (L'Unione Sarda), Cosimo Di Lauro (Sky TG24, cropped to him), Giuseppe "Piddu" Madonia (La Sicilia), Leonardo Messina (italyonthisday.com; same photo as on fa.wikipedia), Salvatore Montalto (LiveSicilia).

## Batch 9 — American figures (2026-12-10)
Broad search for the six American Connection dossiers (Wikidata items resolved from English Wikipedia titles). All six had the Wikidata/lead image of the right person: Luciano (NYPD mug shot 1931, public domain), Maranzano (public domain, author unknown), Bonanno (US federal mug shot, front view cropped), Carlo Gambino (NYPD, 1930s), John Gambino (US federal mug shot 1992) and Frank Cali (fair use; New York Times photo used on English Wikipedia).

## Batch 10 (2026-12-10)
Broad search for 11 new people (Pizza Connection defendants, wave 9). Only Mario Prestifilippo had a photo of the right person (police photograph; recent CC upload, used as fair use). Rejected: museum objects and paintings matched by surname (Lamberti), castles in Ticino (Catalano).

## Batch 11 — American wave 3 (2026-12-10)
Broad search for Genovese, Castellano, Gotti, Magaddino and Salvatore Catalano. Added 4: Magaddino and Genovese (New York World-Telegram & Sun collection, Library of Congress, public domain), Castellano (government trial exhibit mug shot; the Commons page links a New York Daily News article as its source, so the public-domain status rests on its being a US government record), Gotti (FBI booking photo, 1990). Rejected: castles in Ticino photographed by a namesake (Catalano), the Sparks Steak House entrance (scene, not a person), a mug shot of Peter Magaddino (different person) and a 1921 group photo.

## Batch 12 (2026-12-10)
Broad search for the 15 new Sicilian dossiers without photos (waves 10–15) found nothing usable: a pistol image on it.wikipedia, and a tomb and cathedral for a namesake of Pietro Tagliavia. The American wave 4 found public-domain photos of Joseph Profaci (New York World-Telegram, 1959), Albert Anastasia (NYPD photograph) and Frank Costello (Kefauver Committee, 1951). News pass: Domenico Rancadore added as fair use (International Business Times UK). Rejected: a modern mug shot of a younger man and a Carabinieri general on Di Maggio articles, and a photo of Giovanni Falcone on a Naimo article.

## Batch 13 (2026-12-10)
Broad search for six southern dossiers (Erminia Giuliano, Lo Russo, Panaro, Sebastiano Pelle, Giuseppe Barbaro, Rocco Morabito b. 1960) found only a photograph by a namesake photographer (rejected); the news pass on Panaro and Erminia Giuliano returned no usable image. Added public-domain NYPD photographs of Carmine Galante (1943) and Joseph Colombo (1970).

## Batch 14 — news lead photos (2026-12-10)
News pass for life-story people and other dossiers without photos (25 articles, 11 people; added with scripts/addimg-og.py). 6 added as small fair-use copies credited to the publication: Francesco Schiavone (police record card, Il Post), Giuseppe Di Matteo (show-jumping photo used by Open, Sky TG24 and Avvenire), Luigi Giuliano (inset portrait, Cronache della Campania), Rocco Morabito b. 1966 (NBC News), Rosetta Cutolo (QN, cropped from a composite with her brother), Filippo Graviano (in court, L'Espresso). Rejected: a prison corridor and a wedding photo of the victims Agostino and Castelluccio (Nino Madonia articles), site logos (Il Giornale for Oppedisano), a masked witness at a press conference (Mutolo), a Capaci bomb scene and a horse photo (Santino Di Matteo), an arrest scene with masked officers (Morabito), a bride (Rosetta Cutolo). Giuseppina Pesce left without a photo on purpose: she is a protected witness.

## Batch 15 — news lead photos (2026-12-10)
18 articles, 12 people. 4 added as fair use: Alfonso Caruana (aboutthemafia.com), Antonietta "Ninetta" Bagarella (LiveSicilia), Gaspare Mutolo (Il Foglio, between two Carabinieri), Roberto Mazzarella (Interior Ministry wanted-notice photo, via QN). Rejected: Mutolo in a mask; a Godfather still (Nino Madonia); site logos (Il Giornale, Irish Times); a prison door (Rogoli); a Carabinieri car; a photo on a Luigi Mancuso article that may show the prosecutor rather than Mancuso; an undated group photo where Ninetta Bagarella cannot be picked out.
