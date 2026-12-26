---
slug: gimenez-jonsson-jair2742-chain-cg-k34
title: "NP-Hardness of Plan Existence over Chain Causal Graphs with Domain Size 4"
status: reported
outcome: proved
owner: scout-3
updated: "2026-12-26T23:03:46Z"
source: "Omer Gimenez and Anders Jonsson, Planning over Chain Causal Graphs for Variables with Domains of Size 5 Is NP-Hard, Journal of Artificial Intelligence Research 34 (2009), 675-706, Table 1 (p. 676) and Section 6 (p. 697)"
doi: "10.1613/jair.2742"
vor_url: "https://www.jair.org/index.php/jair/article/view/10601"
vor_pdf_url: "https://www.jair.org/index.php/jair/article/download/10601/25360"
vor_pdf_sha256: "d1ff65c47bd0bc236f3cbf8c3222a3d7daeca28c425f5bd2f008642861afb4c6"
vor_pdf_pages: 32
vor_pdf_bytes: 606565
license: "JAIR open-access diamond VoR (PDF p. 1 copyright notice: 2009 AI Access Foundation; all rights reserved)"
identifiers: ["doi:10.1613/jair.2742", "jair:10601/25360"]
tags: ["automated-planning", "causal-graphs", "complexity-dichotomy", "chain-causal-graphs", "np-hardness", "diamond-oa"]
---

# $\mathsf{NP}$-Hardness of Plan Existence over Chain Causal Graphs with Domain Size 4 ($\mathcal{C}_n^4$; Giménez & Jonsson, *JAIR* 2009)

- **Source:** Omer Giménez and Anders Jonsson, *Planning over Chain Causal Graphs for Variables with Domains of Size 5 Is NP-Hard*, *Journal of Artificial Intelligence Research* **34** (2009), 675–706 (submitted 11/08; published 04/09; age `17.7` years as of Dec 2026), Table 1 (p. 676 / PDF p. 2) and §6 (p. 697 / PDF p. 23).
- **PDF checked (publisher VoR):** `32` pages (matching `pp. 675–706`), `606,565` bytes, SHA-256 `d1ff65c47bd0bc236f3cbf8c3222a3d7daeca28c425f5bd2f008642861afb4c6`, zero errata on publisher page.

## Verbatim Problem Statement

**Abstract & Table 1** (pp. 675–676 / PDF pp. 1–2):
> "In particular, we show that plan existence for $\mathcal{C}_n^k$ is NP-hard for $k \ge 5$ by reduction from CNF-SAT. Here, $k$ denotes the upper bound on the size of the state variable domains. Our result reduces the complexity gap for the class $\mathcal{C}_n^k$ to cases $k = 3$ and $k = 4$ only, since $\mathcal{C}_n^2$ is known to be tractable."

**§6 Discussion** (p. 697 / PDF p. 23):
> "What can be said about the intermediate cases, namely $\mathcal{C}_n^k$ for $k \in \{3, 4\}$? ... On one hand, it seems likely to us that plan existence for $\mathcal{C}_n^4$ is also NP-hard. Our reduction for $\mathcal{C}_n^5$ only uses one type of state variable whose domain is larger than 4, namely $v_{ij}^2$. Finding a reduction for $\mathcal{C}_n^4$ seems possible, although it will likely be difficult since the available options become increasingly restricted as the state variable domains get smaller. In particular, we tried but failed to find a reduction for $\mathcal{C}_n^4$."

Here $\mathcal{C}_n^k$ denotes the class of finite-domain $\mathrm{SAS}^+$ planning tasks with unary operators, causal graph a directed path on $n$ variables, and every variable domain of size at most $k$. Plan existence for $\mathcal{C}_n^2$ is in $\mathsf{P}$ (Brafman & Domshlak, *JAIR* 2003); plan existence for $\mathcal{C}_n^k$ ($k \ge 5$) is $\mathsf{NP}$-hard (and in $\mathsf{EXP}$, since plans can have exponential length; Giménez & Jonsson 2009).

## Result

**Proved for $k = 4$ ($\mathcal{C}_n^4$ plan existence is $\mathsf{NP}$-hard; $k = 3$ remains open)** — complete self-contained proof in [PROOF.md](PROOF.md), verified computationally by [verify.py](verify.py).

