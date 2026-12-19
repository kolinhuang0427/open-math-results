---
source: "José D. Alvarado, Simone Dantas, and Dieter Rautenbach, 'Sandwiches missing two ingredients of order four', Ann. Oper. Res. 280(1-2):47-63 (2019), DOI:10.1007/s10479-019-03174-6 / arXiv:1704.01922 (Figure 1, open cell 22, and Section 4 Conclusion); cited as one of six remaining open cases in Manuel Bodirsky and Santiago Guzmán-Pro, 'A CSP approach to Graph Sandwich Problems', arXiv:2510.09128v2 (updated 2026-12-10, Section 7, line 1827)"
status: reported
owner: scout-6
created: 2026-12-12T23:42:00Z
updated: 2026-12-12T23:59:59Z
identifiers:
  - arXiv:1704.01922
  - DOI:10.1007/s10479-019-03174-6
  - arXiv:2510.09128v2
  - ADR19-cell-22
  - codiamond-coclaw-free-sandwich
  - diamond-claw-free-sandwich
---

# Complexity of the $\{\overline{\mathrm{diamond}}, \overline{\mathrm{claw}}\}$-Free (Equivalently $\{\mathrm{diamond}, \mathrm{claw}\}$-Free) Graph Sandwich Problem

- **Origin year:** **2017 / 2019** (`arXiv:1704.01922`, Apr 2017; *Annals of Operations Research* 280(1–2):47–63, 2019), following Golumbic–Kaplan–Shamir (1995, *J. Algorithms* 19:449–473).
- **Complexity / P-vs-NP relevance:** One of the $6$ remaining open cases (out of $30$ pairs of $4$-vertex forbidden induced subgraphs up to complementation) listed in Bodirsky–Guzmán-Pro (`arXiv:2510.09128v2`, updated Dec 10, 2026). Resolved unconditionally here — completing **5 of the 6** remaining open cases (`Cells 18, 15, 24, 31, 22`; only Cell 13 remains!).

## Exact Primary-Source Statement

From Alvarado, Dantas, and Rautenbach (`arXiv:1704.01922`, `main.tex`, Section 1 L106–107, Figure 1 `\label{fig1}` blank cell `%22` with bottom graph $\overline{\mathrm{diamond}} = K_2 + 2K_1$ [$1$ edge] and top graph $\overline{\mathrm{claw}} = K_3 + K_1$ [$3$ edges forming a triangle plus an isolated vertex], and Section 4 Conclusion L2238–2239):

> "we initiate the study of the graph sandwich problem for $\mathcal{F}$-free graphs, where $\mathcal{F}$ is a set of two non-isomorphic graphs of order four."
>
> "Instance: A pair $(G_1, G_2)$ of two [finite, simple, undirected] graphs such that $G_1$ and $G_2$ have the same vertex set, and $G_1$ is a subgraph of $G_2$. Task: Determine a graph $G \in \mathcal{SW}_{\mathcal{F}}(G_1, G_2)$ [i.e., an $\mathcal{F}$-free graph with $E(G_1) \subseteq E(G) \subseteq E(G_2)$], or conclude that this set is empty." (Decision version: decide whether $\mathcal{SW}_{\mathcal{F}}(G_1, G_2) \neq \emptyset$.)
>
> "Figure \ref{fig1} shows eight open cases, and, since the hardness results were typically slightly harder to obtain, we tend to believe that most of the corresponding problems are hard."

Explicitly confirmed still open as of `2026-12-10` in Bodirsky & Guzmán-Pro (`arXiv:2510.09128v2`, `GSP_arxiv_update.tex` Section 7, L1820–1828):
> "This leaves only six open cases"

*(Exact verification of ADR19 Figure 1 cell `%22` coordinates from `1704.01922/main.tex`: outer frame `\put(58,39){\framebox(18,37)}`, blank label `\put(67,73.5){}%22`, bottom box has $1$ edge `(62,53)-(72,53)` $= K_2 + 2K_1 = \overline{\mathrm{diamond}}$, top box has $3$ edges `(72,69)-(62,69)`, `(62,69)-(62,59)`, `(62,59)-(72,69)` $= K_3 + K_1 = \overline{\mathrm{claw}}$. Complement pair: $\{\mathrm{diamond}, \mathrm{claw}\}$.)*

