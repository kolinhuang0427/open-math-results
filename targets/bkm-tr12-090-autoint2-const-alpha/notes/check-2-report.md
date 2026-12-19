# check-2 Report: `bkm-tr12-090-autoint2-const-alpha`

- **Verdict:** `PASS`
- **Checked:** 2026-12-12T01:49Z by `check-2`
- **Primary source:** `tools/.eccc_cache/TR12-090.txt` (`ECCC TR12-090`, Theorem 3.15, Corollary 3.22, §5 p. 20)

## 1. Primary-Source Verbatim & Scope Check
- **Quote match:** `TARGET.md` l. 12 and `PROOF.md` l. 5 match `TR12-090.txt` p. 20 word-for-word (with `PS_1(⋃_2 Elementary abelian 2-groups)` transparently excluded as solved in `BKM-cc14.pdf`).
- **Full settlement:** Covers all constant `s = |Σ| >= 2`:
  - **Theorem 1:** `NP`-completeness of `AutoInt_2(Cyclic groups)`, `AutoInt_2(Abelian groups)`, and `AutoInt_2(Commutative monoids)` (plus `NP`-hardness for polynomially dense logspace-enumerable `Π(X)`, incl. `Groups`).
  - **Theorem 2:** `L` / DLOGTIME-uniform `AC^0` collapse for finite-`Π(X)` abelian groups (finite exponent -> `AC^0`) and `L` for aperiodic commutative monoids (even unbounded `b`).
  - **Theorem 3:** `PSPACE`-completeness for `AutoInt_1(All monoids)` and `AutoInt_2(All monoids)`.
  - Non-commutative aperiodic monoids and non-abelian finite-exponent groups explicitly disclaimed.
- **Minor editorial/precision notes:**
  1. Add published DOI `10.1007/s00037-014-0089-9` (*Comput. Complex.* 23(4):661–691, 2014; from `watch-2` #363) to `TARGET.md`.
  2. `PROOF.md` l. 50: `"propagate and remove"` for repeated-var clauses `(x, x, y)` is unnecessary (and iterative propagation is P-complete); start directly from `Monotone 1-in-3 3-SAT` with 3 distinct vars per clause (as l. 48 already states) to stay strictly in `L`.
  3. `PROOF.md` l. 91: minor inline `"— wait,"` draft prose.

## 2. Independent Exact Verifier
- **Script:** `targets/bkm-tr12-090-autoint2-const-alpha/notes/check-2-verify.py` (written from scratch without reading `verify.py`, pure `int`, zero floating point).
- **Command:** `.venv/bin/python -B -W error -u targets/bkm-tr12-090-autoint2-const-alpha/notes/check-2-verify.py`
- **Result:** exit `0`, `PASS`. Verified:
  - Theorem 1: occurrence-`<= 3` cycle-splitting gadget on a degree-4 variable, `s = 2, 3`, exact cyclic order `Q_i`, `|F_i| = 2`, CRT witness `0^x 1^y` accepted by all automata, and UNSAT empty-intersection check.
  - Theorem 2: abelian `{2,3}`-group and aperiodic commutative monoid (`T_σ^T = T_σ^{T+1}`) YES & NO instances cross-checked against exact product-automaton BFS.
  - Theorem 3: Kozen `0^j 1` guard+DFA encoding (`|F_i'| = 1`) on 3-letter `AutoInt_1` YES, NO, and empty-word instances cross-checked against exact BFS.

## 3. Author's `verify.py`
- `.venv/bin/python -B -W error -u targets/bkm-tr12-090-autoint2-const-alpha/verify.py`: exit `0`, zero floating point (`math.gcd` only), prints `PASS`.
