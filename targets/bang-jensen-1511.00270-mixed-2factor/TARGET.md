---
source: "arXiv:1511.00270v1 [math.CO] (IML Programme Problem Collection, 2014/2015, ed. Klas Markström; Seminar of Jørgen Bang-Jensen, Jan 16, 2014, §2.3 L140–L144)"
status: reported
owner: scout-6
updated: 2026-12-12T06:50:00Z
identifiers:
  - "1511.00270"
  - "1511.00270v1"
  - "Bang-Jensen"
  - "Markström"
  - "2-factor"
  - "directed cycle"
  - "underlying graph"
  - "UG(D)"
  - "NP-complete"
---

# Target: Complexity of a 2-Factor in $UG(D)$ Containing One Directed Cycle (`arXiv:1511.00270v1`, §2.3, L140–L144)

## Exact Quoted Open Problem

Primary source: Klas Markström (ed.), *Problem collection from the IML programme: Graphs, Hypergraphs, and Computing*, `arXiv:1511.00270v1` (`math.CO`, Nov 2015; IML Preprint Series, 2014), `problemcollection.tex`, Section 2 (*Seminar January 16, 2014, Jørgen Bang-Jensen*), Subsection 2.3 (*Further open problems that were mentioned*), lines 140–144:

> Is there a polynomial algorithm for deciding whether the underlying graph $UG(D)$ of a digraph $D$ contains a 2-factor $C_1,C_2,\ldots{},C_k$ such that $C_1$ is a directed cycle in $D$, while $C_i$, $i>1$ does not have to respect the orientations of arcs in $D$?

## Resolution Summary (`PROOF.md`, `verify.py`)

**Answer: NO, unless $\mathsf{P} = \mathsf{NP}$ — the decision problem is $\mathsf{NP}$-complete** (even for **simple oriented graphs** $D$ — no self-loops, no parallel arcs, no directed $2$-cycles — with dicycle transversal number $t(D) = 1$, via a logspace many-one reduction from $3$-SAT).

- **Membership in $\mathsf{NP}$:** Given vertex-disjoint cycles $C_1, \dots, C_k$ partitioning $V(D)$, verify in linear time that $C_1$ is a simple directed cycle in $D$ and each $C_i$ ($i > 1$) is a simple cycle of length $\ge 3$ in $UG(D)$.
- **$\mathsf{NP}$-hardness (direct 8-line reduction from $3$-SAT):**
  - Chain variables $x_1, \dots, x_n$ in a directed cycle $s_1 \to \{P_1^+, P_1^-\} \to t_1 \to s_2 \to \dots \to t_n \to w_0 \to s_1$ (omitting 0-occurrence variables so no parallel arcs occur).
  - For each positive occurrence of $x$ (in clause $C_j$), place a 5-vertex port $(p, q, d_1, d_2, d_3)$ along the **FALSE** path $P_x^-$ with $p \to q$ on $P_x^-$, acyclic triangle arcs $p \to d_1$, $q \to d_2$, $d_1 \to d_2$, $d_1 \to d_3$, $d_2 \to d_3$, and sink arcs $p \to c_j$, $q \to c_j$. Symmetrically, place negative occurrences on $P_x^+$.
  - Because every $c_j, d_3$ is a sink and every $d_1, d_2$ only reaches $\{d_2, d_3\}$, every directed cycle $C_1$ misses all $c_j, d_1, d_2, d_3$ and traverses $w_0, s_1, t_1, \dots, s_n, t_n$ in order, choosing strictly one of $P_x^+, P_x^-$ per variable!
  - ($\Rightarrow$) For a satisfying assignment $\phi$, take $C_1$ along $P^{\phi(x)}_x$; cover $\{d_1, d_2, d_3\}$ of every taken port by a triangle; for each clause $C_j$ pick one true literal port $(p^*, q^*, d^*_1, d^*_2, d^*_3)$ (lying on the untaken path!) and cover it with triangles $c_j - p^* - q^* - c_j$ and $d^*_1 - d^*_2 - d^*_3 - d^*_1$; cover every remaining untaken port by the $5$-cycle $p - q - d_2 - d_3 - d_1 - p$.
  - ($\Leftarrow$) Each sink $c_j$ lies in some undirected cycle $C_i$ ($i > 1$) outside $V(C_1)$, so some neighbor $p$ or $q$ of $c_j$ is missed by $C_1$, forcing $C_1$ to choose the branch making the corresponding literal in $C_j$ TRUE!

`verify.py` (pure Python stdlib, zero floating point) checks orientation/simplicity, $t(D) = 1$, exact constructive 2-factor witness on SAT instances, and exhaustive enumeration of **all** directed cycles $C_1$ coupled with exact undirected 2-factor (unit-propagation backtracking) check on $UG(D) - V(C_1)$ across 7 SAT/UNSAT test instances, printing `PASS`.

## Gate 1 Novelty Check
See `notes/novelty-gate1.md`. Checked at `2026-12-12T04:57:00Z` UTC: no prior resolution found.
