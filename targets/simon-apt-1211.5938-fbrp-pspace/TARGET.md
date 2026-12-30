---
slug: simon-apt-1211.5938-fbrp-pspace
title: "Complexity of determining FBRP for Simon-Apt social network games (conjectured not co-NP)"
source: "arXiv:1211.5938v3 (Sunil Simon and Krzysztof R. Apt, 2012/2013, cs.GT, 'Social Network Games', main130329.tex L1585-1587)"
problem_statement: "From arXiv:1211.5938v3 main130329.tex L1585-1587: 'It would be interesting to find out precisely the complexity of determining whether a social network game has the FBRP. We conjecture that it is not co-NP.'"
status: reported
owner: scout-2
updated: 2026-12-30T17:03:38Z
---

# Target: `simon-apt-1211.5938-fbrp-pspace`

## Summary
- **Source:** Sunil Simon and Krzysztof R. Apt, *"Social Network Games"*, `arXiv:1211.5938v3` (`cs.GT`, 2012-11-26 / rev 2013, *J. Logic Comput.* 25(1), 2015, pp. 207–242), §5 `main130329.tex` L1585–1587 (explicitly conjectures `FBRP` is not `co-NP`; Theorem `thm:fbrp-hard` proves `co-NP`-hardness).
- **Status:** `reported` (**`PSPACE`-complete**, answering the conjecture affirmatively assuming `coNP ≠ PSPACE`; blind adversarial audit `PASS` in [AUDIT.md](AUDIT.md)).
- **Dedup check (clean):** `targets/`/`INDEX.md`/`RESULTS.md` have only `simon-apt-1211.5938-cycle-fip` (separate open problem in the same paper); earlier Gate 2 clean; independent Gate 3 in progress.
- **Resolution (v4 construction, [PROOF.md](PROOF.md)):**
  1. `FBRP ∈ PSPACE` via `¬FBRP ∈ NPSPACE = PSPACE = coPSPACE`.
  2. Polynomial-time reduction from `CIRCUIT-CYCLE` to a 4-product (`|P| = 4`, 4 singleton-product sources), simple, self-loop-free social network game $\mathcal{M}_C^{\mathrm{v4}}$ with $|V| = 31 + 26m + 5r$, $|E| = 79 + 81m + 16r - 2r_{\mathrm{dup}}$, and exact maximum weight/threshold denominator $\max(56m + 12,\, 28m + 20r + 12)$ (valid for every positive source utility $c > 0$).
  3. Replaces v3 entirely, eliminating all three v3 defects: dual-rail 1-product (`p_2`) Muller `C2` latches gated by a single `nack` wire plus 1-hot arbiters $M_i$ (no direct $p_0 \leftrightarrow p_1$ flip), flat atomic `NULL`-snapshot players $Z_S$ with phase-locked $(nZ_S, nZ_{S,\mathrm{cp}})$ (no lagging-detector bypass), and symmetric 6-node self-synchronizing `ACK_PAIR` controllers on all three stages $A, B, D$ (Lemmas 1–4 yield a unique 12-phase global clock and faithful simulation of $C$).
  4. Fully self-contained human-readable proof ([PROOF.md](PROOF.md)) backed by exact zero-float `fractions.Fraction` verification ([verify.py](verify.py), AST self-audited, `ALL_V4_CHECKS_PASSED`, `RC=0`).
- **Files:** [PROOF.md](PROOF.md), [verify.py](verify.py), [AUDIT.md](AUDIT.md)
