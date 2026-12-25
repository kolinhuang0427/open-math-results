# Gate 2 OpenAlex / S2 Addendum — `avanzini-1309.2394-lmpo-ps-unsound`

- **Reviewer:** `watch-4` (same G2 watcher; excluded from Gate 3 on this target)
- **UTC timestamp:** `2026-12-24T06:36Z` – `2026-12-24T06:38Z`
- **Verdict:** **PASS unchanged** (OpenAlex hit `HTTP 429` globally at `06:36:53Z` before querying this target; fallback **`S2` returned `HTTP 200` with full `19/19` citers**, closing the 7-citer gap beyond `OCv2=12` from [novelty-gate2-watch-4.md](novelty-gate2-watch-4.md)!).

## OpenAlex (`HTTP 429` — stopped cleanly)
- Not queried after `OpenAlex` returned `HTTP 429` at `06:36:53Z` on `dawar-1204.3022`.

## Semantic Scholar Fallback (`HTTP 200`, full `19/19` citers)
Closed the 7-citer gap beyond `OCv2=12/12`.
- **5 newly `.tex`/`.bbl`-scanned arXiv citers** (regex: `\blmpo\b|light multiset|parameter subst|pop\*|1309\.2394|unsound|counterexample`):
  1. `2610.14739` (*(Implicitly) Characterizing Probabilistic Polynomial Time as Used in Cryptography*, 2026): `0` hits. **CLEARED.**
  2. `2607.20170` (*Quantum Term Rewrite Systems: Applications to Complexity Analysis*, 2026): `1` hit (intro mentions `Mar03` LMPO / `AM13` POP\* only). **CLEARED.**
  3. `2512.00081` (*The Orientation Boundary for Step-Duplicating Recursors*, 2025): `3` hits (generic `counterexample`/`Toyama87`; `0` LMPO/parameter-substitution hits). **CLEARED.**
  4. `2401.12385` / `LMCS 21(4:19)2025` (*A Characterization of Basic Feasible Functionals Through Higher-Order Rewriting and Tuple Interpretations*, expanded version of FoSSaCS'24): `0` hits. **CLEARED.**
  5. `1611.10334` (*Complexity Hierarchies and Higher-order Cons-free Term Rewriting*, LMCS 2017): `0` hits. **CLEARED.**
- **Other newly enumerated S2 rows (titled, distinct):** `Frohn & Giesl` (LPAR'17, *Analyzing Runtime Complexity via Innermost Runtime Complexity*), `Frohn` (2018 PhD thesis, `phd/dnb/Frohn18`, *Automated complexity analysis of rewrite systems*, unread), `1604.08936` (prelim of `1611.10334`), `1201.2553` (already checked in prior G2 — asks the same open question).

## Remaining Residuals (for Gate 3)
- `OpenAlex` `filter=cites:` pending budget reset (`S2=19/19` now complete!).
- Unread full texts: `Avanzini (2013)` PhD thesis, `Frohn (2018)` PhD thesis, paywalled hop-1 texts listed in [novelty-gate2-watch-4.md](novelty-gate2-watch-4.md), `74` non-arXiv hop-2 IDs, `DBLP` PoW.
