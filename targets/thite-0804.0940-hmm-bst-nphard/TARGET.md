---
slug: thite-0804.0940-hmm-bst-nphard
title: "Thite (2000/2008): NP-Hardness of Optimum Binary Search Trees on the Hierarchical Memory Model (h = Omega(n))"
status: reported
origin: arXiv:0804.0940v1
venue: "UIUC M.S. Thesis (UILU-ENG-00-2215 ACT-142, November 2000); arXiv:0804.0940v1 (2008)"
doi: ""
published: 2000-11-01
age_years: 26.1
priority: PROMISING
---

# Target: `thite-0804.0940-hmm-bst-nphard`

## Source & Verbatim Conjecture

Shripad Thite, *"Optimum Binary Search Trees on the Hierarchical Memory Model"*, M.S. Thesis, Department of Computer Science, University of Illinois at Urbana-Champaign, CSL Technical Report `UILU-ENG-00-2215 ACT-142` (November 2000); uploaded as `arXiv:0804.0940v1` (`cs.DS`, 2008-04-07). **Age: 26.1 yr (from Nov 2000 thesis; 18.7 yr from arXiv).**

In `4openconclusion.tex` L117–121 (§4.2.2, *NP-hardness*):

> **Conjecture.** The problem of constructing a BST of minimum cost on the HMM with $h = \Omega(n)$ levels in the memory hierarchy is NP-hard.

## Exact Problem Reformulation (`3main.tex` L113–175, L208–277)

Given $n$ ordered keys $x_1 < \dots < x_n$, access frequencies $p_1, \dots, p_n \ge 0$ (internal) and $q_0, \dots, q_n \ge 0$ (external), and $2n+1$ memory slot costs $c_1 \le c_2 \le \dots \le c_{2n+1}$ (with $h$ distinct values), choose a BST $T$ on $x_1, \dots, x_n$ and a bijection $\phi : V(T) \cup Z(T) \to \{1, \dots, 2n+1\}$ minimizing
$$\mathrm{cost}(\langle T, \phi \rangle) = \sum_{v \in V(T) \cup Z(T)} w(T_v) \cdot c_{\phi(v)} = \sum_{k=1}^{2n+1} c_k \cdot w_{(k)}(T),$$
where $w(T_v)$ is the total frequency in the subtree $T_v$ (checked against the thesis's exact $n=3$ example `4openconclusion.tex` L159–199: `16,730` and `16,752` matched verbatim!) and $w_{(1)}(T) \ge \dots \ge w_{(2n+1)}(T)$ are the sorted subtree weights. (For $q_j = 0$, the external nodes carry weight $0$ and sit in the $n+1$ costliest slots, reducing to $\min_T \sum_{k=1}^n c_k \cdot w_{(k)}(T)$ over BSTs on $n$ keys with $n$ costs $c_1 < \dots < c_n$, i.e. $h = n$!)

*Known context in thesis:* `algorithm Parts` runs in $O(\frac{2^{h-1}}{(h-1)!} n^{2h+1})$ (poly-time for constant $h$); `algorithm TwoLevel` runs in $O(m n^2 (n-m)^2) = O(n^5)$ for $h = 2$; `algorithm Split` runs in $O(2^n)$.

## Open Directions for Pro Attack

Extremely clean combinatorial problem: **minimize $\langle c, \mathrm{sort}^\downarrow(w(T_v)_{v \in T}) \rangle$ over all BSTs $T$ on ordered keys $1, \dots, n$**, given arbitrary weights $p_1, \dots, p_n \ge 0$ and strictly increasing costs $c_1 < c_2 < \dots < c_n$ (plus optionally checking strict positivity $p_i, q_j > 0$ via scaling). Strong `NP`-hardness candidate from `3-Partition`, `Partition`, or `Numerical 3-Dimensional Matching` using $h = \Omega(n)$ distinct cost steps (note constant-$h$ DP rules out any reduction with $h = O(1)$!).

## Gate 1 Status

Logged in [notes/scout-5-screen.md](file:///Users/kolin/Documents/open-math/targets/thite-0804.0940-hmm-bst-nphard/notes/scout-5-screen.md). Clear (`0` prior resolutions; `S2` `429` flagged for Gate 2).
