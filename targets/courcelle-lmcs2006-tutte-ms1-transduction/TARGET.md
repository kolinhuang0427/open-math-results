---
title: "MS1-Transduction Definability of Tutte Decomposition on Simple Undirected Graphs"
source: "Bruno Courcelle, The Monadic Second-Order Logic of Graphs XVI: Canonical Graph Decompositions, Logical Methods in Computer Science 2(2:2), 2006, pp. 1–46 (§3.2, p. 27)"
status: reported
outcome: proved
owner: scout-1
updated: "2026-12-26T19:05:54Z"
identifiers: ["doi:10.2168/LMCS-2(2:2)2006", "arXiv:cs/0510066v3"]
vor_url: "https://lmcs.episciences.org/2250"
vor_pdf_url: "https://lmcs.episciences.org/2250/pdf"
vor_pdf_sha256: "22c09267510021609a52c4c5929c895242597e678b5207ff817b3604c838687f"
license: "CC BY-ND 2.0"
published: "2006-03-23"
area: "Graph theory / finite model theory / monadic second-order logic"
problem_type: "definability / transduction existence (YES/NO)"
---

## Problem Statement

In *The Monadic Second-Order Logic of Graphs XVI: Canonical Graph Decompositions*, *Logical Methods in Computer Science* **2**(2:2), 2006 (published Mar. 23, 2006), Bruno Courcelle studies monadic second-order ($\mathrm{MS}$) transductions constructing canonical hierarchical graph decompositions (following Cunningham and Edmonds).

For a finite $2$-connected undirected graph $G$ (loop-free, without isolated vertices), a *$2$-separation* (Definition 3.7, p. 26) is a bipartition $\{A, B\}$ of $E_G$ such that $|A| \ge 2$, $|B| \ge 2$, and exactly two vertices $u, v$ are incident with edges from both $A$ and $B$. Decomposing recursively along good $2$-separations yields Tutte's canonical decomposition tree $T$, with node set $N_T$, tree-edge relation $edg_T$, and node-to-vertex membership relation $box_T$, whose components are bonds, cycles, and $3$-connected graphs.

By Proposition 3.4, the tree $T$ can be constructed by an $\mathrm{MS}$ transduction using an auxiliary linear order on the set of edges (and an alternative construction avoids the linear order via $2$-dags while still quantifying over edge sets).

**Open question (Section 3.2, p. 27):** Given a *simple* $2$-connected undirected graph $G$ presented purely as $\langle V_G, edg_G \rangle$ (without edge-set quantification or an auxiliary orientation/ordering of edges), does there exist an $\mathrm{MS}$ transduction (analogous to Corollary 2.12) that constructs the structure $\langle V_G \cup N_T, edg_G, edg_T, box_T \rangle$ from $\langle V_G, edg_G \rangle$?

## Key Context from the Paper

- **Theorem 3.6 (p. 26):** Internal nodes of the canonical tree of a weakly partitive family satisfy one of three bipartition types: complete (S1, bonds), prime (S2, $3$-connected components), or circular (S3, cycles).
- **Orientation obstruction (p. 27):** Corollary 2.12 applies to directed graphs; orienting an undirected graph inside $\mathrm{MS}$ logic requires edge-set quantifications (as on $K_4$, where $\mathrm{Aut}(K_4) = S_4$ acts transitively on all $12$ ordered edges).
- **Related question (Section 5, p. 39, Question 1):** Extending canonical split decomposition from undirected and strongly connected directed graphs to general connected directed graphs.

## Result Summary

**Answer: PROVED (YES).** Under Courcelle's Appendix 1 (pp. 42–43) definition of parameterized $\mathrm{MS}$ transductions, there exists an explicit $4$-copying, domain-extending **$\mathrm{MS}_1$ transduction** $\tau$ (defined by the $\mathrm{MS}_1$ definition scheme $\Delta$) with $4$ vertex-set parameters $(R_1, R_2, P_2, P_3)$ — using **no** edge-set quantification, **no** auxiliary linear order or edge orientation, and **no** modulo-counting predicates $\mathrm{C}_m$ — mapping every finite simple $2$-connected undirected graph $G = \langle V_G, edg_G \rangle$ ($|V_G| \ge 2$) to $\mathrm{Dec}_T(G) = \langle V_G \cup N_T, edg_G, edg_T, box_T \rangle$, uniquely up to isomorphism fixing $V_G$ pointwise. Full proof in [PROOF.md](PROOF.md).

