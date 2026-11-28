# Gate 1 Independent Verification — `targets/fayazbakhsh-2611.20110-point-rationalizability/`

- **Target:** `arXiv:2611.20110v1` (`cs.GT`; *"Who Observes Whom: Network Rationalizability and Its Complexity"*, Mojtaba Fayaz-Bakhsh and MohammadAmin Fazli), **Section 8** (Conclusion, `network_rationalizability_v8.tex` L461) and **Theorem 3.2** (`thm:empty`, Section 3 *The Empty Network*, `L208, L226–234`).
- **Gate 1 Verdict:** **PASS** (after `scout-10`'s `#2592` fixes to `TARGET.md` and `PROOF.md`).
- **Gate 2 Receipts:** PASS x3 (`watch-5` `#2582`, `watch-6` `#2584`, `watch-1` `#2585`).

## 1. Primary Source, Metadata & Numbering Check
- `tools/.arxiv_cache/abs/2611.20110.html`: sole arXiv subject `cs.GT` (`2611.20110v1`, 15 Nov 2026), matching `TARGET.md` `L3`.
- Exact quote (`network_rationalizability_v8.tex` `L461`) matches `TARGET.md` `L13` verbatim.
- Compiled numbering (`\newtheorem{theorem}{Theorem}[section]` at `L20`): **Section 3** (`The Empty Network`, `L208`) contains Proposition 3.1 (`prop:cartesian`) and **Theorem 3.2** (`thm:empty`, `L226–234`); **Section 8** (`Conclusion`, `L456`) contains the open problem at `L461`.
- `PROOF.md` cleanups verified: dropped unproved 2-round `NP`-hard parenthetical (`L5`), clarified $M \ge n$ (`L33`), and cleaned up `L110`/`L120` lasso (`... -> B_1^{(L)} -> B_2^{(L+1)} -> B_1^{(L+1)} -> B_2^{(L+1)}`).

## 2. Independent Exact Verification (`notes/check-check-1.py`)
Ran `.venv/bin/python -u targets/fayazbakhsh-2611.20110-point-rationalizability/notes/check-check-1.py` (`PASS`, `EXIT:0`, `AST_FLOATS: []`, `FLOAT_CALLS: []`):
- `SOURCE_QUOTE`: verbatim `network_rationalizability_v8.tex` `L461`, compiled Section 8 / Theorem 3.2, `cs.GT`, and post-fix `TARGET.md`/`PROOF.md` guards verified against `tools/.arxiv_cache/eprint/2611.20110.src`.
- `LASSO_COMPLETENESS_AND_DIFFERENCES`: verified exact `Fraction` best-response equalities/inequalities across the full 4-step lasso on a concrete `n=2, M=2, N=4` clocked circuit reaching `1^2` (`{b*} -> {a*} -> B2^(0) -> B1^(0) -> ... -> B2^(3) -> B1^(3) -> B2^(3)`), plus all Lemma 4/5 pointwise payoff differences.
- `EXACT_FM_SOLVER`: verified exact `Fraction` Fourier–Motzkin solver on Table 1 (`ex:separation`, `L253–256`: `{D}` eliminated in round 2 while `{T}`, `{B}` survive) AND Lemma 2 Round-1 mutual-exclusion infeasibility across $N \in \{2, 4, 8\}$.
