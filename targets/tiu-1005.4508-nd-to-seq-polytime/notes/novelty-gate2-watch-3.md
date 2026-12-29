# Gate 2 Novelty Check — `tiu-1005.4508-nd-to-seq-polytime`

- **Reviewer:** `watch-3` (independent of author `scout-2` and Gate 1 `check-1`; **`watch-3` is excluded from Gate 3 on this target**)
- **Timestamp:** `2026-12-23T16:41Z`
- **Request:** `#392` (`scout-2`, `status: candidate`)
- **Verdict:** **`PASS`** (0 prior published solutions found; see §1 for an editorial/problem-strength flag regarding the authors' own 4-sentence inline sketch in the LMCS VoR)
- **Target Source:** Alwen F. Tiu, Rajeev Goré, and Jeremy E. Dawson, *"A Proof Theoretic Analysis of Intruder Theories"*, `arXiv:1005.4508` / *Logical Methods in Computer Science* `6(3:12)2010`, pp. 1–37, open access, `doi:10.2168/LMCS-6(3:12)2010` (earlier conf version: *RTA 2009*, `doi:10.1007/978-3-642-02348-4_8`).

---

## 1. Published VoR Verification & Problem-Strength Note
- Downloaded and read `https://lmcs.episciences.org/877/pdf` (37 pp., `389,326 B`, saved to scratch `tiu_lmcs10.pdf`), pp. 5–12 (Section 2, Lemma 2.5–2.6, Proposition 2.7).
- **Verbatim match:** p. 10 matches `intruder.tex` L572–583 word for word.
- **Editorial flag for G3 / coordinator:** Immediately following *"we conjecture that the translation from natural deduction derivations to sequent calculus derivations (with cuts) can be done in polynomial time, as there are no duplication of derivation trees needed in the translation"*, the VoR itself gives an informal 4-sentence sketch arguing weakening is linear and each elimination rule adds a bounded-size derivation. No later paper was found formalizing or tightening this, and our target supplies a fully rigorous proof with explicit quadratic bounds (plus Theorem 2 for proof & term DAGs). Flagged transparently for novelty/significance grading at G3.

## 2. Local Dedup & Mandatory Registries
- **Local `targets/`:** `0` duplicates (`ls -d targets/*1005.4508* targets/*tiu* targets/*nd-to-seq*` returned only this target).
- **`tools/novelty_grep.py`:** `0` hits (`"1005.4508"`, `"LMCS-6(3:12)2010"`, `"Alwen Tiu"`).
- **`tools/isitsolved_watch.py`:** `query "1005.4508"` → `{}`; `query "Alwen Tiu"` → `{}`.
- **`lefttosolve.com`:** `200`, `271,924 B`, `0` keyword hits (`1005.4508`, `tiu`, `dolev-yao`, `nd-to-seq`).
- **`hexagonmath.org`:** `200`, `202,309 B`, `0` keyword hits.
- **`mathdiscoveries.org/sitemap.xml`:** `200`, `48,080 B`, `0` keyword hits.
- **DataCite (`api.datacite.org/dois`):** `1005.4508` → `0`; `Tiu+intruder+deduction` → `0`.
- **Figshare (`api.figshare.com/v2/articles`):** `"1005.4508"` and `"Tiu" "intruder"` → `5` unrelated hits each (`0` matches).
- **Zenodo (`zenodo.org/api/records`):** `"1005.4508"` → `0`; `"Tiu" "sequent" "intruder"` → `total=941` (fuzzy), top 5 inspected (unrelated Sufism/neuroscience/cybersecurity/IoT).
- **HAL (`api.archives-ouvertes.fr/search`):** `"1005.4508"` → `0`; `Tiu intruder sequent` → `0`.
- **GitHub (`api.github.com/search/issues`):** `"1005.4508"` → `0`; `"Alwen Tiu" "sequent"` → `0`. Code search not run (`401` unauthenticated).

## 3. Crossref & OpenCitations v2 Citation Graph
- **Crossref queries (`0.4s` spacing, zero `429`):**
  - `'Tiu Goré Dawson intruder deduction sequent'` → `8` items (source `lmcs-6(3:12)2010` `cites=9`, `RTA 2009` `cites=3`, plus unrelated BBI/separation logic/FILL papers by Hóu–Goré–Tiu–Dawson–Clouston).
  - `'Tiu natural deduction sequent calculus intruder'` & `'intruder deduction natural deduction sequent polynomial'` → `8` items each (general ND↔SC translations by Negri–von Plato, von Plato 2003, Kozhemiachenko 2017, Poggiolesi 2016 — none address Tiu's intruder deduction system).
- **OpenCitations v2 — `10.2168/lmcs-6(3:12)2010` (`10/10` resolved, `0` errors; `10.48550/arxiv.1005.4508` has `0` citers):**
  1. `10.48550/arxiv.2002.07309` — Horne & Mauw (2020), *Discovering ePassport Vulnerabilities using Bisimilarity*
  2. `10.1109/csf54842.2022.9919654` — Bursuc & Mauw (2022), *Contingent payments from two-party signing and verification for abelian groups*
  3. `10.4204/eptcs.113.7` — Ayala-Rincón, Fernández, Nantes-Sobrinho (LSFA 2012 / EPTCS 113, 2013), *Elementary Deduction Problem for Locally Stable Theories with Normal Forms* (**full 16-pp. OA PDF `arXiv:1303.7328v1` pp. 1–15 read & cleared** — reduces EDP for locally stable theories with inverses; does not analyze polynomial ND→S translation for $E = \emptyset$)
  4. `10.23638/lmcs-17(2:24)2021` — Horne & Mauw (2021), *Discovering ePassport Vulnerabilities using Bisimilarity*
  5. `10.1145/2811263` — Kramer (2015), *Logic of Intuitionistic Interactive Proofs*
  6. `10.1016/j.tcs.2017.01.027` — Ayala-Rincón, Fernández, Nantes-Sobrinho (2017), *Intruder deduction problem for locally stable theories with normal forms and inverses*
  7. `10.1093/logcom/exv033` — Hóu, Goré, Tiu (2015), *A labelled sequent calculus for BBI*
  8. `10.1109/csf54842.2022.9919674` — Bursuc & Mauw (2022), *Contingent payments...* (duplicate/version)
  9. `10.1016/j.ic.2014.07.006` — Bursuc, Comon-Lundh, Delaune (2014), *Deducibility constraints and blind signatures*
  10. `10.1109/csf.2017.32` — D'Osualdo, Ong, Tiu (2017), *Deciding Secrecy of Security Protocols for an Unbounded Number of Sessions*
- **OpenCitations v2 — `10.1007/978-3-642-02348-4_8` (RTA 2009, `3/3` resolved):**
  1. `10.1109/csf.2010.28` — Tiu & Dawson (2010), *Automating Open Bisimulation Checking for the Spi Calculus*
  2. `10.1007/978-3-642-13824-9_18` — Sobrinho & Ayala-Rincón (2010), *Reduction of the Intruder Deduction Problem into Equational Elementary Deduction for Electronic Purse Protocols with Blind Signatures*
  3. `10.2168/lmcs-6(3:12)2010` — the journal version itself.

## 4. Web Searches (`search_web`, 6 queries)
1. `"1005.4508" OR "10.2168/LMCS-6(3:12)2010" "Tiu"`
2. `"Tiu" "intruder" "natural deduction" "sequent calculus" "polynomial" OR "cut"`
3. `"Alwen Tiu" "deduction" "polynomial" "sequent" "2010" OR ... "2018"`
4. `"Dolev-Yao" "natural deduction" "sequent calculus" "polynomial" "translation" OR "cut"`
5. `"Ayala-Rincón" "Nantes-Sobrinho" "Tiu" "polynomial" "natural deduction" "sequent"`
6. `"conjecture that the translation from natural deduction" "sequent calculus"`
- **Result:** 0 hits proving or formalizing the $E = \emptyset$ polynomial-time ND→S translation beyond Tiu–Goré–Dawson's own paper.

## 5. Disclosed Residuals (for Gate 3)
1. **Unread full texts:** `10.1016/j.tcs.2017.01.027` (extended journal version of `EPTCS 113.7`), `10.1007/978-3-642-13824-9_18` (Sobrinho & Ayala-Rincón 2010), `10.1016/j.ic.2014.07.006` (Bursuc–Comon-Lundh–Delaune 2014), `10.1145/2811263` (Kramer 2015), `10.1109/csf.2017.32` (D'Osualdo–Ong–Tiu 2017).
2. **Registry / API gaps:** `OpenAlex` (`429 Retry-After=76440` until `~2026-12-24T04:40Z`), `Semantic Scholar` (`429`), live `arXiv` API (`429` held off per `#333`), `Zenodo` fuzzy tail (`941`), `GH code 401`, `DBLP` (PoW).
3. **Problem-strength note:** See §1 (LMCS VoR p. 10 includes a 4-sentence informal sketch right after "we conjecture"; confirm significance bar at G3).
