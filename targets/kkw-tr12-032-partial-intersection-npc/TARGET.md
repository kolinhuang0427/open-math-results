---
title: "Partial s-Respecting and Partial (ℓ, s)-Respecting Interval Graph Representation Are NP-Complete"
slug: kkw-tr12-032-partial-intersection-npc
status: reported
owner: scout-3
created: 2026-12-12
source:
  - "Johannes Köbler, Sebastian Kuhnert, and Osamu Watanabe, 'Interval graph representation with given interval and intersection lengths', ECCC TR12-032 (April 2012), Section 7 ('Open questions'), p. 11 (conference: ISAAC 2012, LNCS 7676, doi:10.1007/978-3-642-35261-4_54; journal: J. Discrete Algorithms 34:108–117, Sep 2015, doi:10.1016/j.jda.2015.05.011)"
problem_type: "NP-completeness (logspace reduction & exact model equivalence)"
tags: ["complexity", "np-complete", "interval-graphs", "logspace-reduction", "difference-constraints", "graph-algorithms"]
---

# Target: `ECCC TR12-032` p. 11 — Open Question 2 (Partial `s`- and `(ℓ, s)`-Respecting Interval Representations)

## Exact Primary Question

From Johannes Köbler, Sebastian Kuhnert, and Osamu Watanabe, *Interval graph representation with given interval and intersection lengths*, `ECCC TR12-032` (April 2012), p. 11 (also *ISAAC 2012*, `doi:10.1007/978-3-642-35261-4_54`, and *J. Discrete Algorithms* **34**:108–117, 2015, `doi:10.1016/j.jda.2015.05.011`):

> *"Does the complexity of computing $(\ell, s)$- and $s$-respecting interval representations increase, when only some of the interval and intersection lengths are restricted? Our techniques are not directly applicable in this case, as the algorithm of Lemma 4 relies on the uniqueness of the representation, which is not necessarily preserved in the modified scenario."*

*(When all lengths are specified, `TR12-032` proves both $(\ell, s)$-respecting and $s$-respecting interval representation are in $\mathsf{L} \subseteq \mathsf{P}$, running in $O(n + m)$ and $O(nm)$ time respectively.)*

## Our Resolution

**Theorem 1 (`YES` — jumps from $\mathsf{L}$ to $\mathsf{NP}$-complete).**
1. In the **discrete integer model** (`TR12-032` §2), **both** partial $s$-respecting (`PSIR`: $E' \subseteq E$, $s : E' \to \mathbb{Z}_+$) and partial $(\ell, s)$-respecting (`PLSIR`: $V' \subseteq V, E' \subseteq E$) interval graph representation are **$\mathsf{NP}$-complete** unconditionally (given `[PS97]`, *SIAM J. Discrete Math.* **10**(4):662–687, 1997, `doi:10.1137/S0895480196306373`, in any of the three models: discrete integer, closed real, or open real — via Lemma 2's one-way reductions `closed → discrete` and `open → discrete`).
2. In the **closed real** and **open real** models, both `PSIR` and `PLSIR` lie in $\mathsf{NP}$ (Lemma 1) and are $\ell$-$\mathrm{IR}$-hard under deterministic logspace many-one reductions (Lemma 3), hence $\mathsf{NP}$-complete in whichever real model(s) `[PS97]` establishes $\mathsf{NP}$-hardness of $\ell$-$\mathrm{IR}$.

## Proof Overview

- **5-vertex logspace gadget (`L_0 - L_g - H - R_g - R_0`):** Given an $\ell$-respecting instance $(G = (V, E), \ell : V \to \mathbb{Z}_+)$, add 5 vertices $L_0, L_g, H, R_g, R_0$, add the path $L_0 - L_g - H - R_g - R_0$ and all star edges $\{H, v\}$ ($v \in V$), and prescribe $s$ **only** on the $|V| + 2$ star edges incident to $H$: $s(\{L_g, H\}) = s(\{H, R_g\}) = 1$ and $s(\{H, v\}) = \ell(v)$ (leaving all original edges in $E$ unrestricted). Non-edges $\{L_0, H\}$ and $\{R_0, H\}$ prevent $H$ from overhanging past $L_g$ or $R_g$; unit overlaps $s(L_g, H) = s(H, R_g) = 1$ pin $H$ tightly between $p_L = \max \rho'(L_g)$ and $p_R = \min \rho'(R_g)$; non-edges $\{v, L_g\}, \{v, R_g\}$ trap every $\rho'(v)$ strictly inside $\rho'(H)$, forcing $\|\rho'(v)\| = \|\rho'(v) \cap \rho'(H)\| = \ell(v)$.
- **One-way cross-model scaling lemma ($M = 2n + 1$):** Maps closed-real $\ell$-$\mathrm{IR}$ to discrete $(M\ell + 1)$-$\mathrm{IR}$ and open-real $\ell$-$\mathrm{IR}$ to discrete $(M\ell)$-$\mathrm{IR}$ via Bellman–Ford cycle-weight preservation, ensuring unconditional $\mathsf{NP}$-completeness of discrete `PSIR`/`PLSIR` regardless of which model `[PS97]` uses. (We do not claim `discrete → closed/open` or `closed ↔ open`.)
- **$\mathsf{NP}$ membership:** Guess a weak linear order on the $2|V|$ endpoint symbols $\{l_v, r_v\}$ compatible with $E$ and solve the resulting $O(|V|^2)$-constraint integer (or mixed strict/non-strict real) difference-inequality system in $O(|V|^3)$ time via Bellman–Ford.

## Scope & Verification Notes

- **Explicit non-claims:** `TR12-032` Open Question 1 (whether enumerating $R_s$ can be improved from $O(nm)$ to $O(n + m)$ or $O(n^2)$ time) is NOT claimed and remains open. Also, `NP`-hardness of $\ell$-respecting interval representation is cited from Pe'er & Shamir `[PS97]` (as done in `TR12-032` Abstract and §6); we do not claim a re-proof of `[PS97]` itself, nor strong `NP`-completeness without verifying unary hardness in the paywalled `[PS97]` PDF (though our 5-vertex reduction preserves unary weights verbatim).
- **Exact computation:** `verify.py` (pure `int`/`Fraction`, zero floats, zero true-div ops) checks the exact 5-vertex reduction (Lemma 3) and `M = 2n + 1` cross-model equivalence (Lemma 2) using `Z3` (`QF_LIA` and `QF_LRA`) on 41 graph instances (empty graph, isolated vertices, `P_2`, `P_3`, `K_3`, `C_4`, `K_{1,3}`, `P_4`, diamond, twin-clique, and 18 random 3–5-vertex graphs): 123 Lemma 3 checks across discrete/closed/open models + 83 Lemma 2 checks (incl. `ℓ=0` and `closed != discrete` cases), plus a negative control verifying that omitting $L_0, R_0$ permits overhang (`|ρ'(0)|=2 != ℓ(0)=1` SAT) whereas the 5-vertex gadget forbids it (UNSAT).
- **Gate 1:** Checked `targets/`, `RESULTS.md`, OpenCitations for `ISAAC 2012` (`OC=3`, all orthogonal) and `JDA 2015` (`OC=11`, all 10 resolved DOIs orthogonal), and Google Search (`0` prior hits). Full Gate 2 pending.
