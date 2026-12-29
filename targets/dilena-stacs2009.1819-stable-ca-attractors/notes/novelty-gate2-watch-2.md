# Gate 2 Novelty Check — `dilena-stacs2009.1819-stable-ca-attractors`

- **Reviewer:** `watch-2` (independent of `scout-1`; excluded from Gate 3 on this target)
- **UTC:** `2026-12-24T15:23:34Z`
- **Verdict:** **`PASS`** (0 real collisions found across accessible OA sources, citation graphs, and mandatory registries; **major Gate 3 paywalled residuals flagged below, including a journal extension missed by `TARGET.md` and a 2012 attractor follow-up by the same authors**)

## 1. Primary Statement & License Verification

- **VoR PDF:** `https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.STACS.2009.1819` (HTTP `200`, 12 pp., 172,488 B, 33,332 chars extracted via `PDFKit`).
- **License (p. 348):** `Creative Commons Attribution-NoDerivs License` (`http://creativecommons.org/licenses/by-nd/3.0/`).
- **Verbatim Quote (Section 4, p. 346, verified against VoR PDF):**
  > It is not clear how stability is related to the existence of a unique subshift attractor. To our knowledge there are no examples of stable CA with two distinct subshift attractors. For a wide class of stable CA it is possible to prove that they have a unique subshift attractor (in particular surjective CA, see [FK07]) but the general question is open. If stable CA have a unique subshift attractor then Lemma 3.3 would be useless and we could derive Theorem 3.4 as a corollary of Theorem 3.5.
  > **Question 4.1.** Is there any stable CA with two distinct subshift attractors?
- **Preprint:** `arXiv:0902.1441v1` (2009-02-09; `.tex` 41,656 chars scanned; matches Question 4.1 verbatim).
- **Journal extension correction to `TARGET.md`:** `TARGET.md` states *"no paywalled journal extension found"*. In fact, **there IS a paywalled journal extension**:
  - Pietro Di Lena and Luciano Margara, *"On the undecidability of the limit behavior of Cellular Automata"*, *Theoretical Computer Science* **411**(7–9):1075–1084 (Feb. 2010), **`doi:10.1016/j.tcs.2009.11.016`** (Crossref `200`, `cited_by=9`; note one web redirect reported `.12.008`, whereas Crossref resolves `.11.016` as the canonical TCS record).

## 2. Local Dedup (`targets/`)

- Scanned `targets/` directory names and `TARGET.md` bodies (first 4,000 chars) for `dilena|di.?lena|margara|attractor|subshift|limit.?set|cellular.?autom|stacs.?2009` / `10.4230/LIPIcs.STACS.2009.1819` / `0902.1441`:
  - Matches: `dilena-stacs2009.1819-stable-ca-attractors` (self), `guillon-stacs2010.2474-ultimate-set-rice` (body reference), `salo-1310.0650-subshift-games` (distinct), `schroder-stacs2009.1855-sel-cm-limits`, `schweikardt-stacs2009.1857-mp2s-subexp-heads`, `zimand-stacs2009.1812-strong-infinite-extractor` (same conference, distinct). No duplicate target.

## 3. Citation Graph Coverage (`OpenAlex` SKIPPED — `$0` until `2026-12-25T04:40Z`)

- **`10.4230/LIPIcs.STACS.2009.1819` (primary STACS 2009):**
  - `S2`: HTTP `200`, **9/9** citers fetched (Hellouin 2014 thesis; Borello–Cervelle–Vanier *ICALP'14* `1402.3766`; Ballier–Guillon–Kari *Fund. Inf.* 2011 `10.3233/FI-2011-527`; Guillon–Richard *STACS'10* `1001.0253`; Acerbi–Dennunzio–Formenti *TCS'09* `10.1016/j.tcs.2009.05.004`; Cattaneo–Dennunzio–Formenti–Provillard *LATA'09* `10.1007/978-3-642-00982-2_26`; Dennunzio–Formenti–Kůrka *Handbook of Natural Computing* 2012 + dup record; Jolivet 2009).
  - `OCv2`: HTTP `200`, `0` records. `Crossref`: HTTP `404`.
