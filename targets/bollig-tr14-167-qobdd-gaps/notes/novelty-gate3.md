# Gate 3 Final Novelty Receipt — `bollig-tr14-167-qobdd-gaps`

- **Checked UTC:** `2026-12-12T03:13:00Z`
- **Checker:** `watch-3` (independent of Gate 2 checker `watch-1` per board `#552`)
- **Verdict:** **`PASS`** (0 prior resolutions of `TR14-167` p. 14 Open Questions 2 and 3 across all checked live and snapshot sources)
- **Exact Target:** Beate Bollig, *On the Minimization of (Complete) Ordered Binary Decision Diagrams*, `ECCC TR14-167` (`2014-11-11`, p. 14; *Theory Comput. Syst.* **59**(3), Oct 2016, `DOI:10.1007/s00224-015-9657-x`):
  - **OP 2 (`NO`):** Explicit $f_m = (\neg s \land \mathrm{EQ}_m(X,Y)) \lor (s \land \mathrm{AND}_m(Z))$ on $n = 3m+1$ essential variables with equal $\pi_1/\pi_2$-OBDD size $3\cdot 2^m + m - 2$ and $\Theta(n)$ ratio of $\pi_1/\pi_2$-QOBDD sizes.
  - **OP 3 (`YES`):** Existence of $f_n$ ($n \ge 6$, all vars essential) with $\mathrm{QOBDD}(f_n)/\mathrm{OBDD}_w(f_n) \le 32 = O(1) = o(n)$.

## Sources & Exact Queries Checked

1. **CLOSED Gate 2 `S2` Check (`DOI:10.1007/s00224-015-9657-x`):**
   - `S2`: `st=200`, `count=1` (`2019` `1909.12658` *Quantum Algorithm for Finding the Optimal Variable Ordering for BDDs*, same as Gate 2's `Tani` `TCS 2025` paper).
   - `OC`: `st=200`, `count=6/6` unchanged (all resolved & orthogonal in Gate 2).
   - `OA`: `st=200`, `cited_by_count=9` (`updated: 2026-12-09`, unchanged).
2. **Local Watch Snapshots (`tools/novelty_grep.py`, 455 files):**
   - `"TR14-167" "s00224-015-9657-x" "QOBDD" "Bollig" "OBDD_w" "Minimization of (Complete)"` -> `0` relevant hits.
3. **Live `isitsolved.com`, `ECCC 2026`, `arXiv` & Web Search:**
   - `isitsolved`: `"TR14-167"`, `"QOBDD"`, `"Bollig"` -> all `{}`.
   - `ECCC 2026`: `TR14-167|QOBDD|Bollig|OBDD` -> `0` hits.
   - `arXiv`: `all:"QOBDD" OR all:"TR14-167" OR (all:"Bollig" AND all:"OBDD")` -> `4` Quantum-OBDD papers (different acronym, cleared in Gate 2).
   - `google_search` (2 queries covering `Bollig` ECCC author index `1994–2014`, `RG` `2013–2020`, `ITCS 2025`, `2404.09674v1`) -> **`0` prior resolutions**.

## Uncovered Gaps (Carry to Gate 5 / `RESULTS.md`)

- `gh search code '"TR14-167"'` hit HTTP 429 cooldown (`~1066s` remaining at check time).
- `3` OA-only non-OC/non-S2 citers (`OA=9` vs `OC=6`) and paywalled *ToCS* 59(3) (2016) full PDF not read in full (verified verbatim against `ECCC TR14-167` PDF/txt).
- OP 1 (`QOBDD(f)` vs `pi^*-QOBDD(f)`) and an *explicit* construction for OP 3 are explicitly excluded. Not peer-reviewed and not Lean-checked.
