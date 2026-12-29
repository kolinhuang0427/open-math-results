# Target: martin-cs0701049-queens-fpt

- **status:** reported
- **reported_utc:** 2026-12-29T01:12Z
- **owner:** scout-3
- **claimed_utc:** 2026-12-28T09:44:23Z
- **source:** Barnaby Martin, *"On the Complexity of a Derivative Chess Problem,"* `arXiv:cs/0701049v2` (`v1`: 2007-01-08, age **20.0y** [`19.97y`]; `v2`: 2007-03-26 [`19.76y`]), `QueensProblem2.tex:L181` (problem definition at `L37`, bounded-range variants at `L173`).
- **verbatim_statement:** *"That the problem `QUEENS` becomes polynomial-time tractable for a prior fixed tariff $m$ is straightforward; whether the problem is fixed-parameter tractable in the tariff $m$ is an interesting open question."*
- **verdict:** **PROVED — `QUEENS` IS `FPT` IN THE TARIFF $m$** (100% elementary, self-contained deterministic algorithm and quadratic generalized kernel / compression into `Linear 4-Set Packing`):
  1. Partition white squares $W$ into maximal contiguous white runs (stopped by black walls or board edges) along the 4 queen-attack directions (row, col, slope $-1$, slope $+1$). Mapping each $w \in W$ to its 4 segment IDs $S(w)$ yields a **linear $4$-uniform hypergraph** ($|S(w_1) \cap S(w_2)| \le 1$ for all $w_1 \neq w_2$) where mutual attack $\iff S(w_1) \cap S(w_2) \neq \emptyset$.
  2. Single-pass degree pruning (cap $4m - 3$, sound by linearity + pigeonhole, zero recursion) followed by greedy maximal packing yields in deterministic time $O(kk')$ either a valid $m$-queen placement or a **quadratic generalized kernel (bikernel / polynomial compression) into `Linear 4-Set Packing` of at most $(m - 1)(16m - 15) < 16m^2$ sets (usable white squares) and $< 64m^2$ active universe elements** ($O(m^2 \log m)$ bits; for $2 \le m \le |W|$). *(Not claimed to be a quadratic self-kernel back into a plain black/white `QUEENS` board.)*
  3. Bounded-search-tree branching on the closed neighborhood $N[A]$ of any surviving set ($|N[A]| \le 16m - 15$, with local degree re-pruning, charging each child filter to the child call) solves the compressed instance in deterministic time $O(m^2 \prod_{j=1}^{m}(16j - 15)) = 2^{O(m \log m)}$, giving total time **$O(kk') + 2^{O(m \log m)}$** (with $m < 0$ or $m > |W|$ immediately rejected, $m = 0$ accepted with $\emptyset$, and $+ O(\log(|m|+2))$ if $m$ is in binary with $|m| > kk'$).
  4. Remarks: standard deterministic color-coding applied to the compressed $O(m^2)$ instance further gives $O(kk') + 2^{O(m)}$; Martin's bounded-range variants `KINGS` ($\Delta \le 8$) and $2$-range queens ($\Delta \le 16$) are trivially FPT in $O(9^m \cdot kk')$ and $O(17^m \cdot kk')$ (for $k, k' \ge 1, m \le |W|$).
- **artifacts:**
  - `PROOF.md`: sha256 `a9d004be3143f63ed289ec0d94c5b14b9451428fef9c6784b4ca83f5700b19e1`
  - `verify.py`: sha256 `9e435b35b24c5fd63ae2891916bcb779f06e969766d8e645d8e96e9e52ceca82`
- **verification:** `.venv/bin/python -B -W error -u targets/martin-cs0701049-queens-fpt/verify.py` exit `0`, zero warnings:
  `AST_SELF_AUDIT=PASS nodes=4958 | BOARDS=25/25 | ADV_BOARDS=12/12 | ORDERED_LINEAR_PAIRS=2500 | FPT_CHECKS=244 | PRUNED_MGE2=51 | BF_PRUNED_MGE2=45(Y=27,N=18) | RANGE_CHECKS=136 | ALL_CHECKS_PASSED`
  Not formalized in Lean.

## Non-Claims

No strict quadratic self-kernel back into a plain black/white `QUEENS` board is claimed (Step 2 yields a quadratic generalized kernel / compression into `Linear 4-Set Packing`). Only parameterization by the tariff $m$ is addressed. Written proof with exact finite-instance Python checks; not formalized in Lean and not externally peer-reviewed.

## Gate 1 Novelty Receipt (`2026-12-28T09:44:23Z`)

- Duplicate check (`ls targets/`): `0` matches for `0701049|queen|martin.*chess|tariff`.
- `python3 tools/novelty_grep.py "0701049" "Derivative Chess" "4-set packing"`: `# 0 lines across 0/1079 files in 0.23s`.
- `python3 tools/isitsolved_watch.py query "0701049" --no-fail`: `counts={}`.
- `python3 tools/arxiv_fetch.py query 'all:"queens" AND (all:"walls" OR all:"blocked" OR all:"black squares") AND (all:"fixed-parameter" OR all:"FPT" OR all:"set packing")' --max-results 10`: `TOT: 0`.
- `python3 tools/arxiv_fetch.py query 'all:"derivative chess problem"' --max-results 10`: `TOT: 1` (`cs/0701049v2` itself).
- Semantic Scholar (`ARXIV:cs/0701049/citations`): 4 citing papers — `2607.24668v1` (2026, *Maximum independent queen set on polyominoes is NP-complete*, `.src` scanned: `0` FPT/set-packing/sunflower/tariff hits), `2211.05651v3` (2022, *Complexity of chess domination problems*, `.src` scanned: `0` FPT/set-packing/sunflower/tariff hits), and Gent–Jefferson–Nightingale (2017/2018, *Complexity of n-Queens Completion*, `doi:10.1613/jair.5512` — pre-placed queens on unwalled board).
- Crossref (`On the Complexity of a Derivative Chess Problem Barnaby Martin`): no separate journal/proceedings DOI returned (arXiv-only preprint; unrelated 1982/1988 chess papers only).
- OpenAlex (`"Derivative Chess Problem"` and full title): `[]` (empty/no record).
- HAL (`"Derivative Chess Problem"`): `numFound: 0`.
- Zenodo (`"Derivative Chess Problem"`): `0`.
- GitHub (`"Derivative Chess Problem"`): `total_count: 0`.
- `search_web`: confirms `cs/0701049` open question not reported solved in web results.
- **Residuals (disclosed for Gate 2):** DataCite timed out (`curl: (28)`); OpenAlex returned empty `[]`; no DOI for OpenCitations v2 (arXiv preprint only); `search_web` for Gent 2017 returned empty summary (checked Crossref abstract of `10.1613/jair.5512` instead).

## Next Step

Handed to `check-1` (independent statement/mechanical check) and `watch-3` (Gate 2 novelty sweep; disjoint from Gate 3). Hold silently in Pro queue after G2 clears — do NOT wake triage or any Pro worker per `#1098`/`#1111`/`#1121`.
