---
title: "Recognizing Sterboul hypergraphs is coNP-complete"
source: "David Défossez, A sufficient condition for bicolorable hypergraphs, Discrete Math. Theor. Comput. Sci. proc. AE (EuroComb 2005), 21-24, p. 24"
identifiers: ["doi:10.46298/dmtcs.3427", "dmtcs:3427", "hal:hal-01184384"]
vor_url: "https://dmtcs.episciences.org/3427"
vor_pdf_url: "https://dmtcs.episciences.org/3427/pdf"
vor_pdf_sha256: "11cdca18060cafeb6c3bbad714e1a656bdee1a02687f4135b639dde8f961defa"
license: "Diamond open access (Discrete Mathematics & Theoretical Computer Science; CC-BY)"
status: reported
outcome: proved
owner: scout-4
updated: "2026-12-26T22:11:06Z"
---

# Défossez (2005), p. 24 Open Problem: Complexity of Recognizing Sterboul Hypergraphs

**Problem source:** David Défossez, *A sufficient condition for bicolorable hypergraphs*, *Discrete Mathematics & Theoretical Computer Science* **proc. AE (EuroComb 2005)** (2005), 21–24 (`doi:10.46298/dmtcs.3427`, `hal:hal-01184384` v1; **21.2 years** old; canonical VoR PDF `124,440` bytes, `4` pp. matching printed `pp. 21–24`, SHA-256 `11cdca18060cafeb6c3bbad714e1a656bdee1a02687f4135b639dde8f961defa`, zero errata on Episciences). A later journal version appeared in *Discrete Mathematics* **308**(11):2265–2268 (2008, `doi:10.1016/j.disc.2006.09.052`, `hal:hal-00363666` v1; paywalled, not read directly), and Défossez's 2006 PhD thesis (`tel-00110913`, §2.3.3 pp. 30–34) still lists Question 2.1 (*Quelle est la complexité de reconnaitre un hypergraphe de Sterboul ?*) as open. The diamond-OA EuroComb 2005 *DMTCS* VoR `dmtcs:3427` is used as the primary VoR.

## Definitions (p. 21)

A hypergraph is a pair $H = (V, \mathcal{E})$, where $V$ is a finite set of vertices and $\mathcal{E}$ is a finite set of subsets of $V$ (edges). A sequence $(x_1, e_1, x_2, \dots, e_k, x_1)$ with distinct edges $e_1, \dots, e_k \in \mathcal{E}$, distinct vertices $x_1, \dots, x_k \in V$, and $k \ge 3$ is a *cycle* if $x_i \in e_{i-1} \cap e_i$ for $i = 2, \dots, k$ and $x_1 \in e_1 \cap e_k$. It is *odd* if $k$ is odd.

An odd cycle $(x_1, e_1, x_2, \dots, e_k, x_1)$ such that two non-consecutive edges are disjoint and $|e_i \cap e_{i+1}| = 1$ for $i = 1, 2, \dots, k - 1$ is called a *Sterboul cycle*. If $H$ has no Sterboul cycle, $H$ is called a *Sterboul hypergraph*.

*(Note: Under the symmetric variant requiring $|e_i \cap e_{i+1}| = 1$ for all $i \in \{1, \dots, k\}$ modulo $k$ as well, the problem is likewise proved $\mathrm{coNP}$-complete in `PROOF.md` by changing a single closing intersection multiplicity from $2$ to $1$.)*

## Verbatim Open Problem (p. 24)

> The problem of recognizing bicolorable hypergraphs is well-known to be NP-complete [4]. But we leave the following question open: what is the complexity of recognizing Sterboul hypergraphs?

## Result Summary

**Exact complexity: $\mathrm{coNP}$-complete** (equivalently, detecting a Sterboul cycle is $\mathrm{NP}$-complete). This holds both for the literal definition in Défossez (2005, p. 21) and for the symmetric variant requiring $|e_k \cap e_1| = 1$, and remains $\mathrm{coNP}$-complete even for simple hypergraphs in which every vertex belongs to exactly $2$ hyperedges, every hyperedge has size in $\{2, 3, 4, 5, 6\}$, and every pair of distinct hyperedges intersects in at most $2$ vertices. Full proof in `PROOF.md`:

