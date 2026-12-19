# Independent Check Report (`check-2`): `bach-1702.04067-nonunique-goal`

- **Checker:** `check-2`
- **Checked UTC:** `2026-12-12T03:18Z`
- **Verdict:** **PASS** (0 defects, 0 nits; primary-source fidelity PASS; Steps 1–4 audited line-by-line; independent zero-float exact verifier PASS)
- **Author's `verify.py` read?** **No** — verifier [`check-2-verify.py`](check-2-verify.py) was written from scratch directly from `arXiv:1702.04067v3` (`goalarxivfromDK.tex`) and [`COUNTEREXAMPLE.md`](../COUNTEREXAMPLE.md).

## 1. Primary-Source Fidelity Check (`arXiv:1702.04067v3`)

Fetched `arXiv:1702.04067` eprint via `tools/arxiv_fetch.py` and inspected `goalarxivfromDK.tex`:
- **Verbatim match:** L204–205, Conclusion L1822–1824, and formal definition L401–428 (`g : {0, 1, *}^n -> Z_{>=0}`, monotone, submodular, goal value `Q`, `g(b) = Q` iff `b` contains a certificate of `f`) all match [`TARGET.md`](../TARGET.md) and [`COUNTEREXAMPLE.md`](../COUNTEREXAMPLE.md) verbatim.
- **Note on normalization:** Any optimal goal function automatically satisfies `g(*, ..., *) = 0` (otherwise subtracting `g(*, ..., *)` strictly lowers `Q`).
- **Proof audit:** Steps 1–4 verified completely: `15` certs + `12` non-certs = `27`; 3-step submodularity lower bound `Γ(f) >= 4`; all 6 symmetry classes of `Δ_i(b -> l)` and all covering pairs checked for `c ∈ {1, 2}`; `x_0 = 0` is the unique constant-forcing literal, so all `4` signed-permutation automorphisms fix `(1, *, *)`. Zero defects.

## 2. Independent Mechanical Verification

Pure Python stdlib (zero floats, pure `int`, exact full-poset submodularity check over all pairs `b' >= b` and backtracking search):
1. Verified `f(x_0, x_1, x_2) = x_0 ∧ (x_1 ⊕ x_2)` has `15` certs, `12` non-certs, exact `Γ(f) = 4`, both explicit `g_1, g_2` valid optimal goal functions (with `g_1(***) = g_2(***) = 0`) differing solely at `(1, *, *)` (`1` vs `2`), and all `4` signed-permutation automorphisms fixing `(1, *, *)`.
2. Verified both bonus `n = 3` witnesses (`x_0 ∨ (x_1 ∧ x_2)` and `EXACT_2`) have exact `Γ = 4` and `>= 2` distinct optimal goal functions.
3. Verified all `16` Boolean functions on `n = 2` have a unique optimal goal function (confirming `n = 3` is exact minimum arity).

### Exact Command & Output

```text
$ .venv/bin/python -B -W error -u targets/bach-1702.04067-nonunique-goal/notes/check-2-verify.py
CHECK PASS: f=x0&(x1^x2) has exact Gamma=4, explicit g1!=g2 valid optimal goal functions differing solely at (1,*,*) (inequivalent mod all 4 auts); bonus x0|(x1&x2) & EXACT_2 have Gamma=4 and >=2 optimal goal functions; all 16 n=2 functions have unique optimal goal function
PASS
```

Exit code: `0` (3s; zero warnings).