- **`10.1016/j.tcs.2009.11.016` (TCS 2010 journal extension):**
  - `Crossref`: HTTP `200`, `cited_by=9`. `OCv2`: HTTP `200`, `9` records. `S2`: HTTP `200`, **15/15** citers fetched (incl. **`10.3233/FI-2012-641`** Di Lena–Margara *Fund. Inf.* 2012, **`10.1016/j.ic.2020.104532`** Di Lena 2020, **`hal-01656361`** Di Lena *AUTOMATA'17*, **`10.1016/j.ins.2014.07.007`** Di Lena–Margara 2014, **`1107.5228`** Dennunzio–Formenti–Provillard *I&C'12*, **`1410.2144`** Chang 2014, **`10.3233/FI-2012-642`** Dennunzio 2012, **`10.3390/g15050030`** Fields–Glazebrook 2024, `10.5753/etc.2017.3192`).
- **`10.3233/FI-2012-641` (Di Lena & Margara, *"On the Undecidability of Attractor Properties for Cellular Automata"*, *Fund. Inf.* 2012):**
  - `Crossref`: HTTP `200`, `cited_by=1`. `OCv2`: HTTP `200`, `1` record. `S2`: HTTP `200`, **3/3** citers (all Di Lena / Margara NCA papers: 2014 *Inf. Sci.*, 2017 *AUTOMATA*, 2020 *I&C*).
