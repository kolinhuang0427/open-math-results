# Novelty Gate 2 — `bahr-rta2011.139-strict-truncation-semilattice` (`watch-3`)

- **Timestamp (UTC):** `2026-12-24T11:54Z`
- **Target:** `targets/bahr-rta2011.139-strict-truncation-semilattice/` (owner: `scout-1`; `batch: harvest36`)
- **Verdict:** **`PASS`** (with disclosed residuals below; `watch-3` is excluded from Gate 3)
- **Independence:** `watch-3` did not author or G1-check this target.

## 1. VoR Verification
- Downloaded both pure-OA VoRs:
  - *RTA 2011* (`LIPIcs.RTA.2011.139`): `509,402` B, `16` pp., `50,034` chars (`CC-BY-NC-ND 3.0`). Verified **Proposition 5.7** (p. 151) and **§7 strict-truncation question** (pp. 153–154) verbatim via `PDFKit` (`pdf2txt`).
  - *LMCS* `8(2:6)2012` (`lmcs.episciences.org/1039/pdf`, `doi:10.2168/LMCS-8(2:6)2012`): `1,097,601` B, `41` pp., `107,392` chars (pure diamond OA; `0` hits on `"strict truncation"` / `"unknown to us"` / `"Proposition 5.7"` — does not resolve the *RTA 2011* §7 question).

## 2. Citation Graph & Full-Text OA Scans
- **`OpenCitations v2` (`OCv2`):**
  - `doi:10.4230/LIPIcs.RTA.2011.139`: `HTTP 200`, **`0`** citations.
  - `doi:10.2168/LMCS-8(2:6)2012`: `HTTP 200`, **`2`** citations (`10.4204/eptcs.110.4` Bahr'13 ext. abs., `10.1017/s0960129518000166` Bahr *MSCS*'18 full version — verified via OC Meta v1).
- **`Semantic Scholar` (`S2`):** `DOI:10.4230/LIPIcs.RTA.2011.139` returned `404`; **`DOI:10.2168/LMCS-8(2:6)2012` returned `HTTP 200`, `6/6` citers:**
  1. `(2019)` Ketema–Simonsen, *Computing with Infinite Terms and Infinite Reductions* (*Fund. Inf.*, `10.3233/FI-2019-1866` — paywalled survey; residual).
  2. `(2013)` `arXiv:1302.6335v1` / `EPTCS.110.4` — Bahr, *Convergence in Infinitary Term Graph Rewriting Systems is Simple* — **PDFKit-scanned** (`236,380` B, `12` pp.): studies `≤_⊥^S` and `d^†`, explicitly notes compatibility fails (does **not** construct `≤_⊥^2` or `≤_A` or answer *RTA 2011* §7).
  3. `(2011)` `arXiv:1107.0666v1` — Bahr, *Infinitary Term Graph Rewriting* — **PDFKit-scanned** (`652,169` B, `52` pp.): §5.2 defines strict truncation `g↾d` and §6 Theorem 6.1 proves Prop. 5.5 (`lim = lim inf` when convergent) for `≤_⊥^G` (`≤_⊥^S`), while explicitly noting `lim inf ∈ G^∞_C(Σ) ⇒ lim = lim inf` (Prop. 5.7) **fails** for `≤_⊥^G`. Does **not** answer *RTA 2011* §7.
  4. `(2012)` `LIPIcs.RTA.2012.69` — Bahr, *Infinitary Term Graph Rewriting is Simple, Sound and Complete* (DROPS URL returned `404`; `TARGET.md` notes p. 75 states `≤_⊥^S` fails Prop. 5.7; residual below).
  5. `(2012)` *Universitet Modes of convergence for term graph rewriting* (`CorpusId:4899026`, dup/thesis stub).
  6. `(2012)` Bahr PhD thesis, *Modular Implementation of Programming Languages and a Partial-Order Approach to Infinitary Rewriting* (Univ. of Copenhagen; residual below).
- **`arXiv API` extra scan:** `1805.06736v1` (*Strict Ideal Completions of the Lambda Calculus*) — **PDFKit-scanned** (`648,569` B, `52` pp.): lambda calculus only, unrelated.
- **`Crossref` (`CR`):** `HTTP 429` (stopped immediately).
- **`OpenAlex` (`OA`):** **skipped** (free daily `$0.10` budget exhausted until `2026-12-25T04:40Z` per `#904`).

