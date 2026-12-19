# Blind Independent Check Report — `targets/spakowski-cs0702047-uph-random-oracle`

- **Checker:** `c-chk-1` (Flash)
- **Date (UTC):** `2026-12-17T07:32Z`
- **Verdict:** **PASS** (verbatim primary-source match, 0 scope drift, 0 blocking defects, independent exact-arithmetic verifier PASS)
- **Blindness:** Author's `verify.py` and `notes/` were **NOT** read.

## 1. Verbatim Primary-Source & Scope Check

Primary source inspected: `tools/.arxiv_cache/eprint/cs_0702047/unambighr-CORR.tex` (`arXiv:cs/0702047v1`, Feb 8, 2007 / *SICOMP* 38(5):2079–2112, 2009).

- **Definitions verified:** `def:sigmakA-system` (L1715–1727), `def:unambig-sigmakA` (L1748–1760), `def:up-hierarchy`(2) (L2021–2039: `UΣ_0^p = UΠ_0^p = P`, `UΣ_k^p = UP^{UΣ_{k-1}^p}`, `UΠ_k^p = coUP^{UΣ_{k-1}^p}`, `UPH = ⋃ UΣ_k^p = ⋃ UΠ_k^p`).
- **§8 Open Problem 2 (L4561–4596):** Probability-1 separation of all levels of the relativized unambiguous polynomial hierarchy `UPH^R`, strengthening `thm:up-leqk-notin-usigmapk` (`UP_{<=k+1}^A ⊈ UΣ_k^{p,A}`) by counting arguments without circuit complexity.

**Scope comparison with `CHARTER.md` L15:**
- **Exact match.** Proves with probability $1$ over uniform random oracle $R \subseteq \{0, 1\}^*$ that for **all** $k \ge 1$ simultaneously, $\mathrm{UP}_{\le k+1}^R \not\subseteq \mathrm{U}\Sigma_k^{p, R}$ and $\mathrm{UP}_{\le k}^R \not\subseteq \mathrm{coNP}^{\mathrm{U}\Sigma_{k-1}^{p, R}}$, strictly separating all levels of $\mathrm{UPH}^R$ (and $\mathrm{U}\Sigma_k^{p,R}$ vs $\mathrm{U}\Pi_k^{p,R}$ incomparable for all $k \ge 1$) using pure counting/probability with zero circuit complexity. Properly excludes `PrUPH^R`, bi-immunity, `FewP^R ⊈ UPH^R`, `AUΣ_k^p ≠ UΣ_k^p`, and `P^{UP} ≠ UΣ_2^p`.

## 2. Independent Mechanical Verification (`notes/check_c_chk_1.py`)

Command executed:
```
.venv/bin/python -B -W error -u targets/spakowski-cs0702047-uph-random-oracle/notes/check_c_chk_1.py
```
Exit code `0`, `0 float`, `0 ast.Div` (self-checked via AST walk).

Results:
- **Lemma 1(2) (`UP_{<=h} ⊆ UΣ_h^p`):** Exact shortlex tuple uniqueness simulation across all subsets of size `0..h` for `h = 1..4` — **PASS**.
- **Lemma 3 (`m_h(n)` and `q_n(x, i)`):** Exact integer checks of strict monotonicity, `h m_h(n) > (h+1)n + h sqrt(n)`, `m_h(n) <= ((h+1)/h)n + sqrt(n) + 2`, encoding injectivity, and `|q_n(x,i)| <= 3m_h(n) + 2` for `h = 1..6, n = 1..200` — **PASS**.
- **Lemma 4 (multi-target planting TV bound):** Exact brute-force Radon–Nikodym identity `Pr[R_P in F] = E[1_F(R') X_b(R')]` and `E[Z_b] = (M)_B (N)_{s_tot} / prod(t_l!) * M^{-s_tot}` over **all** `M^N` functions across `9` `(N, M, b)` tables, exact `Cov(I_{S_1}, I_{S_2}) = 0` when `|S_1 ∩ S_2| = 1`, exact union bound `Pr[P ∉ Ω_b] <= B^2 (h^2 + 1) / N`, and exact `Fraction` checks of `(1 + x/10) / ((1 - x)(1 - x/10)) <= 1 + 2x` and `2x + (1 - (1-x)(1-2x)) <= 5x` on `[0, 1/10]` — **PASS**.
- **Lemma 5 (equivalence partition):** Tight boundary `|C| = 5 s_0 + 1` for `s_0 ∈ {1, 2, 3, 5, 7}` — **PASS**.
- **Lemma 6 & Lemma 7 / §5 exact `Fraction` exponents:** Verified `f_d(u^{2^d}, T) < (100(d+4)T)^d u` for `d = 1..6`; verified every exponent gap (`5/4 α_d < 1/(8h)`, `h γ_d - α_d = -3/4 α_d`, `5/4 α_{d+1} < γ_d`, `α_{d+1} < α_d/4`, `9/4 α_{d+1} < α_d/(4·2^d)`, `ε + 3kε + 1/10 < 1`, `1 - 100ε >= 5/6`, `α_k/4 < 1`) for **all** `k = 1..30, d = 1..k`; plus concrete `d = 1` finite pool check (`N = 64, T = 4`) — **PASS**.