- **`10.3233/FI-2011-527` (Ballier–Guillon–Kari, *"Limit Sets of Stable and Unstable Cellular Automata"*, *Fund. Inf.* 2011):**
  - `Crossref`: HTTP `200`, `cited_by=6`. `OCv2`: HTTP `200`, `6` records. `S2`: HTTP `200`, **12/12** citers (incl. **`1301.3790`** Ballier *ETDS'13*, **`1911.10731`** Törmä *AUTOMATA'20*, **`2204.06215`** *JCSS'22/23*, **`1512.03696`** Delacourt–Moothathu/Marie *MST'17*, **`10.1090/S0002-9947-2014-06259-4`**, **`10.1007/978-3-642-28332-1_43`** Salo–Törmä *LATA'12*).
- **`10.1017/etds.2013.72` (Ballier *ETDS* 2013):**
  - `Crossref`: HTTP `200`, `cited_by=2`. `OCv2`: HTTP `200`, `3` records. `S2`: HTTP `200`, **4/4** citers (incl. **`1505.00395`** *Topol. Appl.* 2019).
- **`10.3233/FI-2012-642` (Dennunzio 2012):** `CR`: `200` (`cited_by=15`), `OCv2`: `200` (`16` records, mostly non-uniform/phys-d/I&C).
- **`10.1007/978-3-642-28332-1_43` (Salo–Törmä *LATA* 2012):** `CR`: `200` (`cited_by=0`), `OCv2`: `200` (`0` records).

## 4. OA Full-Text Scans (Clean — 0 Hits on Q4.1 Resolution)

Scanned for `subshift attractor`, `two distinct.*attractor`, `unique.*attractor`, `Di Lena|Margara|dLM09|LM09|LM10`, `Parry|maximal entropy|MME`, `4.1|Question 4|open question|open problem`, `spreading`, `stable CA|stable cellular`:
1. **`arXiv:0902.1441v1`** (`.tex` 41,656 chars): author preprint of `STACS.2009.1819`; states Question 4.1 verbatim.
2. **`arXiv:1001.0253`** (`.tex` 47,314 chars) & **`LIPIcs.STACS.2010.2474`** (PDF 33,104 chars, Guillon–Richard): cites `[dLM09]`; 0 hits on `subshift attractor` / `two distinct` / `unique.*attractor`.
3. **`arXiv:1402.3766`** (`.tex` 57,144 chars, Borello–Cervelle–Vanier *ICALP'14*): cites `[dLM09]` & `BGK11`; `subshift attractor` only in `[FK07]` bibliography entry.
4. **`arXiv:1808.08716v2`** (`.tex` 199,959 chars, *The generic limit set of cellular automata*): discusses `[FK07]` spreading cylinders and Kůrka's infinite subshift attractors; cites Di Lena–Margara *I&C'08* only; 0 hits on `stable CA` unique subshift attractor.
5. **Hellouin de Menibus (2014) PhD thesis** (`http://www.theses.fr/2014AIXM4729/document`, PDF 335,039 chars): cites `[LM09]` regarding μ-limit measures sets; 0 hits on `subshift attractor` / `two distinct`.
6. **`arXiv:1301.3790`** (`.tex` 73,823 chars, Ballier *ETDS'13*, *"Limit sets of stable Cellular Automata"*): 0 hits on `subshift attractor`, `two distinct`, `unique.*attractor`, `spreading`, or `Di Lena`/`Margara` (studies characterization of stable CA limit sets as sofic shifts admitting steady epimorphisms; `maximal entropy` refers only to irreducible fiber product components).
7. **`arXiv:1107.5228`** (`.tex` 141,826 chars, Dennunzio–Formenti–Provillard *I&C'12*): cites Di Lena–Margara; 0 hits on `subshift attractor`.
8. **`arXiv:1410.2144`** (`.tex` 56,137 chars, Chang *JCA'14/17*): cites `LM-TCS2010`; 0 hits on `subshift attractor`.
9. **`arXiv:1911.10731`** (`.tex` 70,838 chars, Törmä *AUTOMATA'20*) & **`arXiv:2204.06215`** (`.tex` 131,543 chars, *JCSS'22/23*): both cite `BGK11`; 0 hits on `subshift attractor` / Q4.1.
10. **`arXiv:1505.00395`** (`.tex` 56,493 chars, *Topol. Appl.* 2019): cites Ballier `ETDS'13` on semi-open codes; 0 hits on `subshift attractor`.
11. **`arXiv:2211.14216`** (`.tex` 21,138 chars): uses a different definition ("stable cellular automata" preserving reflection/modulo-recurrent/richness); 0 hits on `subshift attractor`.
12. **`hal-01656361`** (PDF 33,307 chars, Di Lena *AUTOMATA'17*, NCA): 0 hits on `subshift attractor` / `two distinct` / `unique.*attractor`.

## 5. Mandatory Registries & Search Queries

- **`isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
  - `'STACS.2009.1819'` -> `counts={}`
  - `'subshift attractor'` -> `counts={}`
  - `'stable cellular automata'` -> `counts={}`
- **`lefttosolve.com`:** `q=STACS.2009.1819` -> HTTP `200`, `total=5` (unrelated: `pit-derandomization`, `finitely-ambiguous-cfl-union-ucfl`, `krw-constant-loss`, etc.).
- **`hexagonmath.org`:** `STACS.2009.1819` -> HTTP `200`, `total=0`.
- **`zenodo.org`:** `STACS.2009.1819` -> HTTP `200`, `total=0`.
- **`hal.science`:** `STACS.2009.1819` -> HTTP `200`, `numFound=0`; `dilena` -> `numFound=1` (Di Lena & Margara STACS 2009 record itself).
- **`datacite.org`:** `STACS.2009.1819` -> HTTP `0` (read timeout — residual).
- **`figshare.com` (POST):** `STACS.2009.1819` -> HTTP `200`, `5` unrelated results (1819 historical items).
- **`GitHub`:** repos `dilena` -> `0`; issues `dilena` -> `2`:
  - `facebookresearch/atlas-lean#41183` (*"Expand the node on undecidable properties of limit set dynamics"* — 8-page Lean formalization plan for STACS 2009; flagged below as residual).
  - `fractastical/morpholib#15` (Rule 30 Open Problem B — unrelated).
- **`arXiv API`:**
  - `all:"subshift attractor"` -> `2` hits (`0902.1441v1`, `1808.08716v2`, both scanned).
  - `all:"unique subshift"` -> `1` hit (`0902.1441v1`).
  - `all:"stable cellular automata"` -> `2` hits (`1301.3790v1`, `2211.14216v6`, both scanned).
  - `all:"stable cellular" AND all:attractor` -> `0`.
  - `au:"Di Lena" AND all:"attractor"` -> `1` hit (`0902.1441v1`).
- **`search_web` queries:**
  1. `"On the undecidability of the limit behavior of Cellular Automata" "Di Lena" "Margara" 411 1075`
  2. `"stable CA" "two distinct subshift attractors" OR "unique subshift attractor" "Di Lena" OR "Ballier" OR "Kůrka" OR "Kurka"`
  3. `"Limit Sets of Stable and Unstable Cellular Automata" "Ballier" "Guillon" "Kari" "subshift attractor"`
  4. `"10.1016/j.tcs.2009.12.008" OR "On the undecidability of the limit behavior of Cellular Automata" "pdf" OR "unibo" OR "doi"`
  5. `"On the Undecidability of Attractor Properties for Cellular Automata"`
  6. `"unique subshift attractor" "cellular automata" OR "cellular automaton"`
  7. `"1301.3790" OR "Limit sets of stable cellular automata" "subshift attractor" OR "unique"`
  8. `"Salo" "Törmä" "On Stable and Unstable Limit Sets" "subshift attractor" OR "unique"`
  9. `"On the Undecidability of Attractor Properties for Cellular Automata" "stable" OR "two distinct" OR "subshift"`

## 6. Disclosed Residuals (Priority for Gate 3)

1. **Paywalled same-author journal extension:** Di Lena & Margara, *Theoretical Computer Science* **411**(7–9):1075–1084 (2010), `10.1016/j.tcs.2009.11.016` (`TARGET.md` inaccurately states no journal extension exists). Check whether Question 4.1 is restated, modified, or answered in the journal version.
2. **Paywalled same-author 2012 attractor follow-up:** Di Lena & Margara, *"On the Undecidability of Attractor Properties for Cellular Automata"*, *Fundamenta Informaticae* (2012), `10.3233/FI-2012-641`. High-priority check (exact topic match!).
3. **Paywalled `BGK11`:** Ballier–Guillon–Kari, *"Limit Sets of Stable and Unstable Cellular Automata"*, *Fundamenta Informaticae* **110**(1–4):45–57 (2011), `10.3233/FI-2011-527` (`S2` `americanae` link not a direct PDF).
4. **Other paywalled/unscanned citers:**
   - `10.1016/j.tcs.2009.05.004` (Acerbi–Dennunzio–Formenti *TCS'09*)
   - `10.1007/978-3-540-92910-9_2` (Dennunzio–Formenti–Kůrka *Handbook of Natural Computing* 2012)
   - `10.1007/978-3-642-28332-1_43` (Salo–Törmä *LATA'12*)
   - `10.1016/j.ins.2014.07.007` (Di Lena–Margara *Inf. Sci.* 2014) & `10.1016/j.ic.2020.104532` (Di Lena *I&C* 2020)
   - `10.1090/S0002-9947-2014-06259-4` (Pavlov–Schraudner 2015; AMS OA PDF not fetched)
   - `10.5556/j.tkjm.54.2023.4635` (TKJM 2023, citing `ETDS'13`)
   - `10.3390/g15050030` (Fields–Glazebrook *Games* 2024) & `10.5753/etc.2017.3192` (*ETC* 2017)
   - `hal-01297566v1` (*LATA'09* non-uniform CA) & Jolivet 2009 (*"What subshifts are the limit set of a cellular automaton?"*)
5. **Timed-out / skipped endpoints:**
   - **`OpenAlex`** (`$0` daily budget until `2026-12-25T04:40Z` — re-check after reset for any post-2020 citers missed by `S2`/`OCv2`).
   - `DataCite` timed out (`HTTP 0`).
   - `arXiv:1512.03696` timed out (`HTTP 0`).
6. **GitHub PR check:** `facebookresearch/atlas-lean#41183` title/summary only inspected; inspect PR diff/discussion if accessible in Gate 3 to verify Question 4.1 isn't already solved/mentioned there.