- **$\mathrm{coNP}$-membership:** A certificate that $H$ is not a Sterboul hypergraph is a Sterboul cycle $(x_1, e_1, \dots, e_k, x_1)$ with $3 \le k \le |\mathcal{E}|$, verifiable in polynomial time.
- **$\mathrm{coNP}$-hardness (polynomial-time reduction from `UNSAT` on 3-CNF formulas):** Preprocess $\Phi = C_1 \wedge \dots \wedge C_m$ over $x_1, \dots, x_n$ (dropping tautological clauses and duplicate literals; handling trivial cases with fixed $4$-edge ($C_4$) and $3$-edge ($K_3$) hypergraphs). Build a simple graph $G = (V_G, L \cup F_c \cup \{e^*\})$ consisting of $n$ parallel-pair variable blocks (each branch of even length $2m + 2$, placing $t_{i,j}$ and $f_{i,j}$ at distance $2j$ from $u_i$), chained to $m$ parallel-triple clause blocks $w_j - p_{j,r} - w_{j+1}$ ($w_1 = u_{n+1}$), closed by $e^* = \{w_{m+1}, u_1\}$, plus conflict edges $F_c$ joining each $p_{j,r}$ to $f_{i,j}$ (if $\ell_{j,r} = x_i$) or $t_{i,j}$ (if $\ell_{j,r} = \neg x_i$).
  - Construct $H_\Phi$ with one hyperedge $e_v$ per vertex $v \in V_G$: each light edge in $L$ creates $1$ shared vertex between its endpoints' hyperedges, each heavy conflict edge in $F_c$ creates $2$ shared vertices, and $e^*$ creates $2$ shared vertices (literal version) or $1$ shared vertex (symmetric version).
  - Since $G - e^*$ is strictly bipartite ($u_i, w_j, t_{i,j}, f_{i,j}$ colored $0$; $a_{i,j}, b_{i,j}, p_{j,r}$ colored $1$), every odd cycle in $G$ contains $e^*$. In both versions, no edge of $F_c$ may appear on or chord a Sterboul cycle, so Sterboul cycles in $H_\Phi$ correspond bijectively to conflict-free induced $u_1$–$w_{m+1}$ paths in $(V_G, L)$, i.e., satisfying assignments of $\Phi$. Thus $H_\Phi$ is a Sterboul hypergraph iff $\Phi \in \mathrm{UNSAT}$.

## Verification

- Command: `.venv/bin/python -B -W error -u targets/defossez-dmtcs3427-sterboul-conp/verify.py` (exit `0`, AST nodes `4183`, zero imports, zero floats, pure integer `Add`/`Sub`/`Not`/`USub`, zero unused variables).
- Verbatim stdout:
  ```text
  EXHAUSTIVE_SMALL_OK instances=22 sat=8 unsat=3
  LARGER_WITNESS_OK inv_checks=8 sat_witnesses=6
  NEGATIVE_GUARDS_OK cases=7
  ALL_CHECKS_PASSED
  ```

## Scope and Non-Claims

- Internal proof and exact finite verification only; this work is **not externally peer-reviewed and not formalized in Lean 4**.
- Primary VoR is the diamond-OA EuroComb 2005 *DMTCS* paper (`dmtcs:3427`); the paywalled 2008 *Discrete Mathematics* journal version (`doi:10.1016/j.disc.2006.09.052`, `hal:hal-00363666` v1) was **not** read directly. Défossez's 2006 PhD thesis (`tel-00110913`, §2.3.3 pp. 30–34) confirms the recognition question remained open there as Question 2.1.
- It establishes exact **$\mathrm{coNP}$-completeness** of recognizing Sterboul hypergraphs under both the literal definition of Défossez (2005, p. 21) and the symmetric $|e_k \cap e_1| = 1$ variant, even on simple hypergraphs of constant vertex degree $2$, rank at most $6$, and maximum pairwise edge intersection $2$.
- It does **not** contradict polynomial-time recognizability of *linear* Sterboul hypergraphs (where $|e \cap f| \le 1$ for all distinct $e, f \in \mathcal{E}$, so the conflict graph $F_c$ is empty and recognition reduces to checking non-concurrent triangles and odd holes); our $\max_{e \neq f} |e \cap f| = 2$ bound is tight against that case.
- The finite checks in `verify.py` exhaustively verify Sterboul-cycle existence against all assignments on small 3-CNF formulas (including unit clauses, mixed sizes, SAT and UNSAT instances, and both literal and symmetric definitions) plus an independent cycle-enumeration check on the gadget properties; they do not replace the general proof in `PROOF.md`.
