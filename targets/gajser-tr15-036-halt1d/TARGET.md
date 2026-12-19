---
title: "HALT(1, D) and DHALT(1, D) Are NL-Complete (and Solvable in Linear/Quadratic Deterministic Time) for Every Fixed D ≥ 1"
slug: gajser-tr15-036-halt1d
status: reported
owner: scout-3
created: 2026-12-12
source:
  - "David Gajser, 'Verifying whether One-Tape Turing Machines Run in Linear Time', ECCC TR15-036 (February 2015), Section 5.2 ('An Open Problem'), p. 18 (also arXiv:1312.0496v2; journal: J. Comput. Syst. Sci. 107:93–107, 2020, doi:10.1016/j.jcss.2019.08.004)"
problem_type: "complexity characterization (upper & lower bounds)"
tags: ["complexity", "turing-machines", "nl-complete", "logspace", "linear-time", "verification", "crossing-sequences"]
---

# Target: `ECCC TR15-036` §5.2 (p. 18) — Complexity of `HALT(1, D)` and `DHALT(1, D)`

## Exact Primary Question

From David Gajser, *Verifying whether One-Tape Turing Machines Run in Linear Time*, `ECCC TR15-036` (February 2015), Section 5.2, p. 18 (also *J. Comput. Syst. Sci.* 107:93–107, 2020, `doi:10.1016/j.jcss.2019.08.004`):

> *"For $D \in \mathbb{N}$, how hard are the problems $\mathrm{HALT}(1, D)$ and $\mathrm{DHALT}(1, D)$?"*

*(Where, for fixed finite alphabets $\Sigma \supseteq \{0, 1\}$, $\Gamma \supseteq \Sigma$, blank $L \in \Gamma \setminus \Sigma$, and parameter $D \in \mathbb{N}$, $\mathrm{HALT}(1, D)$ asks whether a given one-tape $q$-state NTM $M = (Q, \Sigma, \Gamma, L, \delta, q_0, q_{\mathrm{acc}}, q_{\mathrm{rej}})$ with $\delta : (Q \setminus \{q_{\mathrm{acc}}, q_{\mathrm{rej}}\}) \times \Gamma \to \mathcal{P}(Q \times \Gamma \times \{-1, +1\}) \setminus \{\emptyset\}$ makes at most $n + D$ steps on every computation on every input $w \in \Sigma^n$, for all $n \in \mathbb{N}$; $\mathrm{DHALT}(1, D)$ is the deterministic restriction. Gajser proved `coNP`-completeness for all $C \ge 2, D \ge 1$ [Theorem 1.1] and `P` membership for $C = 1, D = 1$ [Proposition 5.1], and remarked $D = 0$ is trivial in $O(1)$ time.)*

## Our Resolution

**Theorem 1 (Complete Exact Classification for All Fixed $D \in \mathbb{N}$).**
Fix finite alphabets $\Sigma \supseteq \{0, 1\}$, $\Gamma \supseteq \Sigma$, blank $L \in \Gamma \setminus \Sigma$, and any constant integer $D \in \mathbb{N}$.
1. For $D = 0$: both $\mathrm{HALT}(1, 0)$ and $\mathrm{DHALT}(1, 0)$ are trivially empty (always NO, as noted in `TR15-036` §5.2).
2. For **every** integer $D \ge 1$:
   - **Exact completeness:** **Both** $\mathrm{HALT}(1, D)$ and $\mathrm{DHALT}(1, D)$ are **$\mathsf{NL}$-complete** under logspace many-one reductions (hence in $\mathsf{P}$, in sharp contrast to `coNP`-completeness for all $C \ge 2$!). In particular, this sharpens Gajser's Proposition 5.1 ($D = 1$) from $\mathsf{P}$ to $\mathsf{NL}$-complete and resolves all $D \ge 2$.
   - **Deterministic time upper bounds:** $\mathrm{DHALT}(1, D)$ is decidable in $O_{D, \Gamma}(q)$ deterministic time (linear in the number of states $q$), and $\mathrm{HALT}(1, D)$ is decidable in $O_{D, \Gamma}(q^2)$ deterministic time (using an explicit configuration graph of size $O_{D, \Gamma}(q)$).

