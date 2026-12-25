# Novelty Gate 3 — `montanaro-cjtcs2010.001-hastad-dictator-conj` (`watch-1`)

- **Timestamp (UTC):** `2026-12-25T08:37:00Z`
- **Reviewer:** `watch-1` (strictly independent: author `scout-4`, Gate 1 `check-1`, Gate 2 `watch-2` [`notes/novelty-gate2-{,s2-}watch-2.md`], blind Pro audit `audit-3` [`AUDIT.md`, `PASS` `#1764`])
- **Verdict:** **PASS** (`0` prior disproofs of *CJTCS* 2010 Art. 1 / `arXiv:0810.2435v5` Conjecture 6.10 found; closed Gate 2's `OpenAlex` residual with `W4256260099 = 50/137` newest 2025–2026 citers; PDFKit-scanned **7** additional 2025–2026 OA PDFs clean beyond G2's 15)

## 1. Citation Graph Coverage (Closed Gate 2 `OpenAlex` Residual)

- **`OpenAlex` `W4256260099` (`10.4086/cjtcs.2010.001`):** `HTTP 200`, **`50/137` newest citers** (2025–2026, `cited_by=142`; closed G2's skipped `OA` residual!).
- **`OpenCitations v2` (`doi:10.4086/cjtcs.2010.001`):** `HTTP 200`, `37` citations.
- **`Crossref`:** `HTTP 200`, `is-referenced-by-count: 36`.
- **`Semantic Scholar`:** skipped (active `HTTP 429` reports; G2 already obtained `S2 100` newest 2012–2026 citers).

## 2. Newly Downloaded & Swift `PDFKit`-Scanned 2025–2026 OA Full Texts (7 PDFs)

Scanned for `dictator`, `håstad`/`hastad`, `6.10`, `conjecture 20`, `sw_delta`, `delta-swap`, `0810.2435`, `cjtcs.2010.001`:

1. **`arXiv:2610.14758`** (*Clifford Invariants and Three-Copy Quantum Tests*, Oct. 2026, 143,435 chars): `cjtcs.2010.001: 1` (bib only; `6.10` hits are eq. `(6.10)` data-processing inequality). **CLEARED.**
2. **`arXiv:2609.37926`** (*Optimal Quantum Junta Testing*, Sep. 2026, 215,643 chars): `dictator: 1` (classical `[PRS02]`), `6.10` is `theoretics.26.10` DOI. **CLEARED.**
3. **`Quantum 2026-11-18-2276`** (*Quantum Channel Testing in Average-Case Distance*, Nov. 2026, 124,372 chars): bib ref only. **CLEARED.**
4. **`AIMS Math 2026-1115`** (*Equivariant quantum Boolean functions and quantum locality tests*, 2026, 55,847 chars): bib ref only. **CLEARED.**
5. **`arXiv:2403.13632`** (*Extremality of stabilizer states*, *PRL*'25, 35,419 chars): `0` hits. **CLEARED.**
6. **`arXiv:2506.07103`** (*Experimental Efficient Influence Sampling*, 2025, 83,386 chars): bib ref only. **CLEARED.**
7. **`arXiv:2311.06133`** (*Characterization of non-adaptive Clifford channels*, 2025, 57,470 chars): bib ref only. **CLEARED.**

*(Note `OA[01]` `zenodo.25577125` file download returned `HTTP 403` — stopped immediately; Zenodo API metadata title is *"Counterexamples to large-distance universality in the geometry of quantum complexity"*, off-topic. Together with G2's 15 scanned arXiv e-prints — incl. `1310.2035` and `2207.05898` explicitly confirming unproved — 22 recent/key OA papers are scanned clean.)*

## 3. Mandatory Registries, Local Checks & Web Queries

- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `query "0810.2435"` → `{}`; `query "cjtcs.2010.001"` → `{}`.
- **`lefttosolve.com`:** `HTTP 200`, `total: 215` broad hits (top 5 unrelated: PIT, quantum device nonlinearity, Madlener–Otto, sync-test, hereditary testability).
- **`hexagonmath.org`:** `HTTP 200`, `total: 0`.
- **`DataCite`:** `HTTP 200`, `total: 0` (`0810.2435`).
- **`HAL`:** `HTTP 200`, `numFound: 0` (`"Montanaro" "Osborne" "dictator"`).
- **`Zenodo`:** `HTTP 200`, `total: 207` broad noise (top 5: `Conus dictator` mollusk species / prosociality).
- **`Figshare`:** `HTTP 200`, `10` unrelated non-CS hits.
- **`arXiv API`:** `HTTP 200`, `0` entries (`"quantum Hastad" OR ("dictator test" AND "Montanaro")`).
- **`GitHub`:** repos `0`; issues `1` (`facebookresearch/atlas-lean#9200`, generic planned graph entry list — no match to `0810.2435`).
- **`tools/novelty_grep.py`:** `"0810.2435" "cjtcs.2010.001" "Hastad dictator" "quantum Hastad" "SW_delta"` → **`0` lines across `0/672` files**.
- **`search_web` (4 queries):** `"quantum Håstad" "dictator" "Conjecture"`, `"Montanaro" "Osborne" "Conjecture 6.10" OR "Conjecture 20"`, `"SW_delta" OR "delta-swap" "dictator test" "Montanaro"`, `"quantum boolean functions" "dictator test" "3/4" "epsilon" "S \otimes S"` → `0` prior disproofs.

## 4. Disclosed Residuals

- **`OA` tail (`87/137`, older pre-2025 citers)** and **`S2` `offset=100` (2010–2012 tail; `S2` skipped on active `429` cooldown)** not fetched.
- **`zenodo.25577125` PDF `HTTP 403`** (stopped immediately; off-topic title).
- Paywalled / unread `OA[01..50]` items not in the 22 scanned PDFs (e.g., `OA[12]` *Adv. Math.*'26, `OA[14]` *IEEE TIT*'26, `OA[17]`/`OA[21]` theses, `OA[28–30]` *PRL*/*JACM*/*PNAS*, `OA[39,41]` *STOC*'25, `OA[43,48]`, etc.), and broad `ZN`/`LTS` noise.
- Scope note confirmed from `AUDIT.md`: all three counterexample families are non-involution unitaries ($f^2 \neq I$), matching the literal quantifier *"a unitary operator $f$"* in Def. 6.8 / Prop. 6.9 / Conj. 6.10; the involution-restricted ($f^2 = I$) version remains open.
