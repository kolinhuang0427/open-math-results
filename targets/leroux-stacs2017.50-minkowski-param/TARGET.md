---
title: "Parameterized Complexity of Boundedness Minkowski Games by Dimension"
status: reported
reported_utc: 2026-12-29T13:24:25Z
outcome: settled-negative-fpt-w-hard
owner: scout-3
created: 2026-12-24T14:25:00Z
updated: 2026-12-29T13:24:25Z
identifiers:
  - doi:10.4230/LIPIcs.STACS.2017.50
  - arxiv:1609.07048
  - doi:10.1145/3230741
venue: "STACS 2017 (LIPIcs Vol. 66, Article 50, pp. 50:1-50:13; CC-BY)"
authors: "Stéphane Le Roux, Arno Pauly, and Jean-François Raskin"
section: "Section 6 (Open questions), p. 50:12"
---

# Target: Parameterized Complexity of Boundedness Minkowski Games

## Source Statement (verbatim from `LIPIcs.STACS.2017.50`, §6, p. 50:12)

> By comparing the results from Section 4 on linear constraints and fixed dimension, we see that while deciding the winner in a boundedness Minkowski game is coNP-complete in general, it becomes polynomial-time if the dimension of the ambient space is fixed. Thus, it makes a good candidate for an investigation in the setting of parameterized complexity [6]. Is the problem fixed-parameter tractable? Is it hard for some W[n]-class?

(Also disclosed: preprint `arXiv:1609.07048` and journal version *ACM Trans. Comput. Log.* 19(3):21, 2018, `doi:10.1145/3230741`; the `STACS 2017` *LIPIcs* final VoR is diamond-OA `CC-BY`.)

## Problem Formalization

Let **BMG-A** denote the decision problem of whether Player A has a winning strategy in a boundedness Minkowski game $\langle \mathcal{A}, \mathcal{B} \rangle$ in $\mathbb{R}^d$ (with finite families $\mathcal{A}, \mathcal{B}$ of closed bounded rational polytopes given in H-representation or V-representation), parameterized by the ambient dimension $d$. Let **BMG-B** denote the complementary problem of whether Player B has a winning strategy (by determinacy, Theorem 5 of `STACS.2017.50`, $\mathrm{BMG\text{-}B} = \overline{\mathrm{BMG\text{-}A}}$).

## Result Summary

We settle the FPT question **negatively** (under standard parameterized complexity assumptions) and prove **W-hierarchy hardness** for both H- and V-representations, already for **one-sided** boundedness Minkowski games ($\mathcal{B} = \{\{0\}\}$) with closed bounded rational polytopes and small integer coordinates (so hardness holds even under unary encoding of numbers):

1. **Theorem 1 (H-representation and V-representation simultaneously):**
   There is a polynomial-time parameterized many-one reduction ($\le_{\mathrm{fpt}}$) from $k$-Clique ($\mathrm{W}[1]$-complete) to one-sided **BMG-B** in $\mathbb{R}^{k+1}$ ($d = k + 1$), where every move is simultaneously given as a convex hull of at most $4$ integer vectors in $[-N, N]^d$ (V-rep) and by exactly $2d$ non-strict integer linear inequalities with entries in $[-(2N-1), 2N-1]$ (H-rep).
   - Hence one-sided **BMG-B** is **$\mathrm{W}[1]$-hard** under $\le_{\mathrm{fpt}}$ for both H- and V-representations.
   - Equivalently, one-sided **BMG-A** is **$\mathrm{co\text{-}W}[1]$-hard** under $\le_{\mathrm{fpt}}$ (and $\mathrm{W}[1]$-hard under parameterized Turing reductions $\le_{\mathrm{fpt}}^{\mathrm{T}}$), so **BMG-A** (and **BMG-B**) is **not in $\mathrm{FPT}$** unless $\mathrm{FPT} = \mathrm{W}[1]$.

2. **Theorem 2 (V-representation):**
   There is a polynomial-time parameterized many-one reduction ($\le_{\mathrm{fpt}}$) from $k$-Hitting Set ($\mathrm{W}[2]$-complete) to one-sided V-representation **BMG-B** in $\mathbb{R}^{2k+1}$ ($d = 2k + 1$), where every move is the convex hull of at most $kN$ integer vectors in $[-(2N^2+3), 2N^2+3]^d$ ($N = |U|$).
   - Hence one-sided V-representation **BMG-B** is **$\mathrm{W}[2]$-hard** under $\le_{\mathrm{fpt}}$.
   - Equivalently, one-sided V-representation **BMG-A** is **$\mathrm{co\text{-}W}[2]$-hard** under $\le_{\mathrm{fpt}}$ (and $\mathrm{W}[2]$-hard under $\le_{\mathrm{fpt}}^{\mathrm{T}}$), so it is **not in $\mathrm{FPT}$** unless $\mathrm{FPT} = \mathrm{W}[2]$.

Note: Exact completeness in a specific W-class (e.g., $\mathrm{co\text{-}W}[1]$-complete vs. $\mathrm{co\text{-}W}[2]$-complete vs. higher for H-rep and V-rep) is not determined here; both theorems give strict parameterized lower bounds ruling out $\mathrm{FPT}$ (and answering "Is it hard for some W[n]-class?" positively for $\mathrm{BMG\text{-}B}$ under $\le_{\mathrm{fpt}}$ and for $\mathrm{BMG\text{-}A}$ under $\le_{\mathrm{fpt}}^{\mathrm{T}}$ / in the dual class $\mathrm{co\text{-}W}[n]$ under $\le_{\mathrm{fpt}}$).

## Files

- [PROOF.md](PROOF.md) — self-contained proof of the strict-separation characterization, Theorem 1 ($k$-Clique $\le_{\mathrm{fpt}}$ one-sided H/V-rep BMG-B), and Theorem 2 ($k$-Hitting Set $\le_{\mathrm{fpt}}$ one-sided V-rep BMG-B).
- [verify.py](verify.py) — zero-float, pure-integer verification script checking H/V equivalence, polytope boundedness, move distinctness, coordinate bounds, edge cases, exact witness checks, exact 3D extreme-ray emptiness certificates, and exact integer Farkas certificates for no-instances.

## Dedup / Novelty Check (2026-12-24)

- Local: `ls targets/*roux*`, `targets/*pauly*`, `targets/*raskin*`, `targets/*minkowski*` — none; `grep` in `INDEX.md`, `RESULTS.md`, `watch/AUDIT_SHORTLIST.md` — no match; `tools/novelty_grep.py` — 0 matches; `tools/isitsolved_watch.py query --no-fail` — empty.
- Web: checked `STACS.2017.50`, `arXiv:1609.07048`, `ACM TOCL 2018` (`10.1145/3230741`), and follow-ups 2018–2025 for `Minkowski games` + `FPT` / `W[1]` / `W[2]` / `co-W[1]` / `k-clique` / `hitting set` / `cone covering`; no published solution found.