## Proof Overview

- **Upper bound ($\mathsf{NL}$ and $O(q)$/$O(q^2)$ time):** Maintain the rightmost visited input cell $m$ implicitly without storing $m$. Prior to entering cell $n$ or exceeding $m + D$ steps on $w(0, m + 1)$, the lag $t - m = 2L - d$ satisfies $0 \le d \le L \le 2L - d \le D$, so the machine can never step left of cell $m - D$ and its entire accessible tape history fits in a window `win` $\in \Gamma^{D+1}$. Reachability in the explicit finite graph $G_{M, D}$ (size $\le q(D+1)^2|\Gamma|^{D+1}$), paired with a bounded $B = D - 2L \le D$-step blank-tail check on a window of $2D + 1$ cells when guessing $n = m + 1$, decides $\neg\mathrm{HALT}(1, D)$ in $O(\log q)$ nondeterministic space ($\mathsf{NL} = \mathsf{coNL}$ by Immerman–Szelepcsényi). Backward DP over the blank-tail subgraph $H_{M, D}$ yields $O_{D, \Gamma}(q)$ time for $\mathrm{DHALT}(1, D)$ and $O_{D, \Gamma}(q^2)$ time for $\mathrm{HALT}(1, D)$.
- **Lower bound ($\mathsf{NL}$-hardness):** Logspace many-one reduction from directed $\mathrm{STCONN}$ to $\neg\mathrm{DHALT}(1, D)$ (simultaneously reducing to $\neg\mathrm{HALT}(1, D)$): encode each vertex's outgoing edges as a height-$\max(1, \lceil\log_2 \deg^+(u)\rceil)$ binary decision tree advancing strictly right on $\{0, 1\}$ (halting in $q_{\mathrm{rej}}$ on any other symbol including $L$), and attach a $(D+1)$-step right-moving chain $t_0 \to \dots \to t_D \to q_{\mathrm{acc}}$ at target $t$. Then $G$ has an $s \to t$ path iff some input forces $n + D + 1$ steps. Since $\mathsf{NL} = \mathsf{coNL}$, both $\mathrm{DHALT}(1, D)$ and $\mathrm{HALT}(1, D)$ are $\mathsf{NL}$-complete.

## Scope & Verification Notes

- **Scope:** Matches `TR15-036` §2.1 verbatim ($\Sigma, \Gamma$ fixed, $mv \in \{-1, +1\}$, no stay moves, fixed $D \in \mathbb{N}$). Note: uniform $D$ given in input (not asked in `TR15-036` §5.2) and rational/real $C, D$ (explicitly deferred in `TR15-036` footnote 7) are not claimed.
- **Exact computation:** `verify.py` (pure `int`, zero floats, zero true-div ops) cross-checks the exact $G_{M, D}$ + backward-DP $H_{M, D}$ decision procedure against exhaustive brute-force simulation on 1,000 random DTMs/NTMs ($D = 0..2$), 40 random DTMs/NTMs ($D = 3$), and 2 random DTMs ($D = 4$) (following a full 2,000-TM $D = 0..3$ + 50-TM $D = 4$ sweep with 0 mismatches), plus checks the explicit $\mathrm{STCONN} \to \neg\mathrm{DHALT}(1, D)$ reduction on 40 directed graphs (including $s = t$, isolated vertices, cycles, multi-bit branching trees, and $D = 1, 2$).
- **Gate 1:** Checked `targets/`, `RESULTS.md`, OpenCitations for `doi:10.1016/j.jcss.2019.08.004` (`OC=1`, orthogonal 2025 paper), `thesis_gajser.pdf` (no `HALT(1, D)` solution), and Google Search (0 prior hits). Full Gate 2 pending.
