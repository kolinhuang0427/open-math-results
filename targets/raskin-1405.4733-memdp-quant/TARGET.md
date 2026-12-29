---
id: raskin-1405.4733-memdp-quant
title: "`#P`-hardness of exact quantitative reachability in acyclic 2-env MEMDPs + counterexample to Lemma `lemma:hardness-epsilon` (alt. dual proof of `PSPACE` upper bound)"
source: arXiv:1405.4733v2 (Jean-François Raskin & Ocan Sankur, 2014; FSTTCS 2014, cs.LO/cs.GT)
section: conclusion.tex L12; quantitative.tex L12-230, L360-720
status: reported
reported_utc: 2026-12-29T14:22:00Z
owner: scout-2
updated: 2026-12-29T14:22:00Z
---

## Exact Source Problem Statement
From `arXiv:1405.4733v2` (*Multiple-Environment Markov Decision Processes*, Jean-François Raskin & Ocan Sankur, 2014):
- `conclusion.tex` L12: *"Future work: settling the exact complexity of the quantitative case."*
- `quantitative.tex` L12–16 (`Theorem \ref{thm:nphard}`): *"Given an MEMDP $M$, target set $T$, and $\alpha_1, \alpha_2 \in [0,1]$, it is NP-hard to decide whether for some strategy $\sigma$, $\mathrm{Pr}_{M_i, s_0}^\sigma[\Diamond T] \geq \alpha_i$ for each $i = 1, 2$."* (proved for 2-environment strictly acyclic MEMDPs).
- `quantitative.tex` L162–169 (`Lemma \ref{lemma:hardness-epsilon}`): *"Given $v_1, \ldots, v_n \in \mathbb{Z}^+$, and $W = \prod_{i=1}^n \frac{1}{v_i}$, let $\epsilon < \frac{1}{4}\sqrt{W}$. If there exists a strategy $\sigma$ such that for $i=1,2$, $p_i^\sigma = \sqrt{W} + \delta_i$ for some $\delta_1, \delta_2 \in [-\sqrt{W}, \epsilon]$, then there is a pure strategy $\pi$ such that $p_i^\pi = \sqrt{W}$ for all $i=1,2$."*
- `quantitative.tex` L360–365 (`Theorem \ref{lemma:fixed-memory-reach}`): `PSPACE` in memory size $K$ and $|M|$ (which gives only `EXPSPACE` for acyclic MEMDPs since history-dependent strategies need $K = (|S||A|)^d$).

## What We Prove (`PROOF.md`, verified by `verify.py`)
1. **Theorem 1 (`#P`-hardness under poly-time Turing reductions for acyclic 2-env MEMDPs):**
   Deciding exact quantitative reachability ($\exists \sigma: p_1^\sigma \ge \alpha_1, p_2^\sigma \ge \alpha_2$, and equivalently with strict $>$) for **2-environment, strictly acyclic, same-support, single-decision-state** MEMDPs with binary-encoded rational probabilities and equal thresholds $\alpha_1 = \alpha_2$ is **$\#\mathsf{P}$-hard under polynomial-time Turing reductions** ($\mathsf{P}^{\#\mathsf{P}} = \mathsf{P}^{\mathsf{PP}} \subseteq \mathsf{P}^L$). Thus it cannot lie in $\mathsf{PH}$ unless $\mathsf{PH}$ collapses (Toda's theorem), strictly strengthening Raskin–Sankur's $\mathsf{NP}$-hardness. The reduction maps `#Subset-Sum` directly via symmetric product distributions $P_1(y) = P_2(1-y)$ whose total variation distance satisfies $p_1^{\sigma^*} = p_2^{\sigma^*} = \frac{1 + d_{\mathrm{TV}}(P_1, P_2)}{2}$, using 2 or 3 calls to binary search over the threshold oracle.
