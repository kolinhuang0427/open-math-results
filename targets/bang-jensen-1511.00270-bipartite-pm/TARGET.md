---
source: "arXiv:1511.00270v1 [math.CO] (IML Programme Problem Collection, 2014/2015, ed. Klas Markström; Seminar of Jørgen Bang-Jensen, Jan 16, 2014, §2.3 L146–L148)"
status: reported
owner: scout-6
updated: 2026-12-12T06:50:00Z
identifiers:
  - "1511.00270"
  - "1511.00270v1"
  - "Bang-Jensen"
  - "Markström"
  - "2-edge-coloured bipartite"
  - "edge-disjoint perfect matchings"
  - "colour 1"
  - "NP-complete"
---

# Target: Complexity of $(E_1, E_1 \cup E_2)$-Disjoint Perfect Matchings in 2-Edge-Coloured Bipartite Graphs (`arXiv:1511.00270v1`, §2.3, L146–L148)

## Exact Quoted Open Problem

Primary source: Klas Markström (ed.), *Problem collection from the IML programme: Graphs, Hypergraphs, and Computing*, `arXiv:1511.00270v1` (`math.CO`, Nov 2015; IML Preprint Series, 2014), `problemcollection.tex`, Section 2 (*Seminar January 16, 2014, Jørgen Bang-Jensen*), Subsection 2.3 (*Further open problems that were mentioned*), lines 146–148:

> What is the complexity of the following problem: given a 2-edge-coloured bipartite graph $B=(U,V,E)$; decide whether $B$ has two edge-disjoint perfect matchings $M_1,M_2$ so that every edge of $M_1$ has colour 1, while $M_2$ may use edges of both colours?

## Resolution Summary (`PROOF.md`, `verify.py`)

**Answer: $\mathsf{NP}$-complete** (even for **simple** balanced bipartite graphs of maximum degree $4$, whose colour-$1$ subgraph is a disjoint union of even cycles and $K_2$'s, so $\Delta(B[E_1]) \le 2$, and whose colour-$2$ subgraph has maximum degree $\Delta(B[E_2]) \le 3$, via a logspace / polynomial-time many-one reduction from $3$-SAT).

- **Membership in $\mathsf{NP}$:** Given $(M_1, M_2)$, verify in linear time that $M_1 \subseteq E_1$, $M_2 \subseteq E$, $M_1 \cap M_2 = \emptyset$, and each of $M_1, M_2$ covers every vertex of $U \cup V$ exactly once.
- **$\mathsf{NP}$-hardness (direct 10-line reduction from $3$-SAT):**
  - Each variable $x$ gets a colour-$1$ even cycle $C(x)$ of length $2k_x$ ($k_x = \max(a_x, b_x, 2)$), with each positive occurrence subdividing an even edge $e^+_{x,p} = u_{x,p}v_{x,p}$ into $u_{x,p} - y^+_{x,p} - z^+_{x,p} - v_{x,p}$ and each negative occurrence subdividing an odd edge $e^-_{x,q} = v_{x,q}u_{x,q+1}$ into $v_{x,q} - z^-_{x,q} - y^-_{x,q} - u_{x,q+1}$ (all colour $1$). Because $B[E_1]$ isolates $C(x)$, $M_1$ must pick either the TRUE alternating matching $M^+_x$ or the FALSE alternating matching $M^-_x$.
  - Each clause $C_j = \ell_{j,1} \lor \ell_{j,2} \lor \ell_{j,3}$ gets a colour-$1$ edge $c_{j,U} c_{j,V}$ ($c_{j,U} \in U, c_{j,V} \in V$) forced into $M_1$, and colour-$2$ edges $c_{j,U} y$ and $c_{j,V} z$ to each of the three occurrence ports $(y, z)$.
  - If $\phi$ satisfies $\Phi$, set $M_1 = \bigcup_x M^{\phi(x)}_x \cup \{c_{j,U} c_{j,V}\}$, fire one true literal port per clause via $c_{j,U} y^*, c_{j,V} z^* \in M_2$, and cover all remaining vertices using $M^{\neg\phi(x)}_x$ minus the middle edges $y^* z^*$ of fired ports.
  - Conversely, if $(M_1, M_2)$ exists, $c_{j,U}$ must be matched in $M_2$ to some port vertex $y$ of a literal $\ell_{j,r} \in C_j$; the degree-$2$ cycle neighbor $w$ of $y$ must then be matched in $M_2$ via its other cycle edge $e'$, forcing $e' \notin M_1$ and hence $wy \in M_1$, which holds iff $\phi(\ell_{j,r}) = \mathrm{TRUE}$.

`verify.py` (pure Python stdlib, zero floating point) verifies bipartiteness, simplicity, balance, degree bounds, and exact equivalence with $3$-SAT across 7 SAT/UNSAT test instances (including repeated-variable clauses, 1-var UNSAT, 2-var XOR SAT / all-4 UNSAT, and 3-var 7-clause SAT / 8-clause UNSAT), and prints `PASS`.

## Gate 1 Novelty Check
See `notes/novelty-gate1.md`. Checked at `2026-12-12T04:55:00Z` UTC: no prior resolution found.