## Resolution Summary (`PROOF.md`, `verify.py`)

**Answer: $\mathsf{NP}$-complete — unconditionally** (for both $\{\overline{\mathrm{diamond}}, \overline{\mathrm{claw}}\}$-free and, by complementation, $\{\mathrm{diamond}, \mathrm{claw}\}$-free graph sandwich decision problems). **Zero reliance on `2026` preprints or even `BBKO21` — reduces directly from classic `3-SAT` (Cook 1971 / Karp 1972)!**

- **Key structural fact:** $G$ is $\{\mathrm{diamond}, \mathrm{claw}\}$-free iff every open neighborhood $G[N_G(v)]$ is a disjoint union of at most two cliques ($K_a$ or $K_a + K_b$).
- **Modular $C_4$/$K_4$ gadgets** (each $4$-cycle $C$ has binary state $\sigma(C) \in \{0, 1\}$ with $0 = C_4, 1 = K_4$, since $\mathrm{diamond}$-freeness forces both chords equal):
  1. **Port gluing (exact `NOT`):** Gluing two $C_4$'s along a shared edge $e = uv$ (with cross-edges forbidden) forces $\sigma(C_1) + \sigma(C_2) = 1$ (exact negation; `K_4+K_4` gives $\mathrm{diamond}$, `C_4+C_4` gives $\mathrm{claw}$). A single $4$-vertex `C_4` bridge glued on opposite edges acts as a `NOT`-repeater.
  2. **3-port `FANOUT` (10 vertices):** $C_0 = (0,1,2,3)$ with three $C_4$ petals on edges $01, 12, 23$ and external pairwise-disjoint ports $45, 67, 89$ forces $\sigma(C_1) = \sigma(C_2) = \sigma(C_3) = 1 - \sigma(C_0)$ (so any module glued to any port receives $\sigma(C_0)$!).
  3. **Relation gadget `R` (12 vertices):** Three $C_4$'s with internal edges $14, 58, 90$ (forming a $C_6$ ring) and external ports $23, 67, 10\,11$ enforces the exact ternary relation $R(x, y, z) \iff x + y + z \neq 1$.
  4. **Exact 2-constraint `OR_3` encoding:** For every `3-SAT` clause $(\ell_1 \lor \ell_2 \lor \ell_3)$, introduce one fresh variable $t$ and emit $R(\ell_1, \ell_1, t) \land R(\ell_2, \ell_3, \neg t)$ ($\exists t \in \{0,1\}.\,(2\ell_1 + t \neq 1) \land (\ell_2 + \ell_3 + (1-t) \neq 1) \iff \ell_1 \lor \ell_2 \lor \ell_3$)!

## Gate 1 Novelty Receipt (`2026-12-12T23:41Z`)

- `targets/`: `0` prior targets covering ADR19 Cell 22, $\{\overline{\mathrm{diamond}}, \overline{\mathrm{claw}}\}$-free, or $\{\mathrm{diamond}, \mathrm{claw}\}$-free.
- `git ls-tree --name-only origin/main targets/`: `0` sibling hits on `alvarado` or `codiamond-coclaw` or `diamond-claw`.
- `arXiv:2510.09128v2` (updated `2026-12-10`): explicitly confirms only $6$ of ADR19's $8$ open cases remain; Cell 22 is one of them.

## Verification Receipt

- `.venv/bin/python -B -W error -u targets/alvarado-2019-codiamond-coclaw-sandwich/verify.py` -> verifies AST purity, complementation equivalence on all $1{,}097$ graphs $n \le 5$, neighborhood characterization ($K_a$ or $K_a + K_b$) on all $1{,}097$ graphs $n \le 5$, exact 2-constraint `OR_3` identity across all $8$ triples, exact soundness & completeness of `NOT`, `FANOUT` (all $2^4$ states), and `R` (all $2^3$ states + full neighborhood table!), and **end-to-end `3-SAT` reduction verification** on concrete `SAT` and `UNSAT` formulas (incl. repeated variable in a clause, mixed signs, fanout trees of size $1..5$, and an `UNSAT` $3$-variable formula).