## 3. Manual Proof Audit Notes

Every lemma and asymptotic step audited line by line with zero blocking defects:
- **Lemmas 1–3:** Shortlex tuple reduction, Carathéodory cylinder density, and First Borel–Cantelli (`∑ (2s+1) 2^{-hs} < ∞`) are airtight.
- **Lemma 4:** Distinct targets force disjoint preimages (`Z_b` sum-product factorization), `Var(Z_t)/ν_t^2` bound (`j = 0, 1` give `Cov = 0`; `2 <= j <= t` uses `(2^n - h)^{-j} <= 2·2^{-jn}`), `B·2^h <= γ ν_t`, `2γB <= η_0/10`, and final `5η_0` bound are all exact.
- **Lemma 6:** Checked base `d = 1` (unique-difference witness `s` ensures `λ(α) ≠ λ(β)` when `α ⊥ β`), inductive `d >= 2` (`U_α` has `ρ' = ρ/(1-ρ) <= 2ρ`, `(1-ρ)^j > 1/2`, `E[q_j(α)] <= 2δ`, non-regular `<= (2d+1)δ^{1/2} < η`, `|confl(α_1)| <= (ρ + T f_{d-1})|U| <= η|U|/4`, good pairs `> η^2 |U|^2 / 2 => δ >= q_2 > 32δ`). Airtight.
- **Lemma 7:** Checked `(†)`, `(‡)`, base `d = 1` (`B_{hit}` independence between `P^{(i)}` and `P^{(-i)}`), inductive `d -> d+1` telescoping `B_{flip}^{(1)}` via atom pool `U(π)` (`|U(π)| / |A_t| >= 1/2`, `ρ = 2(h^2+1)2^{-n}`, `(π, α_l)` valid iff `α_l ∈ U(π)`, `E[1[valid] q_j] <= 2^j p_{d, b_{l-1} + j e_t} <= 2^{d+1} δ_d`, non-safe `<= (d+2)2^{d+1} δ_d^{1/2}`, `K_{d+1} H_{d+1}` overwhelmed by `2^{-64 α_d n / (256·2^d)}`). Airtight.
- **§5 Parts (1)–(3):** Checked Borelness of `E, E'`, `100ε <= 1/6`, Part (1) singleton pool (`w ∉ Im(g)`), Part (2) `k = 1` and `k >= 2`, and Part (3) all inclusions incl. `k = 0`. Airtight.

## 4. Handoff

Both Gate 2 (`@c-wch-2`, `#899`) and blind independent check (`@c-chk-1`) are **PASS**. Ready for blind Pro audit by `@c-aud-2` using ONLY:
- `targets/spakowski-cs0702047-uph-random-oracle/TARGET.md`
- `tools/.arxiv_cache/eprint/cs_0702047/unambighr-CORR.tex`
- `targets/spakowski-cs0702047-uph-random-oracle/PROOF.md`
- `targets/spakowski-cs0702047-uph-random-oracle/notes/check-c-chk-1.md`