1. **Lemma 1 (Vertex-based $\mathrm{MS}_1$ encoding of $2$-separations):** On simple graphs, every $2$-separation side $A \subseteq E_G$ is uniquely encoded by an unordered vertex pair $\{u, v\}$, a vertex set $U = V(A) \setminus \{u, v\}$ (a union of connected components of $G \setminus \{u, v\}$), and a Boolean flag $b \in \{0, 1\}$ indicating whether $\{u, v\} \in A$, via the $\mathrm{FO}$ formula $\mathrm{Valid2Sep}(u, v, U, b)$.
2. **Lemma 2 (Tree isomorphism):** Using singleton parameters $R_1 = \{r_1\}, R_2 = \{r_2\}$ selecting a root edge $e_0 = \{r_1, r_2\} \in E_G$, the non-root good $2$-separation sides $\mathcal{G}_{e_0}$ satisfy $(\mathcal{G}_{e_0} \cup \{E_G\}, \supsetneq) \cong (T, t_0)$, yielding $\mathrm{MS}_1$-definable parent-child relations $\mathrm{IsChild}$ and $\mathrm{IsChildRoot}$.
3. **Lemma 3 & Theorem 1 (Bags, private vertices, and $4$-copy encoding):** For every $t \in N_T \setminus \{t_0\}$, the private vertex set $I(t) = U_t \setminus \bigcup_c U_c$ equals $V(G_t) \setminus \{u_t, v_t\}$; the sets $I(t)$ are pairwise disjoint and uniquely identify $A_t$ as the inclusion-minimal member of $\mathcal{G}_{e_0}$ containing any $w \in I(t)$; $I(t) = \emptyset$ iff $G_t$ is a bond (S1); and every non-root bond has at least one non-bond child (since $G$ is simple and no two bonds share a marker edge). Parameter $P_2$ picks one private vertex per non-root non-bond node (copy $2$), $P_3 \subseteq P_2$ picks one such child representative per non-root bond node (copy $3$), copy $4$ places the root $t_0$ at $r_1$, and copy $1$ keeps $V_G$ identically.
4. **Section 5 (Parameter-less impossibility):** For completeness, the symmetric $2$-orbit necklace $N_m$ ($m \ge 3$, $4m$ vertices with two vertex orbits of size $2m$, $6m$ edges with three edge orbits of sizes $m, m, 4m$, and $|N_T| = m + 1$) proves no *parameter-less* $\mathrm{MS}_1$ (since $2m \nmid m+1$) or $\mathrm{MS}_2$ (since $m \nmid m+1$) transduction can construct $\mathrm{Dec}_T(G)$.

## Verification

Command:

```bash
.venv/bin/python -B -W error -u targets/courcelle-lmcs2006-tutte-ms1-transduction/verify.py
```

Verbatim stdout (exit code `0`):

```text
AST_SELF_AUDIT=PASS nodes=6494
TUTTE_2SEP_OK k4=0 c4=2 c5=5 k23=3 glued_k4=1
K4_ORIENT_SYM_OK aut=24 directed_edge_orbit=12
THEOREM36_OK s1=14 s2=8 s3=12
MS1_TUTTE_TRANSDUCTION_OK graphs=14 lemma1_bf=12 root_runs=56 nodes_checked=133 bonds_checked=22
NECKLACE_NO_PARAMLESS_OK m=3 verts=12 edges=18 nt=4 orbit_sizes=6,6 edge_orbits=3,3,12
ALL_CHECKS_PASSED
```

`verify.py` imports only `ast` and uses only exact integer addition, subtraction, multiplication, and logical negation (zero floats, complex numbers, division, floor division, exponentiation, modulo, bitwise, or shift operations). It validates the original checks plus end-to-end evaluation of $\Delta$ across $14$ finite simple $2$-connected graphs (including $K_2$, bonds with kept/deleted edges, cycles, $K_4$, $K_4^-$, and nested $K_4^-$ replacements; $56$ root runs, $133$ nodes, $22$ bonds, and exact Lemma 1 brute-force agreement on all $12$ graphs with $|E_G| \le 12$), together with the $N_3$ necklace symmetry obstruction.

## Scope and Non-Claims

- This result resolves Courcelle (*LMCS* **2**(2:2), 2006, §3.2, p. 27) affirmatively under Courcelle's Appendix 1 (pp. 42–43) definition of parameterized $\mathrm{MS}$ transductions (here a $4$-copying, domain-extending $\mathrm{MS}_1$ transduction with $4$ vertex-set parameters, no edge-set quantification, no linear order or orientation, and no counting predicates $\mathrm{C}_m$). As proved in Section 5 of [PROOF.md](PROOF.md), a *parameter-less* $\mathrm{MS}_1$ (or $\mathrm{MS}_2$) transduction does **not** exist.
- This proof does **not** settle whether modular, split, or bi-join decompositions admit $\mathrm{MS}_1$ transductions without $\mathrm{C}_2$ (asked in Campbell–Guillon–Kanté–Kim–Köhler, *LMCS* **22**(4:29), 2026, §7, p. 29:38), nor does it address the companion question in §5 (p. 39, Question 1) on split decomposition of general connected directed graphs.
- This proof, target document, and `verify.py` are **not externally peer-reviewed** and **not formalized in Lean 4**.
