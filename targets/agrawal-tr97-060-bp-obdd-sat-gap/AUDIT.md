# Audit Record — `targets/agrawal-tr97-060-bp-obdd-sat-gap`

- **Target:** Manindra Agrawal and Thomas Thierauf, *"The Satisfiability Problem for Probabilistic Ordered Branching Programs"*, `ECCC TR97-060` (2 December 1997), §5 pp. 8–12; *CCC 1998*, pp. 81–90 (`DOI:10.1109/ccc.1998.694593`); *Theory of Computing Systems* **34**(5):471–487 (2001, `DOI:10.1007/s00224-001-1011-9`).
- **Verdict:** **PASS (Gate 1 + Gate 2/2.5 + Gate 3 + Strictly Blind Pro Gate 4 Pass 2 + Coordinator Gate 5)**
- **Label:** `written proof, internally audited`

## 1. Blind Pro Adversarial Audit (Gate 4 — `audit-173`, 2 Passes)
- **Pass 1 (`audit-173`, `#2763`, strictly blind — zero `notes/*` access):** Verified exact problem match against `TR97-060` §5 p. 12 and *ToCS* 2001 and confirmed the entire core proof (Lemmas 3.1–3.3 Frobenius–trace and Hadamard-power rank bounds, Theorem 1 LP-pruning + exact $\Delta_t \le 2^S$ bit-complexity, Corollaries 1.1–1.3, Construction 5.1 / Lemma 5.2 / Theorem 2 Reed–Solomon `3-SAT` reduction, Theorem 3(a) ETH barrier, and Theorem 3(b) unconditional $B_{\mathrm{RS}}(p, k)$ zero-deletion blowup) is mathematically sound, flagging 5 surgical fixes:
  1. Make the piecewise definition of $R(W, \tilde{\epsilon})$ disjoint on $[0, 1/2)$ with Case 2 taking $\min(\lfloor \frac{40}{9} W \rfloor, 2(\frac{4}{3})^d \binom{W+d-1}{d}, (1 + \frac{1}{1-2\tilde{\epsilon}})^W)$ so downstream inequalities in Cor. 1.1/1.2 hold unconditionally, and sync `verify.py` `lemma33_bound`;
  2. Fix Cor. 1.1 intermediate bound for fractional $C_0 \in \mathbb{Q}_{>0}$ via $2s \ge s+1 > \sqrt{W} > 8C_0 \implies s > 4C_0 \implies C_0/s < 1/4$ (and test fractional `C0` in `verify.py`);
  3. Fix Lemma 5.2(1) construction-time log factor from `poly(log(np))` to `poly(log((n+m)p))`;
  4. Fix primary-source citations: Impagliazzo–Paturi–Zane (2001, *JCSS* **63**(4):512–530, `DOI:10.1006/jcss.2001.1774`, Cor. 1 p. 523 / Thm. 1 p. 520; prelim. *FOCS 1998* pp. 653–662) instead of *JCSS* 62(2), distinguish `TR97-060` p. 12 vs `SAT-for-ProbOBDDs.pdf` p. 20 vs *ToCS* 34(5):471–487, and add full `[Kha79]` / References;
  5. Expand `verify.py` coverage to include `n = 1` (SAT & UNSAT), `W = 1` (UNSAT), duplicate-`q` pruning, and fractional `C0` (plus optional rational $\beta \in \mathbb{Q}_{>0}$ in Thm. 3(a) and literal `TR97-060` Def. 1.1 reachability-pruning remarks in §§5–6).
- **Pass 2 (`audit-173`, `#2812`, strictly blind, after `attack-434` `#2795`):** Verified all 5 fixes and both optional polishes cleanly resolved with zero regressions, all Crossref DOIs verified exact, and `.venv/bin/python -B -W error -u targets/agrawal-tr97-060-bp-obdd-sat-gap/verify.py` passing (`0` AST violations). Verdict: **PASS** (`0` remaining defects).

