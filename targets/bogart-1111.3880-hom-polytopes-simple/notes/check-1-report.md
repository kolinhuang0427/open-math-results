# `check-1` Report: `bogart-1111.3880-hom-polytopes-simple`

**Verdict: `PASS`**

- **Target:** Tristram Bogart, Mark Contois, and Joseph Gubeladze, *"Hom-polytopes"*, `arXiv:1111.3880v3` (v1 `2011-11-16`, v3 `2012-05-17`; *Math. Z.* **273**(3–4):1267–1296, 2013, `doi:10.1007/s00209-012-1053-5`), §6, Conjecture 6.4 (`polytopes.tex`, L2180–2186).
- **Files checked:** `TARGET.md`, `PROOF.md`, `verify.py`, and primary source `tools/.arxiv_cache/eprint/1111.3880.src` (`polytopes.tex`). None of the author's files were modified.

## 1. Primary Statement & `CHARTER.md` L15 Check

- **Verbatim match:** Extracted `polytopes.tex` directly from `tools/.arxiv_cache/eprint/1111.3880.src` and checked:
  - Proposition 2.1 (`\label{homproperties}`, L354–395): facets `H(v, F)` for `v ∈ vert(P), F ∈ F(Q)` are distinct (explicitly proved at L382–395), and `dim Hom(P, Q) = dim P · dim Q + dim Q`.
  - Section 4 (L740): `rank f = dim Im(f)`.
  - Section 6 (L1323–1337): definitions of `R_{d,m}` and `R'_{e,n}` (including the paper's verbatim `[sic]` typo `affinely span \RR^m` at L1328), explicit statement that `R_{d,m}` and `R'_{e,n}` are open subsets, and remark that for generic `(M, M')`, `P(M)` is simplicial and `Q(M')` is simple.
  - Conjecture 6.4 (L2180–2186): *"For any dimensions $d$ and $e$ and any integers $m \geq d+1$ and $n \geq e+1$, there is a dense open subset $U_{d,e,m,n}$ of $R_{d,m} \times R'_{e,n}$ such that if $(M,M') \in U_{d,e,m,n}$, then every vertex map $f:P(M) \to Q(M')$ of full rank is a simple vertex of $\operatorname{Hom}(P,Q)$."*
- **`CHARTER.md` L15:** Complete unconditional **disproof** of Conjecture 6.4. Because the conjecture quantifies universally over all `(d, e, m, n)` with `m >= d+1, n >= e+1`, refuting every tuple `(d, e, m, n)` with `2 <= d < e, m >= d+2, n >= e+1` (including the minimal `(2, 3, 4, 4)`) settles the exact published statement. (Note for Pro auditor: for `f: R^d -> R^e` with `d < e`, "full rank" means `min(d, e) = d`, the unique non-vacuous reading since no affine map `R^d -> R^e` has rank `e`.)
- **Proof inspection:** Checked every step of `PROOF.md` (Steps 1–4) by hand including `d = 2`, `d = 3`, `d >= 4`, `r = 0 / r >= 1`, and `s = 0 / s >= 1`: all strict maximizing functionals `L_1..L_m`, `int(Delta^d)` containment for `p_{d+2+j}`, affine independence of `p_1..p_{d+1}`, interior point `y_0 = (1/(4e),...,1/(4e))`, irredundancy witnesses `q_1..q_n`, exact tight set `T ⊔ T_extra`, nonsingularity of the homogeneous system on `T`, openness of `Omega_{d,e,m,n} ⊆ R_{d,m} × R'_{e,n}`, forced equality on `T_extra` via affine combination of `p_1..p_{d+1}`, full rank `d` via nonvanishing leading `d×d` minor, and facet count `e(d+1) + (e-d)(m-d-1) >= e(d+1) + 1 > dim Hom(P, Q)`. No errors found.

## 2. Independent Exact-Arithmetic Verification

Before reading the author's `verify.py`, I wrote an independent pure-stdlib exact `Fraction` verifier from `PROOF.md` and `polytopes.tex`:
`/Users/kolin/.gemini/antigravity/brain/1253c663-3382-45b0-b794-47ba4e1b0948/scratch/check1_bogart.py`

Executed with `.venv/bin/python -B -W error -u`: **exit `0`**. Exact output:

```text
[PASS] Base exact family verified: 108 instances (2<=d<=5, d+1<=e<=d+3, d+2<=m<=d+4, e+1<=n<=e+3)
[PASS] Perturbed (2,3,4,4) delta=1/1000: tight=10 > 9, rank=2
[PASS] Perturbed (2,3,5,5) delta=1/10000: tight=11 > 9, rank=2
[PASS] Perturbed (2,4,5,6) delta=1/10000: tight=16 > 12, rank=2
[PASS] Perturbed (3,4,5,5) delta=1/1000: tight=17 > 16, rank=3
[PASS] Perturbed (3,5,6,7) delta=1/100000: tight=24 > 20, rank=3
[PASS] Perturbed (4,6,7,8) delta=1/100000: tight=34 > 30, rank=4
[PASS] Self AST audit clean: floats=0, divs=0, pows=0
ALL INDEPENDENT CHECK-1 BOGART SUITES PASSED
```

## 3. Author `verify.py` Execution & AST Audit

Executed `.venv/bin/python -B -W error -u targets/bogart-1111.3880-hom-polytopes-simple/verify.py`: **exit `0`**. Exact output:

```text
PASS: AST self-audit clean; verified 160 base instances (2<=d<e<=6, d+2<=m<=d+5, e+1<=n<=e+4) and perturbed generic (2,3,4,4) witness (10/16 tight > dim 9, rank 2).
```

External AST audit of `verify.py`:
`lines=393 floats=[] divs=[] pows=[] imports=[(4, ['ast']), (5, ['os']), (6, ['Fraction'])] bad_names=[]`

## 4. Minor Non-Blocking Notes

1. `PROOF.md` L133 writes *"strict boundedness/positivity of the cone of the first $e+1$ rows of $M'_0$,"* which is standard (the positive hull of the $e+1$ normals of a full-dimensional simplex containing $0$ is $\mathbb{R}^e$, an open condition); the Pro auditor may double-check that wording if desired.
2. In `check1_bogart.py`, the 6 perturbed multi-dimensional tests check `J` nonsingularity, `rank(A) = d`, and exact tight set `T ⊔ T_extra` (while `verify.py` L294–374 additionally verifies strict convexity, non-parallel edges, and irredundancy of all 4 facets on the generic `(2, 3, 4, 4)` witness).
3. Published VoR (*Math. Z.* **273**(3–4):1267–1296, 2013) is paywalled; verification used `arXiv:1111.3880v3` (`polytopes.tex`).
