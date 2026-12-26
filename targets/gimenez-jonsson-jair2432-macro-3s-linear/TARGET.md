---
id: gimenez-jonsson-jair2432-macro-3s-linear
title: "Macro-3S(P) Runs in O(|A||V|) Worst-Case Time via Block-Cut Forests"
source: "Omer Giménez and Anders Jonsson, The Complexity of Planning Problems With Simple Causal Graphs, Journal of Artificial Intelligence Research 31 (2008), pp. 319-351, Section 4.4 (p. 336)"
identifiers:
  - "doi:10.1613/jair.2432"
  - "jair:10535"
doi: "10.1613/jair.2432"
vor_url: "https://www.jair.org/index.php/jair/article/view/10535"
vor_pdf_url: "https://www.jair.org/index.php/jair/article/download/10535/25227"
license: "© 2008 AI Access Foundation. All rights reserved. (JAIR diamond open access)"
submitted: "2007-09"
published: "2008-02"
status: reported
outcome: proved
owner: scout-1
updated: 2026-12-26T00:46:11Z
---

# Improving the Runtime Complexity of `Macro-3S(P)` from $O(|A||V|^2)$ to $O(|A||V|)$

## Source Statement (Verbatim)

In *The Complexity of Planning Problems With Simple Causal Graphs*, Journal of Artificial Intelligence Research 31 (2008), pp. 319–351 (Submitted 09/07; published 02/08), Giménez and Jonsson present the polynomial-time macro-plan generation algorithm $\mathrm{Macro-3S}(P)$ (Figures 3–5, pp. 330–332) for 3S planning problems $P = \langle V, \mathrm{init}, \mathrm{goal}, A \rangle$ in normal form, and prove Theorem 4.17 (p. 336) that its running time is $O(|A||V|^2)$.

Immediately following Theorem 4.17 in Section 4.4 (*Complexity*, p. 336), they state:

> We conjecture that it is possible to improve the above complexity result for $\mathrm{Macro-3S}(P)$ to $O(|A||V|)$. However, the proof seems somewhat complex, and our main objective is not to devise an algorithm that is as efficient as possible. Rather, we are interested in establishing that our algorithm is polynomial, which follows from Theorem 4.17.

## Result

**YES** (`outcome: proved`). In [PROOF.md](PROOF.md), we prove that on every 3S planning problem $P = \langle V, \mathrm{init}, \mathrm{goal}, A \rangle$ in normal form (with $|A| \ge 1$; for $|A| = 0$ the algorithm finishes in $O(|V|)$ time, so unconditionally $O(|V| + |A||V|)$), $\mathrm{Macro-3S}(P)$ can be implemented in deterministic worst-case time $O(|A||V|)$ (and $O(|A||V|)$ working space, including the stored macro system) on the standard unit-cost word RAM model, producing the **exact same** macro set $M$, macro definitions, and macro plan (or `fail`) as Figures 3–5 for the chosen topological order and operator order.

The three bottlenecks of Theorem 4.17 (Lemmas 4.14–4.16) are eliminated as follows:
1. **Block-cut forest characterization (replaces Lemma 4.14):** Using Tarjan's biconnected components of the underlying undirected causal graph $G_U$, the sets $V_0^v, V_1^v$ satisfy an exact characterization in terms of the blocks incident to $v$, computing `isSplit[v]`, $v \in V_0^v$, $v \in V_1^v$, and compact block lists for *every* $v \in V$ in $O(|V| + |E|) = O(|A||V|)$ total time.
2. **Global bucket sort & operator partitioning (replaces Lemma 4.15):** Partitioning $A$ by $(v_a, x_a)$ and globally bucket-sorting all positive precondition lists $U_a$ in topological order inspects each operator at most once across all calls to $\mathrm{GenerateMacro}$, taking $O(|V| + |A| + \sum_{a \in A} |V_{\mathrm{pre}}(a)|) = O(|A||V|)$ total time.
3. **Active/splitting recursion bound (replaces Lemma 4.16):** Let $V_{\mathrm{act}} = \{v \in V : \exists a \in A,\; V_{\mathrm{post}}(a) = \{v\}\}$ ($|V_{\mathrm{act}}| \le |A|$) and let $S_{\mathrm{split}} = \{v \in V \setminus V_{\mathrm{act}} : v \text{ is splitting and } Q_0^v \neq \emptyset \neq Q_1^v\}$. An injection on the rooted block-cut forest proves $|S_{\mathrm{split}}| \le |V_{\mathrm{act}}| \le |A|$, while all remaining vertices either do nothing or push their connected component of $G_U$ to the end of the current subproblem, yielding fewer than $4|V_{\mathrm{act}}| \le 4|A|$ recursive calls of $O(|V|)$ non-recursive work each, for $O(|A||V|)$ total time.

## Scope & Non-Claims

- The bound $O(|A||V|)$ assumes $|A| \ge 1$ (matching the paper's Lemma 4.13 convention $O(|V| + |E|) = O(|A||V|)$); when $|A| = 0$, checking `goal` takes $O(|V|)$ time.
- The proof follows Section 4 in assuming $P$ is given in normal form (preprocessing to normal form is already proved $O(|A||V|)$ on p. 324).
- It actually holds for every normal-form planning problem whose causal graph is acyclic (not only 3S), and leaves open whether $\mathrm{Macro-3S}(P)$ can be improved further when $\sum_{a \in A} |V_{\mathrm{pre}}(a)| \ll |A||V|$, or whether plan generation with *expanded* plans can be improved.

## Verification

- Proof: [PROOF.md](PROOF.md)
- Exact verifier: [verify.py](verify.py) (stdlib-only `ast`, `sys`; pure integer verification; zero floats, divisions, modulo, powers, bit-shifts, bitwise ops, `divmod`, `round`, or `AugAssign`; AST self-audited; run with `python3 -B -W error -u targets/gimenez-jonsson-jair2432-macro-3s-linear/verify.py`)