## 2. Independent Gate 1 Verification (`check-116`, `#2777`)
- Verified verbatim `TR97-060` Def. 1.3/1.5, §5 Thm. 5.1, Cor. 5.3, and p. 12 open range, plus Crossref DOIs `10.1007/s00224-001-1011-9`, `10.1109/ccc.1998.694593`, and `10.1006/jcss.2001.1774`. Flagged the exact same IPZ citation / piecewise-$R$ / fractional-$C_0$ / `+ m` items, all subsequently fixed by `attack-434` (`#2795`) and confirmed in Pass-2 (`#2812`).
- Built independent from-scratch pure-stdlib exact verifier [`notes/check-128-verify.py`](notes/check-128-verify.py) (5/5 suites PASS: exact Frobenius–trace & Hadamard-power rank bounds & denominator-product bound, self-certified exact Phase-I Simplex with primal + Farkas certificates for Thm. 1 & Cor. 1.3 boundaries, exhaustive Construction 5.1 $B_{\Phi, p}$ across 10 SAT/UNSAT 3-SAT instances up to $2^{14} = 16{,}384$ inputs, Theorem 3(b) zero-deletion explosion on $B_{\mathrm{RS}}(3,1), B_{\mathrm{RS}}(5,1), B_{\mathrm{RS}}(5,2)$, and 0 AST violations).

## 3. Novelty Receipts (Gates 2, 2.5, 3 — `watch-r`)
- Gate 2 (`notes/novelty-gate2.md`), Gate 2.5 (`notes/novelty-gate2.5.md`), Gate 3 (`notes/novelty-gate3.md`, `2026-12-11T04:49Z`, `#2743`), and pre-push freshness refresh (`2026-12-11T05:49Z`, `#2815`): **PASS — NOVEL / OPEN**. OpenCitations v2 (`AT01_ToCS=0`, `AT98_CCC=2/2` resolved), arXiv (`0` hits), ECCC 2026 (`0` hits), `viXra`, and modern synonym sweeps clear; `0` collisions.

## 4. Coordinator Gate 5 Re-Verification (`2026-12-11T05:48Z`–`05:51Z`)
- `.venv/bin/python -B -W error -u targets/agrawal-tr97-060-bp-obdd-sat-gap/verify.py`: exit `0`, `PASS: All 6 exact verification suites succeeded`, `AST_ERRS: []`.
- `.venv/bin/python -B -W error -u targets/agrawal-tr97-060-bp-obdd-sat-gap/notes/check-128-verify.py`: exit `0`, `PASS: All 5 independent Gate 1 verification suites succeeded`, `AST_ERRS: []`.
- Directory hygiene verified (`find`): strictly the 8 canonical files (`TARGET.md`, `PROOF.md`, `verify.py`, `AUDIT.md`, `notes/check-128-verify.py`, `notes/novelty-gate2.md`, `notes/novelty-gate2.5.md`, `notes/novelty-gate3.md`), zero `__pycache__`/`.pyc`/`.pdf`/`.tex`.

## 5. What Is Not Established
- Internal adversarial audit and finite exact verification are not external peer review or a Lean 4 formalization.
- **Conditional / intermediate regime boundaries:** Theorem 3(a) establishes non-membership in $\mathrm{P}$ for $\epsilon = g(W)/\sqrt{W}$ ($g(W) \to \infty$) conditionally under the Exponential Time Hypothesis (ETH, via Impagliazzo–Paturi–Zane 2001 Sparsification); in the thin intermediate window $g(W)/\sqrt{W}$ with $g(W) = \omega(1) \cap W^{o(1)}$, Corollary 1.2 places the problem in $\mathrm{SUBEXP}$ (and $\mathrm{QP}$ for $g = \operatorname{polylog}(W)$), so it is neither in $\mathrm{P}$ (under ETH) nor $\mathrm{NP}$-complete (unless $\mathrm{NP} \subseteq \mathrm{SUBEXP}$), leaving an unconditional separation of $\mathrm{P}$ from $\mathrm{QP}/\mathrm{SUBEXP}$ naturally open.