1. **Theorem 1 ($\mathcal{C}_n^4$ is $\mathsf{NP}$-hard):** Via a polynomial-time reduction $P_4(F)$ from $\mathrm{CNF\text{-}SAT}$ ($n \ge 1, m \ge 1$), every variable has domain size $\le 4$, every operator is unary with $\mathrm{pre}(v) \ne \mathrm{post}(v)$, and the causal graph is strictly a directed path of $N \le 11mn + 8n + 2 = O(mn)$ variables and at most $9N = O(mn)$ operators (`Var7` achieves the maximum $9$ operators). Each Boolean variable $x_j$ is encoded as a **length-$4$ non-stuttering trajectory block** $N[0] = (0, 1, 0, 1)$, $N[1] = (0, 1, 2, 1)$ over $\{0, 1, 2\}$ ($T = 4n$ exact lockstep steps enforced by length-$(4n-1)$ binary ladders and Lemma 1), while value $3$ carries a $1$-hot unsatisfied-clause token shifted backward by one full block across a $9$-variable transducer cycle (`Var1`–`Var9`), paired with literal killers (`Kill0`, `Kill1`), a goal-driven injector (`Inject`), and a final blocker (`Block`). Whenever $F$ is satisfiable, $P_4(F)$ admits an explicit plan of length $4n(N - 4n + 1) = O(mn^2)$, so bounded/polynomial-length plan existence for $\mathcal{C}_n^4$ is $\mathsf{NP}$-complete.
2. **Theorem 2 (Rank-1 Rectangle Obstruction for $\mathcal{C}_n^3$):** Every variable with $|D(w)| \le 3$ satisfying Lemma 1's no-length-2-path lockstep condition has rank-$1$ Cartesian-rectangle transition graphs $G_w(z) = S_w(z) \times T_w(z)$, decoupling outputs into a memoryless radius-$1/2$ product transducer (and among all $12^3 = 1728$ triples on $\{0, 1, 2\}$, the only $12$ total deterministic rules are permutations of $y_t = x_t$ or $y_t = x_{t+1}$). Thus $k = 4$ — the smallest domain admitting disjoint pairs $|S_z| = |T_z| = 2$ — is the sharp threshold for stateful exact-lockstep reductions, leaving $k = 3$ **open**.

## Verification Baseline

[verify.py](verify.py) is a zero-float, pure-integer script with an internal AST self-audit (zero division, modulo, powers, shifts, or bitwise ops) verifying:
- exact $\mathcal{C}_N^4$ structural invariants, initial blockage, no-length-2-path property, and max operator degree $\le 9$ across all $17$ DTG types;
- complete $4 \times 4$ chunk-transition tables for all $13$ clause transducer templates (certifying Lemma 4 for all $n \ge 1$);
- exact lockstep formula evaluation and step-by-step execution of explicit length-$4n(N - 4n + 1)$ $\mathrm{SAS}^+$ plans on $9$ SAT/UNSAT CNF formulas ($n = 1, \dots, 4$);
- unconstrained full-state-space $\mathrm{SAS}^+$ BFS (zero lockstep assumption) on $5$ $n = 1$ instances (up to $21{,}890$ reachable states on $(x_1) \wedge (\neg x_1)$) and ladder-wrapped mini-BFS checks across all $13$ transducer types;
- exhaustive verification of Theorem 2 ($12$ rank-$1$ rectangles and $12$ trivial total deterministic rules on $k = 3$).

Command:
```text
.venv/bin/python -B -W error -u targets/gimenez-jonsson-jair2742-chain-cg-k34/verify.py
```
Exit code: `0`. Verbatim stdout:
```text
AST_SELF_AUDIT=PASS nodes=6843 imports=['ast', 'collections.deque', 'itertools', 'sys'] bad=[] | DTGS=17 MAX_OPS=9 CHUNKS=13 | FORMULAS=9 SAT_PLANS=4 | BFS_N1=5 MAX_STATES=21890 MINI_BFS=13 | K3_RECTS=12 K3_DET=12 | ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- **Resolved:** Plan existence for $\mathcal{C}_n^4$ is $\mathsf{NP}$-hard (closing the $k = 4$ entry of Table 1 p. 676 and §6 p. 697 of Giménez & Jonsson, *JAIR* **34**, 2009), and bounded/polynomial-length plan existence for $\mathcal{C}_n^4$ is $\mathsf{NP}$-complete.
- **Not resolved:** Does **not** place unrestricted $\mathcal{C}_n^4$ plan existence in $\mathsf{NP}$ or prove $\mathsf{PSPACE}$-completeness (the general upper bound remains $\mathsf{EXP}$ / $\mathsf{PSPACE}$ as in Giménez & Jonsson 2009; macro-plan generation for $k = 4$ is not addressed). Does **not** settle $\mathcal{C}_n^3$ ($k = 3$ remains **open**, with Theorem 2 identifying the exact-lockstep Rank-1 Rectangle Obstruction).
- **Disclaimer:** This proof has not been externally peer-reviewed and has not been formalized in Lean 4.
