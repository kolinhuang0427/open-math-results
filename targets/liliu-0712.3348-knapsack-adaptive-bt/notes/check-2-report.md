# Independent Check Report (`check-2`): `liliu-0712.3348-knapsack-adaptive-bt`

- **Checker:** `check-2`
- **Checked UTC:** `2026-12-12T02:20Z`
- **Verdict:** **PASS** (primary-source fidelity PASS; Theorems 1–3 mathematically audited line-by-line; independent zero-float exact verifier PASS; 3 minor non-blocking nits noted below)
- **Author's `proof/verify_bounds.py` read?** **No** — verifier [`check-2-verify.py`](check-2-verify.py) was written from scratch directly from `ABBIIMP05`, `cs/0606064`, `0712.3348`, and [`proof/PROOF.md`](../proof/PROOF.md).

## 1. Primary-Source Fidelity Check

Inspected all three primary sources directly:
- **ABBIIMP05 (`https://www.cs.toronto.edu/~toni/Papers/back-ccc.pdf`, 15 pp.):** §2.2 adaptive BT game (p. 4), Remark 1 semi-revocable acceptances (p. 6: accept→reject allowed, feasibility required on all partial solutions), §4 Simple Knapsack Theorems 10–11 & semi-revocable counting (pp. 7–8). Matches [`proof/PROOF.md`](../proof/PROOF.md) L5–18 cleanly.
- **Li et al. (`arXiv:cs/0606064v1`, `main.tex` L431–433):** Exact verbatim match with [`TARGET.md`](../TARGET.md) L20: *"We do not know whether our lower bounds are optimal. An interesting question is: what are the best achievable lower bounds for Knapsack problem under adaptive BT model?"*
- **Li–Liu (`arXiv:0712.3348v2`, `thesis.tex` L118 & L196–199):** Confirms golden-ratio bound `(1.618 - ε)^n / √n = 2^{(0.694 - ε)n} / √n`.
- **Note on `CHARTER.md` L15:** Theorem 1 (exact) and Theorem 3 (semi-revocable) achieve the asymptotically optimal exponent `1` (`2^{(1-o(1))n}` vs trivial `2^n`), while Theorem 2 raises the `(1-ε)`-approximation exponent from `0.420` to `log_3 2 ≈ 0.6309` (below Marchetti-Spaccamela's `2`, explicitly noted as remaining open at `PROOF.md` L196). Triage/auditor should evaluate exact-exponent optimality vs the open approx gap.

## 2. Independent Mechanical Verification

Pure exact-integer / `Fraction` script (zero floats), checking:
1. **Claim 1:** `(3^{n-2} + 1)//2 + 2^{n-2} < 3^n` for `n = 2..100`, plus brute-force `D(S)` cardinality and `S ⊆ D(S)` on concrete sets of size `0..5`.
2. **Claim 2 (constructive completion & uniqueness):** Full end-to-end simulation of `I_t = I_0 \ D(P_t)`, Phase 2a, and Phase 2b on `(n=10, k=7, r=3)` and `(n=12, k=8, r=4)` (with `δ = 1/6`, `N = 12n · 2 · 3^n`), verifying every invariant (`y_j ∈ I_0 \ D(S_{j-1})`, `|w_j - ja| <= U+1`, `|v - 2a| <= U+1`) and **exhaustively checking all `2^n` subsets** of `P_k ∪ R_Q` to confirm `Q ∪ R_Q` is the UNIQUE subset summing to `N`.
3. **Theorems 1–3 exact arithmetic:** Claim 3 lower/upper bounds on rational grids `(δ, ε, 1/n)`, `Var(W)/Δ^2 <= 169/1296`, `1 - 169/1296 - 324/1296 == 803/1296 > 1/2`, exact proof of `ln 4 > 9/8` (`e < 3` ⇒ `e^9 < 3^9 = 19,683 < 65,536 = 4^8`), `sqrt(n)(n^{1/6} - 1) >= 1280 > 2` for `n = 2^{16}, 2^{18}, 2^{24}, 2^{30}`, Theorem 2 `12((u+1)/u)^2 < 14`, `(7/6)·11 + 3 < 16 < 1625 < 65536^{2/3}`, Theorem 3 `(1+δ)(2-δ) >= 2`, `0.497 < 3 n^{-1/6} + n^{-1/3} + n^{-5/6} < 0.498 < 1/2` at `n = 65,536` (certified by `6349^6 < 65536·1000^6 < 6350^6`), and exact binomial tail bound on `n = 1..20`.

### Exact Command & Output

```text
$ .venv/bin/python -B -W error -u targets/liliu-0712.3348-knapsack-adaptive-bt/notes/check-2-verify.py
CHECK 1 PASS: Claim 1 exact bound (n=2..100) and brute-force D(S) (|S|=0..5)
CHECK 2 PASS: Claim 2 simulated end-to-end with exhaustive 2^n uniqueness on (10,7) & (12,8)
CHECK 3 PASS: Theorem 1 (Claim 3, Chebyshev 803/1296>1/2, ln 4>9/8, exp 2^{n-11n^{2/3}}), Theorem 2 (u=65536, plus exact u=2 derivative & closed-endpoint nits), and Theorem 3 (0.497 < 3n^{-1/6}+n^{-1/3}+n^{-5/6} < 0.498 < 1/2, binom tail)
PASS
```

Exit code: `0` (10s; zero warnings).

## 3. Minor Non-Blocking Nits

1. [`proof/PROOF.md`](../proof/PROOF.md) L148: Theorem 2 interval right endpoint `(4 · 65536^{7/6} · 3^{65536})^{-1}]` is closed `]` instead of open `)` (and since `2^8 = 256` is not a cube, `65536^{7/6}` is irrational, so at exact equality `N = ceil(1/ε) >= 1/ε` violates strict `N < 1/ε` at L155). Change to `ε < (ceil(4 · 65536^{7/6} · 3^{65536}))^{-1}` (or `ε <= (5 · 65536^{7/6} · 3^{65536})^{-1}`).
2. [`proof/PROOF.md`](../proof/PROOF.md) L166: derivative of `u^{2/3} - (7/6) log_3 u` is `> 0` for `u >= 3` (NOT `u >= 2`: exact `atanh(1/2)` bracket proves `((2/3)·2^{2/3})^3 = 32/27 < (7/(6 ln 3))^3`, whereas at `u = 3`, `8/3 > (7/(6 ln 3))^3`).
3. [`proof/PROOF.md`](../proof/PROOF.md) L7 writes `{x_1, ..., x_n} ⊆ {0, 1, ..., N}` as a set, while L160 pads with `n - u` distinct dummy items of weight `0` (standard indexed-item convention matching ABBIIMP05 Theorem 11).

---

## 4. Addendum Check: `proof/PROOF-approx-sharp.md` (Theorem 2')

- **Checked UTC:** `2026-12-12T02:31Z`
- **Verdict:** **PASS** (0 defects, 0 nits — open right endpoint `)` and `ceil(...)` already cleanly fixed in L10; `u >= 5` derivative threshold exact!)
- **Author's `proof/verify_approx_sharp.py` read?** **No** — [`check-2-approx-sharp-verify.py`](check-2-approx-sharp-verify.py) was written from scratch directly from [`proof/PROOF-approx-sharp.md`](../proof/PROOF-approx-sharp.md).
- **Audit summary:** Verified `D_0^{bad} = {0, N}`, Markov doubling bound `|D_t^{bad}| <= (1/η + 1)2^t + t`, `|D_{past}| < U'/256 < U'/2`, Bernoulli `|Σ(P_k)| >= 2^k - n η 2^{k-1}`, `|S_k| >= 2^{n - 11 n^{2/3} - 1}`, Phase 3a/3b invariant (1)–(2) (every subset of `P_k ∪ R_s` summing to `N` intersects `P_k` in sum `s`, and `s ∈ Σ(P_k)` guarantees existence), and Step 4 conversion to `(1/ε) · 2^{-25(log_2(1/ε))^{2/3}}`.

### Exact Command & Output

```text
$ .venv/bin/python -B -W error -u targets/liliu-0712.3348-knapsack-adaptive-bt/notes/check-2-approx-sharp-verify.py
CHECK 1 PASS: Steps 1-3 simulated end-to-end on (n=10,k=7,r=3): |Sigma(P_k)|=64, 11 distinct target sums verified exhaustively over all 2^10 subsets
CHECK 2 PASS: All Step 1-4 exact rational/integer inequalities in PROOF-approx-sharp.md verified (incl. u=5 deriv threshold, 16((u+1)/u)^2<17, and open right endpoint)
PASS
```

Exit code: `0` (0.3s; zero warnings).