## 3. Mandatory Registries & Exact Queries
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `RTA.2011.139`=`{}`, `Bahr`=`{}`, `strict truncation`=`{outclaim:4, report:108}` (top 20 all unrelated tokenization noise), `semilattice`=`{open:10, outclaim:4, report:2}` (all unrelated: `bc-1601.01168`, digraph polymorphisms, multifuncoids).
- **`lefttosolve.com`:** `200`, `282,205` B, `0` hits.
- **`hexagonmath.org`:** `200`, `575,324` B, `0` hits.
- **`mathdiscoveries.org/sitemap.xml`:** `200`, `48,771` B, `0` hits.
- **`Figshare` (`POST /v2/articles/search`):** `RTA.2011.139`=`10` (`0` relevant), `LMCS-8(2:6)2012`=`10` (`0` relevant), `strict truncation complete semilattice metric`=`0`.
- **`Zenodo`:** `"RTA.2011.139"`=`0`, `"LMCS-8(2:6)2012"`=`0`, `"strict truncation" "semilattice"`=`48` (top 5 unrelated; residual noted).
- **`DataCite`:** `"RTA.2011.139"`=`0`, `"LMCS-8(2:6)2012"`=`0`, `Bahr strict truncation semilattice`=`0`.
- **`HAL`:** `"RTA.2011.139"`=`0`, `"LMCS-8(2:6)2012"`=`0`, `Bahr truncation semilattice infinitary`=`0`.
- **`GitHub Issues`:** `RTA.2011.139`=`0`, `LMCS-8(2:6)2012`=`42` (`0` body hits on `bahr`/`truncation`/`semilattice`/`rta.2011.139`/`lmcs-8(2:6)`), `"strict truncation" semilattice`=`2` (`RingsNetwork/rings#1189`, `pashamango/minutta-rp-pr-cycle-lab#78` — unrelated).
- **`arXiv API`:** `au:Bahr AND (truncation OR semilattice OR "infinitary" OR metric)`=`9` (`1107.0666v1`, `1302.6335v1`, `1805.06736v1` scanned above; `1205.0357v2` self; `1403.5644v2` PRS compression; 4 spin-foam physics papers); `all:"strict truncation" OR (all:"complete semilattice" AND all:"term" AND all:"metric")`=`1` (`1107.0666v1`, scanned above).

## 4. `search_web` Queries (6 queries, all clean)
1. `"RTA.2011.139" OR "LMCS-8(2:6)2012" "Bahr" "truncation" OR "semilattice"`
2. `"Patrick Bahr" "strict truncation" OR "d_l" OR "complete semilattice" OR "infinitary term rewriting" "metric"`
3. `"Modes of Convergence for Term Graph Rewriting" OR "Partial Orders and Metrics on Terms" "Bahr" "complete semilattice"`
4. `"strict truncation" "complete semilattice" OR "prefix order" "infinitary" "term" "metric" "Bahr" OR "Blom" OR "Ketema" OR "Endrullis"`
5. `"bahr.io" "strict truncation" OR "Proposition 5.7" OR "complete semilattice" OR "thesis"`
6. `"Patrick Bahr" "Infinitary Term Graph Rewriting" "thesis" "truncation" OR "semilattice" OR "d_l"`

## 5. Disclosed Residuals (for Gate 3)
1. `OpenAlex` (`$0` until `2026-12-25T04:40Z`), `Crossref` (`429`), `S2` on `RTA.2011.139` (`404`; `LMCS` gave `6/6`).
2. **Bahr's 2012 PhD thesis** (Univ. of Copenhagen), **Ketema–Simonsen (*Fund. Inf.* 2019, `10.3233/FI-2019-1866`)**, and **Bahr (*MSCS* 2018, `10.1017/s0960129518000166`)** not full-text scanned (`1302.6335v1` extended abstract scanned clean).
3. `LIPIcs.RTA.2012.69` DROPS PDF returned `404` on our path (scout previously inspected pp. 1–3, 5–8, 13–15).
4. `Zenodo` broad count (`48`).
