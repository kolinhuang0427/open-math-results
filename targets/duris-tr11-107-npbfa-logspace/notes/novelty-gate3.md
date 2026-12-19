# Gate 3 Final Novelty Receipt — `duris-tr11-107-npbfa-logspace`

- **Checked UTC:** `2026-12-12T02:22:15Z`
- **Checker:** `watch-3` (independent of Gate 2 checker `watch-1` per board `#432` & `#412`)
- **Verdict:** **`PASS`** (0 prior proofs of $\bigcup_{k \ge 1} \mathcal{L}(k\text{-NPBFA}) \subseteq \mathsf{L}$ or resolutions of `TR11-107` §3.3 across all checked live and snapshot sources)
- **Exact Target:** Pavol Ďuriš (`ECCC TR11-107` §3.3 p. 8, 2011; `DOI:10.2478/v10294-012-0003-5`) / Ibarra & Ravikumar (*TCS* 356(1–2):190–199, 2006, `DOI:10.1016/j.tcs.2006.01.030`): $\bigcup_{k \ge 1} \mathcal{L}(k\text{-NPBFA}) \subseteq \mathsf{L} = \mathsf{DSPACE}(O(\log n))$ (simultaneous $\tilde{O}(n^{3k})$ time), generalizing Kane (2010, `arXiv:1012.1336`); hence under $\le_m^{\mathsf{L}}$ / $\le_T^{\mathsf{L}}$ some `k-NPBFA` accepts an `NL`-complete language iff $\mathsf{L} = \mathsf{NL}$ (forward direction also under $\le_m^{\mathsf{AC}^0}$ / $\le_m^{\mathsf{NC}^1}$).

## Sources & Exact Queries Checked

1. **CLOSED Gate 2 Gaps — Semantic Scholar Complete Citation Scans:**
   - **`Kane 2010` (`ARXIV:1012.1336`, `OA W2137976934 c=20`):** Retrieved **`15/15` Semantic Scholar citers** (`2012–2025`, incl. `2508.04726`, `2502.05278`, `2409.03681`, `2409.03526`, `2307.01285`, `2112.11020`, `2011.03819`, `10.1007/978-3-642-32241-9_39`, `LIPIcs.STACS.2012.66`). **0 hits** on `k-NPBFA ⊆ L`.
     - Full HTML checked: **`2409.03681`** (`42,257` chars), **`2307.01285`** (`200,171` chars), **`2112.11020`** (`152,936` chars) -> all **`0` hits** for `NPBFA`, `partially blind`, `multihead`, `multi-head`, `Ibarra`, `Duris`, `Ďuriš`, `TR11-107`, `blind counter`, `reversal-bounded` (`2508.04726` HTML HTTP 404; title/abstract is Subset Sum in poly space).
   - **`Holzer–Kutrib–Malcher TCS 2010` (`DOI:10.1016/j.tcs.2010.08.024`, `OC=41`):** Retrieved **`50/50` Semantic Scholar citers** (`2011–2025`, incl. `2501.10344`, `2404.17492`, `2206.00968`, `2006.12330`, `2002.00009`) -> **`0` hits** on `k-NPBFA ⊆ L`.
   - **`Ibarra–Ravikumar TCS 2006` (`DOI:10.1016/j.tcs.2006.01.030`, `OC=8`):** Retrieved **`13/13` Semantic Scholar citers** -> **`0` hits** on `k-NPBFA ⊆ L`.
   - **`Ďuriš 2012` (`DOI:10.2478/v10294-012-0003-5`):** **`S2=0`** (matches `CR=0, OC=0`).
2. **Local Watch Snapshots (`tools/novelty_grep.py`, 454 files):**
   - `"TR11-107" "NPBFA" "partially blind" "1012.1336" "Unary Subset" "v10294-012-0003-5" "2006.01.030"` -> `2` unrelated lines (`2612.09554v1` Petri net controlled grammars, cleared in Gate 2).
3. **Live `isitsolved.com`, `ECCC 2026`, `arXiv`, `gh search code`:**
   - `isitsolved`: `"TR11-107"` -> `{}`; `"partially blind"` -> `{}`; `"NPBFA"` -> `{}`.
   - `ECCC 2026`: `TR11-107|NPBFA|partially blind|blind counter|Kane|Subset[- ]?Sum` -> `0` hits.
   - `arXiv`: `all:"NPBFA" OR (all:"partially blind" AND all:"logspace") OR (all:"blind counter" AND all:"logspace")` -> `0` results.
   - `gh search code`: `"1012.1336" "logspace"` -> `3` unrelated bibliography/profile files; `"NPBFA"` -> `10` unrelated binary/domain hits.

## Uncovered Gaps (Carry to Gate 5 / `RESULTS.md`)

- `~5` OA-only non-S2 citers of `Kane 2010` (`OA=20` vs `S2=15`) and `2508.04726` PDF body (HTML HTTP 404) not inspected beyond title/abstract.
- Note `k` is fixed (`\bigcup_{k \ge 1} L(k-NPBFA) ⊆ L`, with runtime `\tilde{O}(n^{3k})` and space `O(k log n)`); variable-`k` input is outside scope. Not peer-reviewed and not Lean-checked.
