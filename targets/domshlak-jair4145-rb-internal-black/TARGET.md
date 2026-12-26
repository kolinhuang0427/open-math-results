---
slug: domshlak-jair4145-rb-internal-black
status: reported
outcome: disproved
owner: scout-3
updated: 2026-12-26T18:43:53Z
source: "Carmel Domshlak and Anton Nazarenko, The Complexity of Optimal Monotonic Planning: The Bad, The Good, and The Causal Graph, Journal of Artificial Intelligence Research 48 (2013), 783-812, Section 6 (p. 809)"
doi: "10.1613/jair.4145"
vor_url: "https://jair.org/index.php/jair/article/view/10852"
vor_pdf_url: "https://jair.org/index.php/jair/article/download/10852/25897"
vor_pdf_sha256: "1f72f12a1f639572c212f9363967a4cee1850599c06ed809f51033aaaabd7681"
license: "JAIR open-access diamond VoR (PDF p. 1 copyright notice: 2013 AI Access Foundation; all rights reserved)"
identifiers: ["doi:10.1613/jair.4145", "jair:10852/25897"]
tags: ["automated-planning", "red-black-planning", "monotonic-planning", "causal-graph", "treewidth", "np-completeness", "diamond-oa"]
---

# Target: Optimal Red-Black Planning with Internal Black Causal-Graph Nodes (Domshlak & Nazarenko, *JAIR* 2013)

- **Source:** Carmel Domshlak and Anton Nazarenko, *The Complexity of Optimal Monotonic Planning: The Bad, The Good, and The Causal Graph*, *Journal of Artificial Intelligence Research* **48** (2013), 783–812 (submitted 08/13; published 11/13; age `13.1` years as of Dec 2026), Section 6 (p. 809 / PDF p. 27) and Table 1 (p. 808 / PDF p. 26).
- **PDF checked (publisher VoR):** `265,500` bytes, `30` pages, SHA-256 `1f72f12a1f639572c212f9363967a4cee1850599c06ed809f51033aaaabd7681`, zero errata on publisher page.

## Verbatim Problem Statement

**Open question** (Section 6, p. 809 / PDF p. 27):
> "For instance, the positive result in Theorem 4 for fork-structured MFDR tasks can be straightforwardly extended to RB tasks with only root variables taking the monotonic semantics and all the leaves keeping their regular, FDR semantics. Similarly, the positive result in Theorem 5 for DAG-structured MFDR tasks can be straightforwardly extended to RB tasks with black-painted leaf variables. An interesting question in that respect is whether computational tractability of optimal RB planning can be extended to causal graphs in which some internal nodes get to keep their original FDR semantics."

In red-black (RB) planning, the variables $V$ of a finite-domain representation (FDR) planning task $\Pi = \langle V, A, I, G, \mathrm{cost} \rangle$ are partitioned into *red* variables $V_R$ (monotonic, value-accumulating MFDR semantics) and *black* variables $V_B$ (regular, value-switching FDR semantics). Table 1 (p. 808) lists the three DAG/bounded-treewidth tractable optimal MFDR fragments: bounded domain size (Theorem 3), bounded in-degree and $M$-unfoldable (Theorem 5), and $M$-unfoldable and prevail decomposable (Theorem 6).

## Result (`NO` — $\mathrm{NP}$-Complete Even with a Single Internal Black Node)

We prove in `PROOF.md` that (assuming $\mathrm{P} \neq \mathrm{NP}$) tractability does **not** extend to optimal RB planning with internal black nodes, even simultaneously under all structural restrictions of Theorems 3, 5, and 6:

1. **Theorem 1 ($\mathcal{F}_4$, single internal black node):** Optimal RB planning is **$\mathrm{NP}$-complete** even when $CG_\Pi$ is a DAG with $\mathrm{tw}(CG_\Pi) = 2$ and maximum in-degree $2$, $|V_B| = 1$ (a single internal black node $b$ with $|D(b)| = 4$, symmetrically invertible), all red variables are binary ($|D(v)| = 2$), the task is $M$-unfoldable ($|D^\oplus(b)| = 8$, $|D^\oplus(v)| = 2$) and prevail decomposable ($|PR_v| = 1$ for all $v$), and all actions are unary and unit-cost.
2. **Theorem 2 ($\mathcal{F}_{\mathrm{bin}}$, all variables binary):** Optimal RB planning remains **$\mathrm{NP}$-complete** even when **every** variable (red and black) is binary ($|D(v)| = 2$), with only $|V_B| = 3$ symmetrically invertible internal black variables, $CG_\Pi$ a DAG with $\mathrm{tw}(CG_\Pi) \le 4$ and maximum in-degree $4$, $M$-unfoldable ($|D^\oplus(v)| = 2$), prevail decomposable ($|PR_v| = 1$), and unary unit-cost actions.

Both theorems follow from a self-contained polynomial-time reduction from binary Shortest Common Supersequence ($\mathrm{SCS}_2$, Räihä & Ukkonen, *TCS* **16**(2), 1981) to stutter-free 4-letter SCS via $f(0) = 02, f(1) = 13$ (Lemma 1), combined with stutter-free run-length compression (Lemma 2) and, for Theorem 2, the even-weight Hamming-distance-$2$ code in $\{0, 1\}^3$.

## Verification

Command:
```text
.venv/bin/python -B -W error -u targets/domshlak-jair4145-rb-internal-black/verify.py
```

Verbatim stdout (exit code `0`):
```text
AST_SELF_AUDIT=PASS nodes=7191
LEMMA1_LEMMA2_OK bin_words=126 proj_checks=341 comp_checks=1365 families=14
EVEN_CODE_OK pairs=12 triangle_triples=512
RB_EXACT_BFS_OK pi4=8 pibin=8 larger_struct_sim=3
ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- This target resolves the Section 6 (p. 809) open question of Domshlak and Nazarenko (*JAIR* **48**, 2013) under the fragment-extension reading (assuming $\mathrm{P} \neq \mathrm{NP}$): extending the general tractable MFDR/black-leaf-RB fragments of Theorems 3, 5, and 6 to causal graphs where even a single internal node keeps FDR semantics yields $\mathrm{NP}$-complete optimal RB planning.
- It does **not** claim that every infinite causal-graph family with an internal black node is $\mathrm{NP}$-hard; specialized restricted sub-families (such as narrow $\mathrm{tw}(CG_\Pi) = 1$ structures with a binary internal black node feeding only leaves) can remain in $\mathrm{P}$. It also does **not** settle whether optimal RB planning is in $\mathrm{P}$ or $\mathrm{NP}$-complete when $|V_B| \in \{1, 2\}$ with **all** variables binary, when $|V_B| = 1$ with $|D(b)| = 3$, or for general $\mathrm{tw}(CG_\Pi) = 1$ (trees/chains) with constant-bounded domains.
- It relies on Räihä and Ukkonen (*TCS* **16**(2), 1981) for $\mathrm{NP}$-completeness of binary $\mathrm{SCS}_2$; Lemma 1, Lemma 2, Theorem 1, and Theorem 2 are self-contained.
- It does **not** address directed graph-width measures for cyclic causal graphs, satisficing RB planning, or approximation algorithms.
- `verify.py` uses pure integer arithmetic (zero floats, division, modulo, exponentiation, shifts, or bitwise operators) to verify finite instances, explicit tree decompositions, and exact RB state-space BFS optima; the universal theorem is established by `PROOF.md`.
- Nothing in this file or `PROOF.md` has been externally peer-reviewed or formalized in Lean 4.
