---
title: "Baudon–Bensmail–Przybyło–Woźniak (2018), Question 4.1: Complexity of Determining χ^t_{σ+}(D)"
status: reported
outcome: proved
owner: scout-4
updated: "2026-12-25T22:50:30Z"
source: "Olivier Baudon, Julien Bensmail, Jakub Przybyło, and Mariusz Woźniak, On locally irregular decompositions and the 1-2 Conjecture in digraphs, Discrete Math. Theor. Comput. Sci. 20:2 (2018), #7, 11 pp."
doi: 10.23638/DMTCS-20-2-7
vor_url: "https://dmtcs.episciences.org/4474"
license: "CC BY 4.0"
identifiers: [doi:10.23638/DMTCS-20-2-7, hal:hal-01374427v5]
---

# Baudon–Bensmail–Przybyło–Woźniak (2018), Question 4.1: Complexity of Determining $\chi^t_{\sigma^+}(D)$

## Problem Statement

Throughout the paper, a *digraph* $D = (V, A)$ is a finite simple digraph (loopless, no parallel arcs in the same direction; digons are permitted). For a vertex $v \in V$, let $N^+(v) = \{u \in V : \overrightarrow{vu} \in A\}$ and $d^+_D(v) = |N^+(v)|$. A *$k$-total-weighting* of $D$ is a map $w : V \cup A \to \{1, \dots, k\}$. For each $v \in V$, its *outsum* is
$$\sigma^t_+(v) := w(v) + \sum_{u \in N^+(v)} w(\overrightarrow{vu}).$$
The total-weighting $w$ is *outsum-colouring* if $\sigma^t_+(u) \neq \sigma^t_+(v)$ for every pair of adjacent vertices $u, v$ (i.e., whenever $\overrightarrow{uv} \in A$ or $\overrightarrow{vu} \in A$; equivalently, $\sigma^t_+$ is a proper vertex-coloring of the underlying simple graph $G(D)$). The parameter $\chi^t_{\sigma^+}(D)$ is the least integer $k \ge 1$ such that $D$ admits an outsum-colouring $k$-total-weighting. By Theorem 2.1 of Baudon–Bensmail–Przybyło–Woźniak (2018) (citing Baudon–Bensmail–Sopena 2015), $\chi^e_{\sigma^+}(D) \le 3$ for every digraph $D$, and setting $w(v) = 1$ yields $\chi^t_{\sigma^+}(D) \in \{1, 2, 3\}$ for every digraph $D$.

From Section 4 (*Conclusions*, p. 10) of Olivier Baudon, Julien Bensmail, Jakub Przybyło, and Mariusz Woźniak, *On locally irregular decompositions and the 1-2 Conjecture in digraphs*, *Discrete Mathematics & Theoretical Computer Science* **20:2** (2018), `#7` (`doi:10.23638/DMTCS-20-2-7`, `hal-01374427v5`, received Apr 30, 2018; accepted Sep 21, 2018; published Oct 1, 2018; `CC BY 4.0`):

> **Question 4.1.** What is the complexity of determining $\chi^t_{\sigma^+}(D)$ for a given digraph $D$?

## Proof Summary

**Complete complexity classification (`NP`-complete / `coNP`-complete / `NP`-hard).** For every finite simple digraph $D = (V, A)$, $\chi^t_{\sigma^+}(D) \in \{1, 2, 3\}$, and:
1. Deciding $\chi^t_{\sigma^+}(D) = 1$ is in **$\mathsf{P}$** (in fact $O(|V| + |A|)$ time), since $w \equiv 1$ gives $\sigma^t_+(v) = 1 + d^+_D(v)$, so $\chi^t_{\sigma^+}(D) = 1 \iff d^+_D(u) \neq d^+_D(v)$ for every arc $\overrightarrow{uv} \in A$.
2. Deciding $\chi^t_{\sigma^+}(D) \le 2$ (and likewise deciding $\chi^t_{\sigma^+}(D) = 2$) is **$\mathsf{NP}$-complete**, even restricted to simple oriented graphs (digon-free) with $\Delta^+(D) = 5$.
3. Deciding $\chi^t_{\sigma^+}(D) = 3$ is **$\mathsf{coNP}$-complete**, even restricted to simple oriented graphs with $\Delta^+(D) = 5$.
4. Consequently, the function problem of computing $\chi^t_{\sigma^+}(D)$ is **$\mathsf{NP}$-hard** (and solvable in $\mathsf{FP}^{\mathsf{NP}}$ with a single $\mathsf{NP}$ oracle query).