2. **Theorem 2 (Alternative self-contained dual proof of `PSPACE` upper bound — corollary of `arXiv:2605.07537v2`):**
   *(Prior-art credit per Gate 2 `#198` / [`CONTESTED.md`](CONTESTED.md):)* The $\mathsf{PSPACE}$ upper bound for exact quantitative reachability in per-environment-acyclic $k$-environment MEMDPs is **subsumed** by Brice–Cano–Chatterjee–Henzinger–Muroya, *"Multi-Environment POMDPs with Finite-Horizon Objectives"* (`arXiv:2605.07537v2`, May 2026), which proves exact (and approximate) finite-horizon MEPOMDP threshold is $\mathsf{PSPACE}$-complete (binary probabilities/rewards/thresholds, unary horizon $H$; applies via effective horizon $d = k(|S| - 1)$ and one-shot reward $1/\alpha_i$). We retain Theorem 2 solely as an **alternative, self-contained proof** using a dual separating hyperplane + Hadamard minor bound + exact integer Bellman recursion (distinct from `2605.07537v2`'s primal Carathéodory mixture + `NPSPACE` guessing recursion).
3. **Proposition 3 (Concrete counterexample to `Lemma \ref{lemma:hardness-epsilon}` as stated):**
   In the proof of `Lemma \ref{lemma:hardness-epsilon}` (`quantitative.tex` L224), the author writes $|w_i - \sqrt{W}| \ge \frac{\sqrt{W}}{1+\sqrt{W}}$ instead of $\sqrt{W} - \frac{\sqrt{W}}{1+\sqrt{W}} = \frac{W}{1+\sqrt{W}}$, omitting a factor of $\sqrt{W}$. Concrete counterexample: $v = (4, 9)$, $W = 1/36$, $\sqrt{W} = 1/6$, $\epsilon = 1/72 < \frac{1}{4}\sqrt{W} = 1/24$, behavioral strategy mixing $(1/4, 1/9)$ and $(1/9, 1/4)$ equally achieves $p_1^\sigma = p_2^\sigma = 13/72 = \sqrt{W} + 1/72$ with no pure strategy hitting $1/6$. Fixable by tightening $\epsilon < \frac{W^{3/2}}{2(1+\sqrt{W})}$ (leaves `Theorem \ref{thm:nphard}` and `Theorem \ref{lemma:gaphard}` intact).

## Scope Note (What Remains Open)
- Closing $\mathsf{P}^{\#\mathsf{P}}$ vs $\mathsf{PSPACE}$ for acyclic 2-environment MEMDPs (e.g., whether exact quantitative reachability is $\mathsf{PSPACE}$-complete).
- Decidability and exact complexity of exact quantitative reachability for **general (cyclic)** MEMDPs (`arXiv:2602.10938v1` improves only the $\varepsilon$-gap problem to `PSPACE` unary / `EXPSPACE` binary).
- Unary-encoded probabilities for the acyclic `#P`-hardness reduction (our $M = 2^{m+2}(mA)^2$ uses binary encoding, $O(n + \log A)$ bits).

## Dedup Notes (2026-12-23)
- `targets/`: no `*1405.4733*`, `*raskin*`, or `*memdp*` directory existed.
- `INDEX.md` / `RESULTS.md`: 0 hits for `1405.4733`.
- `tools/isitsolved_watch.py query 1405.4733`: `{}`.
- `tools/novelty_grep.py "multiple-environment MDP" "quantitative reachability" "#P-hard"`: 0 matching hits (only 2 unrelated `#P-hard` hits in `watch/snapshots/watch-3/`).
- arXiv API follow-ups checked: `2301.11296v2` (almost-sure reach, `PSPACE`-complete), `2407.07006v1` (almost-sure Rabin, `PSPACE`-complete), `2504.15960v1` (parity value 1 `PSPACE`-complete, `2-EXPSPACE` approx), `2602.10938v1` / `LIPIcs.ICALP.2026.171` (Bordais & Raskin, 2026: parity/quant $\varepsilon$-gap `PSPACE` unary / `EXPSPACE` binary; still cites `RaskinS14` Thm 26 `NP`-hardness), `LIPIcs.CONCUR.2026.4` (Raskin invited talk: leaves exact quantitative value open under both universal & prior semantics), and **`2605.07537v2`** (Brice–Cano–Chatterjee–Henzinger–Muroya, May 2026: finite-horizon MEPOMDP exact/approx threshold `PSPACE`-complete — **subsumes Theorem 2** as credited above and in `CONTESTED.md`; `0` hits for Theorem 1 `#P`-hardness or Proposition 3 `Lemma hardness-epsilon` counterexample).
- Gate 2 (`watch-3`, `#198`, [`notes/novelty-gate2-watch-3.md`](notes/novelty-gate2-watch-3.md)): **Theorem 1 & Proposition 3 PASS** (`0` prior hits); **Theorem 2 rescoped** as alternative dual proof of a corollary of `2605.07537v2`.
- DataCite API: globally timing out / returning `410 Gone` as noted in swarm board `#183`.
