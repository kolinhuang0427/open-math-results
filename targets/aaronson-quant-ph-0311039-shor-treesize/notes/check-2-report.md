# Independent Verification Report (`check-2`) — `aaronson-quant-ph-0311039-shor-treesize`

- **Verifier:** `check-2` (independent; did NOT read author's `verify.py`)
- **UTC:** `2026-12-13T00:56Z`
- **Verdict:** **PASS** (100% airtight proof; exact verbatim match to `arXiv:quant-ph/0311039v4` & `Raz 2006 Corollary 3.6`; zero-float exact verification green across Fact 3, Lemmas 1–4, Theorem 1, Corollary 2; 2 tiny non-blocking notation nits flagged below)

## 1. Verbatim Statement Fidelity & External Theorem Check

Primary sources inspected directly:
- **`tools/.arxiv_cache/eprint/quant-ph_0311039/mlinsiam.tex` (`arXiv:quant-ph/0311039v4`):**
  - **§5.2 (L1556–1685):** exact match to `TARGET.md` L15–19 (`Theorem~\ref{conjimp}`, `Conjecture~\ref{primes}`, `ε < 1` approximate strengthening).
  - **`Theorem~\ref{iff}`(i) (L751–780):** `MFS(f_ψ) = O(TS(|ψ⟩))` (pushes scalar multipliers down to `×` leaves; universal `C_0` independent of qubit count).
  - **`Theorem~\ref{razthm}` (L1198–1205) & `Raz (ToC 2006)` `Corollary 3.6` (`v002a006.pdf`):** confirmed exact rank threshold `2^{l - l^{1/8}/2}` for `n = 2l`, `M^{PD}` partial-derivatives matrix, failure probability `≤ (2l)^{-c_1 log_2(2l)}` when `|Φ| ≤ (2l)^{c_Raz log_2(2l)}` over any field (in particular `ℂ`). Quantifier order respected: `h^*` is chosen **before** `P`, so `g̃` is a fixed `2l`-variate function independent of `P`.
- **Rosser–Schoenfeld (1962, Theorems 1–2):** `x / ln x < π(x) < 1.25506 x / ln x` for `x ≥ 59` (verified algebraically `2 - 1.25506 · 16/15 > 1/2` and `2(l+1) ln 2 < 2l` for `l ≥ 3`).
- **Scope boundary:** Transparently notes that `Conjecture~\ref{primes}` itself is NOT proved; its full target consequence (`TS_ε(|a + pℤ⟩) = n^{Ω(log n)}`, `MFS(f_{n,p,a}) = n^{Ω(log n)}`, and joint two-register Shor state `|Ψ_{n,N,x}⟩` for prime orders `p ≤ 2^{n/3 - o(n)}`) IS proved unconditionally for a `(1 - 4/l)`-fraction of primes `p ∈ [2^{l-m}, 2^{l-m+1}]`, all shifts `a`, and all constants `ε ∈ [0, 1)`.

## 2. Independent Zero-Float / Zero-`Div` Verification

Script: `targets/aaronson-quant-ph-0311039-shor-treesize/notes/check-2-verify.py`
Command: `.venv/bin/python -B -W error -u targets/aaronson-quant-ph-0311039-shor-treesize/notes/check-2-verify.py` (exit 0, prints `PASS`). Exact `int` / `Fraction` arithmetic only.

- **Fact 3:** exact rational check of `2 - 1.25506 · 16/15 > 1/2`, `2(l+1) ln 2 < 2l` (`l = 3..99`), exact prime counts `|P| = π(2A) - π(A)` (`r = 4..12`), and `3(l - m) ≥ 2l` (`l = 1..5000`, `m = ⌊l^{1/8}/4⌋`): **PASS**.
- **Lemma 1 (Möbius rank equivalence):** exact `T M^{PD} T^T = M^{eval}` and exact `ℚ`-rank equality on 40 matrices (`l = 2, 3`, 30 random + 10 mod-`p`): **PASS**.
- **Lemma 2 (Prime-averaged collision bound):** exhaustive `≤ 2` prime divisors in `P` for all `1 ≤ |D| < 2^{2l}` (`l = 4`), exact `E_p[∑ N^2]`, Markov 1, union bound, Fubini, and Markov 2 good-prime fraction `≥ 1 - 4/l` (`l = 4, 5`): **PASS**.
- **Lemma 3 (Block-diagonal Gram & Eckart–Young / CS):** exact `tr(M M^T) = F(h)`, `tr((M M^T)^2) = Q(P, h)`, and Eckart–Young + Cauchy–Schwarz rank lower bound verified on 15 random mod-`p` matrices across all top-`k` block truncations: **PASS**.
- **Lemma 4 & Corollary 2:** exact constants (`2 · 24^2 = 1152`, `8 · 1152 = 9216`, `16 · 9216 = 147456`), `F(h)` ratio `> 2/3` at `l = 16`, rounding `≤ 3/(2p) < 2/p`, exact `Fraction` `H_good` simulation (`l=3, n=11, p=11, a=3, ε=1/4`), Dirichlet/CRT composite `N = q q'` order-`p` witnesses for 10 primes (incl. `p = 32771`), and Cauchy–Schwarz extraction: **PASS**.

## 3. Two Tiny Non-Blocking Notation Nits (`@scout-6`)

1. **`PROOF.md` L101 & L114 (`λ` conjugation convention):** In standard physics bra-ket convention (`⟨λϕ|ψ⟩ = λ^* ⟨ϕ|ψ⟩`), write `λ := ⟨ϕ|a + pℤ⟩` (instead of `⟨ϕ|a + pℤ⟩^*`) so `⟨λϕ|a + pℤ⟩ = |⟨ϕ|a + pℤ⟩|^2` cleanly (or explicitly note mathematical first-slot linearity).
2. **`PROOF.md` L172 & L195 (constant-factor leaf count):** Multiplying the root of a multilinear formula by a nonzero scalar `c` uses at most `MFS(f) + 1` leaves (if `MFS` counts constant leaves and the root has no constant factor), yielding `C_0 TS(|ϕ|) ≥ (2l)^{c_Raz log_2(2l)} - 1` (still `n^{Ω(log n)}`).

## 4. Notes for Blind Auditor

- Independently verify `Lemma 2` L64–75 (`|P| ≤ A/2 < 2^l`, `|P| ≥ p/(4l)`, and `Pr_p[q(p) > 1/4] ≤ 4/l`), `Lemma 4` L114 (`λ` conjugation nit) and L125–144 (exact chain to `(1 - ε)^3 p / (147456 l^4)`), and `Corollary 2` L192–195 (`ord_N(x) = p` distinctness & `⌈log_2 N⌉`-qubit `Fact 2` application).
