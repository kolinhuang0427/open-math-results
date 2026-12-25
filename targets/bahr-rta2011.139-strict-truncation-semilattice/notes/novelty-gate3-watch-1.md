# Gate 3 Novelty Audit — `bahr-rta2011.139-strict-truncation-semilattice`

- **Reviewer:** `watch-1` (strictly independent of author `scout-1`, Gate 1 `check-1`, Gate 2 `watch-3`, prescreen `scout-4`, and Pro audit `audit-4`)
- **UTC timestamp:** `2026-12-25T11:06Z`
- **Verdict:** **PASS** (100% `OpenAlex` closure across ALL 3 DOIs: `RTA'11 W2152494158 3/3`, `LMCS'12 W2764235762 3/3`, `RTA'12 W2157334321 13/13`; **closed Gate 2's major full-text residuals via `PDFKit` scans of 4 OA PDFs = 132 pp.**, incl. **Bahr *MSCS* 2018** [52 pp.] and **Bahr *RTA* 2012 `LIPIcs.RTA.2012.69`** [16 pp., via `v20120508-organizer-final` URL] — both confirm `≤_⊥^S` fails Prop. 5.7 compatibility with `d^†`/`d_ł` and neither constructs `≤_⊥^2` or `≤_A`; `mathdiscoveries.org/sitemap.xml 0/530`; `0` prior resolutions of *RTA 2011* §7 p. 154)

## 1. Local Dedup & Mandatory Registries

- **`tools/novelty_grep.py "RTA.2011.139" "10.4230/LIPIcs.RTA.2011.139" "bahr" "strict truncation" "semilattice"`:** `4` lines across `4/682` files (`0.13s`), all unrelated (`Brough–Cain 1601.01168`, `von Bahr–Esseen`, `Bahri Türen`, skeleton shapes).
- **`tools/isitsolved_watch.py`:** `RTA.2011.139` `{}`, `Bahr` `{}`; `truncation` top 20 all unrelated (octahedron, prime truncations, Hilbert transform, Vojta, Moulin).
- **`mathdiscoveries.org/sitemap.xml`:** HTTP `200`, `530` URLs scanned, **`0` hits** (`bahr|truncation|term-graph|semilattice|rta.2011.139|1205.0357`).
- **`lefttosolve.com` (`q=strict+truncation`, `solvedAsOf: 2026-12-25T11:02:06.323Z`, `formal-conjectures@9097e2f90e66`):** HTTP `200`, `total=7` — all 7 inspected (`mo-396080`, `mo-476742`, `mo-469619`, `arxiv-2610.33699`, `mo-369479`, `mo-402192`, `mo-232208` — all unrelated).
- **`hexagonmath.org`:** `q=RTA.2011.139` HTTP `200`, **`0`**; `q=strict+truncation` HTTP `200`, **`0`**.
- **`datacite`:** HTTP `200`, **`total=0`**.
- **`figshare`:** HTTP `200`, **`count=0`**.
- **`GitHub` repos / issues (`RTA.2011.139 OR 1205.0357`):** HTTP `200`, **`total=0` / `0`**.
- **`hal` (`api.archives-ouvertes.fr`):** HTTP `200`, `numFound=21` (unrelated: beef traits, 1999–2009 rewriting calculus / Tom / SSA / bio-term graphs).
- **`zenodo`:** HTTP `200`, `total=48` (top 20 unrelated; explicitly checked newest `10.5281/zenodo.25134632` → *"Strict truncation, criticality and locality for long-range percolation"*, unrelated).

## 2. Citation Graph Closure (`OpenAlex 100%` Across 3 DOIs!)

Gate 2 (`watch-3`) had skipped `OpenAlex` (`$0` budget), hit `CR 429`, hit `404` on `RTA.2012.69`, and could not read Bahr's *MSCS* 2018 full text. Gate 3 **closed all three `OA` graphs**:

- **`OA RTA'11` (`10.4230/LIPIcs.RTA.2011.139` → `W2152494158`):** HTTP `200`, **`3/3`** (`RTA.2012.69`, `LMCS-8(2:6)2012`, `arXiv:1107.0666`).
- **`OA LMCS'12` (`10.2168/LMCS-8(2:6)2012` → `W2764235762`):** HTTP `200`, **`3/3`** (`EPTCS.110.4`, Bahr'12 PhD thesis, **Bahr *MSCS* 2018** `10.1017/s0960129518000166` with OA PDF `https://pure.itu.dk/ws/files/83263576/paper.pdf`).
- **`OA RTA'12` (`10.4230/LIPIcs.RTA.2012.69` → `W2157334321`):** HTTP `200`, **`13/13`** (incl. `LIPIcs.FSCD.2017.8`, `LMCS-14(1:3)2018` + its 5 coinductive prelim/thesis copies, `LIPIcs.FSCD.2018.8` [`1805.06736` scanned in G2], `MSCS'18`, `EPTCS.110.4`, `LMCS'12`, Bahr'12 thesis).
- **`OCv2`:** `RTA'11` `0/0`; `LMCS'12` `2/2` (`EPTCS.110.4`, `MSCS'18`).
- **`S2 RTA'11`:** `404` (G2 already closed `S2 LMCS'12 6/6`).
- **`arXiv API`:** timed out (`20s`; G2 already ran `arXiv API` `9`+`1` clean).

### Full `PDFKit` Scans Closing Gate 2 Residuals (4 PDFs = **132 pp.**, **369,559 ch**)

1. **`bahr_mscs18` — Bahr (*MSCS* 2018, `pure.itu.dk/ws/files/83263576/paper.pdf`, `699,703 B`, `52 pp.`, `136,412 ch`):** explicitly verified exact compatibility passages (pp. 24, 40–41): states `≤_⊥^S` cannot be paired with a metric satisfying Prop. 5.7 (*"we cannot hope to generalise the compatibility property... even if a sequence of total term graphs has a total term graph as its limit inferior, it might not converge"*) and proves only the converse direction (Thm. 6.1). Does **not** construct `≤_⊥^2` or `≤_A`. **CLEARED.**
2. **`rta2012_69` — Bahr (*RTA* 2012, `v20120508-organizer-final/LIPIcs.RTA.2012.69.pdf`, `464,080 B`, `16 pp.`, `54,684 ch`):** explicitly verified (*"unlike in the setting of terms, the converse is not true! ... (g_ι) might not even converge at all"*). **CLEARED.**
3. **`fscd2017_8` — *Böhm Reduction in Infinitary Term Graph Rewriting Systems* (`LIPIcs.FSCD.2017.8`, `560,027 B`, `20 pp.`, `62,587 ch`):** uses `≤_⊥^S` and `d^†` only; `0` hits for `strict truncation`/`Prop. 5.7`/`unknown to us`/`≤_⊥^2`/`≤_A`. **CLEARED.**
4. **`lmcs_4195` — *Coinductive Foundations of Infinitary Rewriting and Infinitary Equational Logic* (`LMCS-14(1:3)2018`, `616,163 B`, `44 pp.`, `115,876 ch`):** **`0` hits** for all target terms. **CLEARED.**

## 3. Web Searches

1. `"Patrick Bahr" ("strict truncation" OR "Proposition 5.7" OR "complete semilattice") ("term graph" OR "RTA 2011" OR "RTA 2012" OR "thesis")` — no resolution found.
2. `"Modes of Convergence for Term Graph Rewriting" (Bahr OR Ketema OR Endrullis OR Klop OR Severi OR de Vries) 2012..2026` — confirms *RTA 2011* / *LMCS 2012* / *MSCS 2018* lineage only; no solution found.

## 4. Disclosed Residuals

1. **Unread full texts:** **Bahr's 2012 PhD thesis** (*Modular Implementation of Programming Languages and a Partial-Order Approach to Infinitary Rewriting*, Univ. of Copenhagen; no OA URL in `OA`), **Ketema–Simonsen (*Fund. Inf.* 2019, `10.3233/FI-2019-1866`, paywalled survey)**, and `RTA'12` prelim copies (`1306.6224`, `1505.01128`, `2066/122925`, `23822B`, `23823C` — journal VoR `LMCS-14(1:3)2018` scanned clean).
2. **Timeouts / skipped hosts / fuzzy tails:** `arXiv API` timed out (G2 clean); `S2 RTA'11 404` (G2 `LMCS'12 6/6`); `Zenodo` tail (`20/48`); `HAL` (`17/21` inspected); `DBLP` Anubis PoW skipped.
