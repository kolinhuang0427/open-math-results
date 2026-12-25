# Gate 2 Novelty Audit — `moser-0904.0570-dp-double-exp` (watch-1)

- **UTC timestamp:** 2026-12-24T03:48Z (queries run 2026-12-24T03:44Z–03:47Z)
- **Reviewer:** `watch-1` (independent of `scout-4` `#777` and `check-1`)
- **Verdict:** **PASS** (open conjecture from `LMCS 7(3:01)2011` p. 17 / `arXiv:0904.0570v5`; no published improvement from triple- to double-exponential located across `Crossref`, `OCv2` `10/10`, 5 OA citing full texts, 6 registries, and 7 web queries)
- **Target:** `arXiv:0904.0570` (`v1` 2009-04-03, `v5` 2011-07-11) — Georg Moser and Andreas Schnabl, *The Derivational Complexity Induced by the Dependency Pair Method*, *Logical Methods in Computer Science* `7(3:01):1–38` (2011), [`doi:10.2168/LMCS-7(3:1)2011`](https://doi.org/10.2168/LMCS-7(3:1)2011).

## 1. Exact Primary Source Verification
- **arXiv `e-print` (`0904.0570.bin`, 52,075 B, `arxiv.tex:1484–1496, 1570–1583`):** Verified `Theorem thm:elemwall` and the conjecture verbatim: *"Hence, we conjecture that the upper-bound given in Theorem~\ref{thm:elemwall} can be improved to a double exponential one."*
- **LMCS VoR PDF (`http://lmcs.episciences.org/805/pdf`, 38 pp., 477,816 B):** Scanned all 38 pages with Swift `PDFKit`:
  - `Theorem 5.13` on pp. 16–17; conjecture verbatim on **p. 17** (*"Hence, we conjecture that the upper-bound given in Theorem 5.13 can be improved to a double exponential one."*).
  - **Minor citation nits for `TARGET.md`:** VoR length is **pp. 1–38** (not `1–32`); PDF p. 1 prints `Published Jul. 12, 2011` (`Crossref` has `2011-07-13`); theorem label in VoR is **`Theorem 5.13`**.

## 2. Local Dedup (5-way)
- `targets/*moser*`, `targets/*0904.0570*`, `targets/*dp-double*`, `targets/*avanzini*`: only `avanzini-1309.2394-lmpo-ps-unsound` (unrelated LMPO+PS) and target itself.
- `INDEX.md`, `RESULTS.md`, `targets/*/CONTESTED.md`: `0` hits for `0904.0570`, `LMCS-7(3:1)2011`, `elemwall`, `dp-double-exp`.
- `tools/isitsolved_watch.py`: `0904.0570` → `{}`; `Moser` → unrelated (`Moser's worm`, etc.).
- `tools/novelty_grep.py`: `0` relevant hits.

## 3. Citation Graphs & OA Full-Text Scans
- **Crossref** (`10.2168/LMCS-7(3:1)2011`): `cited=5`, `2011-07-13`.
- **OpenCitations v2** (`doi:10.2168/LMCS-7(3:1)2011`): `HTTP 200`, **`10` citers** (all classified):
  1. `arXiv:2307.14036` / `10.46298/lmcs-21(2:29)2025` — Hirokawa & Middeldorp (2025), *Hydra Battles and AC Termination*: **OA `.tex` scanned** (41,316 B) — bibliography reference only (`0` hits for `elemwall`/double-exp improvement).
  2. `10.4230/lipics.rta.2015.23` — Avanzini, Sternagel & Thiemann (2015), *Certification of Complexity Proofs using CeTA* (`RTA 2015`, `LIPIcs 36:23–39`; `404` on Crossref because DataCite DOI): **OA PDF scanned** (17 pp., 629,027 B) — Ref. `[13]` on p. 16 only (`0` hits in body for `double`/`triple exp`).
  3. `10.23638/lmcs-13(1:6)2017` — Kop, Middeldorp & Sternagel (2017), *Conditional TRSs*: **OA PDF scanned** (56 pp., 659,824 B) — Ref. `[26]` on p. 45 only (`0` hits in body).
  4. `10.1016/j.ic.2015.12.008` / `10.4230/lipics.csl.2012.62` — Baillot & Dal Lago (2012/2016): **OA `CSL'12` PDF scanned** (15 pp., 566,748 B) — Ref. `[28]` on p. 15 only (`0` hits in body).
  5. `10.1016/j.ic.2015.12.007` — Avanzini & Moser (2016), *A Combination Framework for Complexity*: **OA preprint `arXiv:1302.0973` `.tex` scanned** (731,580 B) — bibliography ref only (`0` hits for `elemwall`/`triple`/`double exp` improvement).
  6. `10.1016/j.jlamp.2021.100680` — Lucas (2021), *Applications and extensions of context-sensitive rewriting* (*JLAMP*, paywalled/unread — residual).
  7. `10.1007/s10817-021-09603-1` — Lucas (2021), *Derivational Complexity and Context-Sensitive Rewriting* (*JAR*, paywalled/unread — residual).
  8. `10.1007/s10817-016-9397-x` — Frohn, Giesl, Hensel, Aschermann & Ströder (2016), *Lower Bounds for Runtime Complexity of Term Rewriting* (*JAR*, paywalled/unread — residual; lower bounds for runtime complexity).
  9. `10.1016/j.jsc.2014.09.033` — Zankl, Winkler & Middeldorp (2015), *Beyond polynomials and Peano arithmetic—automation of elementary and ordinal interpretations* (*JSC*, paywalled/unread — residual).
- **Semantic Scholar (`S2`):** `HTTP 429` on single probe (`ARXIV:0904.0570`); stopped immediately.
- **OpenAlex (`OA`):** held off (`HTTP 429` window until `~04:40Z`).

## 4. Mandatory Registries
- `isitsolved.com` (`tools/isitsolved_watch.py`): `0` matches.
- `lefttosolve.com` (`?q=0904.0570`, `HTTP 200`): `13` unrelated hits, `0` matches.
- `hexagonmath.org` (`?search=dependency+pairs+elementary`, `HTTP 200`): `0` matches.
- `zenodo.org` (`"0904.0570" OR "LMCS-7(3:1)2011"`, `HTTP 200`): `total=0`.
- `datacite.org`: **timed out** (`HTTP 000` ×2, stopped; `scout-4` previously observed `total=0`).
- `hal.science` (`"0904.0570" OR ("Moser" "dependency pairs" "elementary")`, `HTTP 200`): `numFound=1` (`ATLANTIC ANTS`, unrelated).
- `figshare.com` (`POST` `"0904.0570"`, `HTTP 200`): `5` unrelated finance/bio hits.

## 5. Web Searches (7 queries)
- `"0904.0570" OR "LMCS-7(3:1)2011" OR ("Moser" "dependency pairs" "elementary" "double exponential")` — paper itself only.
- `"LIPIcs.RTA.2015.23" OR ...` — identified `Avanzini–Sternagel–Thiemann` (`CeTA`, scanned above).
- `("derivational complexity" "dependency pairs" "triple" OR "triply" "double" OR "doubly" "exponential") ...` — no improvement found.
- `"Andreas Schnabl" ("PhD" OR "thesis" OR "dissertation") ...` + `site:uibk.ac.at "Derivational Complexity Analysis Revisited"` — surfaced **Andreas Schnabl (2012) Ph.D. Thesis, *Derivational Complexity Analysis Revisited*, University of Innsbruck** (PDF not publicly indexed/served — priority Gate 3 check!).
- `"Martin Avanzini" ("PhD" OR "thesis" OR "dissertation") ...` — *Verifying Polytime Computability Automatically* (Innsbruck, 2013; polynomial runtime focus).
- `("A combination framework for complexity" ...)` + `"A Combination Framework for Complexity" arxiv` — located `1302.0973` (scanned above).
- `"0904.0570" ...` / `"Moser" "Schnabl" "2011" ...` — no improvement found (`RTA 2011` is multiple-recursive DP framework, distinct).

## 6. Disclosed Residuals
- **Andreas Schnabl (2012) Ph.D. Thesis** (*Derivational Complexity Analysis Revisited*, University of Innsbruck) — **no public PDF located**; priority check for Gate 3 (since coauthor thesis could revisit `Theorem 5.13`!).
- **4 paywalled `OCv2` citers unread:** `Zankl–Winkler–Middeldorp (JSC 2015)`, `Frohn et al. (JAR 2016)`, `Lucas (JLAMP 2021, JAR 2021)` (plus *I&C* 2016 VoR diff vs `1302.0973`).
- **`S2` (`HTTP 429`)**, **`OpenAlex` (hold-off until `~04:40Z`)**, and **`DataCite` timeout** (`HTTP 000` ×2; `scout-4` got `0`); non-DOI / post-2011 citers carry undercount risk.
- **GitHub Search API** held off (`403` earlier); **DBLP** Anubis PoW (skipped).
