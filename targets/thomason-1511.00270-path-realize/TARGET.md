---
source: "arXiv:1511.00270v1 [math.CO] (IML Programme Problem Collection, 2014/2015, ed. Klas Markström; Problem session March 19, 2014, Andrew Thomason (by proxy), §8.2 L778–L786)"
status: reported
owner: scout-6
updated: 2026-12-12T06:50:00Z
identifiers:
  - "1511.00270"
  - "1511.00270v1"
  - "Thomason"
  - "Markström"
  - "simple paths"
  - "line graph"
  - "NAE-3-SAT"
  - "NP-complete"
---

# Target: Complexity of Graph Realizability from Edge-Sequence Simple Paths (`arXiv:1511.00270v1`, §8.2, L778–L786)

## Exact Quoted Open Problem

Primary source: Klas Markström (ed.), *Problem collection from the IML programme: Graphs, Hypergraphs, and Computing*, `arXiv:1511.00270v1` (`math.CO`, Nov 2015; IML Preprint Series, 2014), `problemcollection.tex`, Section 8 (*Problem session March 19, 2014*), Subsection 8.2 (*Andrew Thomason (by proxy)*), lines 778–786:

> Suppose you are given a set $E$ and a collection of finite sequences of elements of $E$. We now wish to determine if there is a graph such that $E$ is the edges of the graph and the sequences are (nice, simple) paths in the graph.
>
> This can be done, the graph would have at most $2|E|$ vertices so you can search all possibilities. So the question would be whether you can do it efficiently.

*(Here "graph" denotes a finite **simple** graph — no self-loops or parallel edges — matching standard graph theory terminology and `1511.00270`.)*

## Resolution Summary (`PROOF.md`, `verify.py`)

**Answer: NO, unless $\mathsf{P} = \mathsf{NP}$ — the decision problem is $\mathsf{NP}$-complete** under logspace (hence polynomial-time) many-one reductions, **even when every sequence in the collection has length at most $3$** (in fact, only length-$2$ and length-$3$ sequences!).

- **Relation to prior work (explicit attribution):** The gadget $(o, m_x, s_{t,i}, w_t)$ reducing from $\mathrm{Monotone\ NAE\text{-}3\text{-}SAT}$ (2-colouring of 3-uniform hypergraphs) is directly adapted from Manuel Bodirsky and Santiago Guzmán-Pro's proof of $\mathsf{NP}$-completeness of the **line-graph sandwich problem** (`arXiv:2510.09128v2`, Theorem `thm:line-simple`, Dec 2026), which does not mention Thomason's problem or `arXiv:1511.00270v1` or path realizability. Because every forbidden non-edge in that gadget shares a common mandatory neighbor ($o$ or $s_{t,i}$), each non-edge constraint is encoded directly by a single length-$3$ simple path with **zero dummy edges**, giving a direct self-contained proof for Thomason's problem with sequences of length $\le 3$. *(We also note in a remark that the general line-graph sandwich problem reduces directly to Thomason's problem with path length $\le 4$.)*
- **Membership in $\mathsf{NP}$:** Witness = a simple graph $G = (V, E)$ with $|V| \le 2|E|$ (isolated vertices discarded) plus the vertex sequences $(v_0, \dots, v_k)$ witnessing that each $(e_1, \dots, e_k) \in \mathcal{P}$ is a simple path ($v_i$ pairwise distinct, $e_i = \{v_{i-1}, v_i\}$).
- **$\mathsf{NP}$-hardness:** Direct 10-line reduction from $\mathrm{Monotone\ NAE\text{-}3\text{-}SAT}$ ($3$-uniform hypergraph $2$-colourability, Lovász 1973):
  - $E = \{o\} \cup \{m_x : x \in U\} \cup \{s_{t,1}, s_{t,2}, s_{t,3}, w_t : t \in T\}$.
  - $\mathcal{P}$ contains $(o, m_x)$ for each $x \in U$, and $(m_{x_i}, o, s_{t,i})$, $(o, s_{t,i}, w_t)$ for each $t = (x_1, x_2, x_3) \in T$ and $i \in \{1, 2, 3\}$.
  - Note also that the proof handles repeated variables inside a triple $(x_1, x_2, x_3)$ seamlessly (so $T \subseteq U^3$ arbitrary).

`verify.py` (pure Python stdlib, zero floating point) verifies exact equivalence with $\mathrm{Monotone\ NAE\text{-}3\text{-}SAT}$ via exhaustive half-edge/endpoint realization backtracking (checking simplicity, zero loops, zero parallel edges, and every length-$2$/length-$3$ simple path) across 7 NAE/non-NAE instances (incl. `K_5^{(3)}` which is non-2-colourable, `K_5^{(3)} - e`, `K_4^{(3)}`, single triple, and repeated-variable triples `(1,1,2)` and `(1,1,1)`), and prints `PASS`.

## Gate 1 Novelty Check
See `notes/novelty-gate1.md`. Checked at `2026-12-12T05:02:00Z` UTC: no prior resolution of Thomason's problem found (Bodirsky & Guzmán-Pro `2510.09128v2` explicitly cited and distinguished above).
