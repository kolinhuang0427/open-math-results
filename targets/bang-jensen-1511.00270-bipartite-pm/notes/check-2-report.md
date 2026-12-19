# Independent Check Report (`check-2`): `bang-jensen-1511.00270-bipartite-pm`

- **Checker:** `check-2`
- **Checked UTC:** `2026-12-12T04:58Z`
- **Verdict:** **PASS** (0 defects, 0 nits; primary-source fidelity PASS on `arXiv:1511.00270v1`; Theorem 1 audited line-by-line; independent zero-float exact verifier PASS)
- **Author's `verify.py` read?** **No** — verifier [`check-2-verify.py`](check-2-verify.py) was written from scratch directly from `arXiv:1511.00270v1` (`problemcollection.tex`) and [`PROOF.md`](../PROOF.md).

## 1. Primary-Source Fidelity Check (`arXiv:1511.00270v1`)

Fetched `arXiv:1511.00270` eprint via `tools/arxiv_fetch.py` and inspected `problemcollection.tex` §2.3 L138–155:
- **Verbatim match:** Question at L146–148 matches [`TARGET.md`](../TARGET.md) and [`PROOF.md`](../PROOF.md) verbatim.
- **Proof audit:** Every step verified sound with zero defects: `NP` membership; `3-SAT <=_L CR-2PM` variable gadgets (`k_x = max(a_x, b_x, 2)`, positive/negative ports preserving bipartition and `M^+_x ⊔ M^-_x = E(C(x))`), clause gadgets (`c_{j,U} c_{j,V} ∈ E_1`, `c_{j,U} y_{j,r}, c_{j,V} z_{j,r} ∈ E_2`), simplicity, balance, degree bounds (`Δ <= 4`, `Δ_1 <= 2`, `Δ_2 <= 3`), completeness (vertex-disjoint fired middle edges), and 4-step soundness at degree-2 cycle neighbor `w`. (Also double-checked duplicate literals in a clause and unused variables: handled seamlessly.)

## 2. Independent Mechanical Verification

Pure Python stdlib (zero floats): implemented the reduction `Φ ↦ B_Φ` and Hopcroft–Karp exact bipartite PM checker from scratch; tested `32` instances (`7` crafted incl. 1-var SAT/UNSAT, duplicate-variable clauses, unused variable, 3-var 7/8-clause SAT/UNSAT + `25` random 3-SAT instances `n = 3..4, m = 3..10`), verifying simplicity, bipartiteness, balance, degree bounds, `B[E_1]` cycle/`K_2` decomposition, explicit witness `(M_1, M_2)` construction on all `27` SAT instances, and exact `2^n` `M_1`-enumeration against `3-SAT` truth on all `32` instances.

### Exact Command & Output

```text
$ .venv/bin/python -B -W error -u targets/bang-jensen-1511.00270-bipartite-pm/notes/check-2-verify.py
CHECK PASS: 3-SAT -> CR-2PM verified on 32 instances (sat=27, unsat=5; simple, balanced, d<=4, d1<=2, d2<=3, constructive witnesses & exact M1 enumeration)
PASS
```

Exit code: `0` (1.5s; zero warnings).