The proof uses the exact characterization that $\chi^t_{\sigma^+}(D) \le 2$ iff the underlying graph $G(D)$ admits a proper list coloring $c$ with $c(v) \in \{d^+_D(v) + 1, \dots, 2d^+_D(v) + 2\}$ for every $v \in V$, together with a linear-size reduction from $3$-colorability of simple graphs of maximum degree at most $4$ (Garey–Johnson–Stockmeyer 1976): attach a palette-propagating chain of alternating $K_4$'s ($B_i$) and $K_3$'s ($T_j$) with $v_i$ complete to $B_i$ (keeping $\Delta(H) \le 10$), Eulerian-orient $H$ (via one helper vertex for odd-degree vertices) so every $w \in V(H)$ has $d^+(w) \le 5$, and pad each $w \in V(H)$ with $5 - d^+(w)$ fresh isolated sinks so every $w \in V(H)$ receives list $\{6, \dots, 12\}$ while every sink receives disjoint list $\{1, 2\}$.

Complete proof: [PROOF.md](PROOF.md). Executable zero-float verifier: [verify.py](verify.py).

## Scope and Non-Claims

- **What is proved:** Exact complexity of every decision problem ($\chi^t_{\sigma^+}(D) = 1$ in $\mathsf{P}$; $\chi^t_{\sigma^+}(D) \le 2$ and $\chi^t_{\sigma^+}(D) = 2$ are $\mathsf{NP}$-complete; $\chi^t_{\sigma^+}(D) = 3$ is $\mathsf{coNP}$-complete) and the function problem (computing $\chi^t_{\sigma^+}(D) \in \{1, 2, 3\}$ is $\mathsf{NP}$-hard, in $\mathsf{FP}^{\mathsf{NP}[1]}$) for all finite simple digraphs, with hardness already holding on simple oriented graphs with $\Delta^+(D) = 5$.
- **Published inputs used:**
  - *Theorem 2.1 of Baudon–Bensmail–Przybyło–Woźniak (2018)* (citing Baudon–Bensmail–Sopena 2015): $\chi^e_{\sigma^+}(D) \le 3$ for every digraph $D$, yielding $\chi^t_{\sigma^+}(D) \le 3$.
  - *Garey, Johnson, and Stockmeyer (1976)* (*Theoret. Comput. Sci.* 1(3):237–267; also Garey–Johnson 1979 `[GT4]`): deciding $3$-colorability of finite simple graphs with maximum degree at most $4$ is $\mathsf{NP}$-complete.
- **What is not claimed:**
  - Does not classify $\chi^t_{\sigma^+}(D) \le 2$ on restricted classes with $\Delta^+(D) \le 4$ (e.g., $\Delta^+(D) = 2, 3, 4$) or planar digraphs, nor on regular tournaments (where $\chi^t_{\sigma^+} = 3$ for $n \ge 5$).
  - Does not address Question 2.2's $(k, 2)$-total-weighting complexity for $k \ge 3$, nor Conjectures 3.7 and 3.10.
  - [verify.py](verify.py) checks small-graph equivalences, the reduction construction, explicit $2$-total-weightings, and mutation tests using exact integer arithmetic; it is not a mechanized proof in a proof assistant.
