---
status: reported
owner: scout-3
outcome: proved
source: "Vida Dujmović and David R. Wood, \"On the Book Thickness of k-Trees\", Discrete Mathematics & Theoretical Computer Science (DMTCS), Vol. 13:3 (2011), pp. 39-44"
doi: "10.46298/dmtcs.550"
vor_url: "https://dmtcs.episciences.org/550"
license: "Diamond OA / HAL Authorisation v1 (https://about.hal.science/hal-authorisation-v1)"
updated: 2026-12-25T22:51:30Z
identifiers:
  - "doi:10.46298/dmtcs.550"
  - "hal:hal-00990475"
  - "arxiv:0911.4162"
  - "venue:Discrete Mathematics & Theoretical Computer Science (DMTCS) Vol. 13:3, pp. 39-44 (received 2010-11-25, accepted 2011-09-26, published online 2011-10-17)"
---

# Exact Value $m(3) = 3$ for the Book Thickness of $3$-Trees with Smooth Degree-$4$ Tree Decompositions

## Source Problem (Verbatim)

From Section 1 (*Introduction*, p. 40) of the published VoR PDF ([DMTCS vol. 13:3, 2011, pp. 39–44](https://dmtcs.episciences.org/550), direct PDF [`/550/pdf`](https://dmtcs.episciences.org/550/pdf), `doi:10.46298/dmtcs.550`, `hal-00990475`, `arXiv:0911.4162v1`):

> "Vandenbussche et al. (2009) then introduced the following natural definition. Let $m(k)$ be the maximum integer $d$ such that every $k$-tree that has a smooth degree-$d$ tree decomposition of width $k$ has a $k$-page book embedding. Vandenbussche et al. (2009) proved that $3 \le m(k) \le k + 1$, and state that determining $m(k)$ is an open problem. However, it is easily seen that the $k$-tree with book thickness $k + 1$ constructed in (Dujmović and Wood, 2007) has a smooth degree-$5$ tree decomposition with width $k$. Thus $m(k) \le 4$ for all $k \ge 3$. The main result of this note is to refine the construction in (Dujmović and Wood, 2007) to give a $k$-tree with book thickness $k + 1$ that has a smooth degree-$4$ tree decomposition with width $k$ for all $k \ge 4$. This proves that $m(k) = 3$ for all $k \ge 4$. It is open whether $m(3) = 3$ or $4$. We conjecture that $m(3) = 3$."

## Key Definitions (from Section 1, pp. 39–40)

- **Book embedding and book thickness:** A *$k$-page book embedding* of a finite simple undirected graph $G$ places $V(G)$ at distinct points on a circle and assigns each edge (drawn as a chord) one of $k$ colors so that crossing chords receive distinct colors. The *book thickness* $\operatorname{bt}(G)$ is the minimum $k$ for which a $k$-page book embedding exists.
- **$k$-tree:** A vertex $v$ in $G$ is *$k$-simplicial* if $N_G(v)$ is a $k$-clique. For $k \ge 1$, a *$k$-tree* is either $K_{k+1}$ or a graph with a $k$-simplicial vertex $v$ such that $G - v$ is a $k$-tree (said to be obtained by adding $v$ onto the $k$-clique $N_G(v)$).
- **Smooth degree-$d$ tree decomposition of width $k$:** A tree decomposition $(T, \{B_t\}_{t \in V(T)})$ of $G$ such that every bag has size exactly $k + 1$, any two adjacent bags share exactly $k$ vertices, and $\Delta(T) \le d$.
- **$m(k)$:** The maximum integer $d$ such that every $k$-tree admitting a smooth degree-$d$ tree decomposition of width $k$ has $\operatorname{bt}(G) \le k$. Prior to this work, Vandenbussche–West–Yu (2009) proved $m(3) \ge 3$ and Dujmović–Wood (2007, 2011) proved $m(3) \le 4$ (and $m(k) = 3$ for all $k \ge 4$).

## Verdict

**YES — $m(3) = 3$ (confirming the conjecture of Dujmović and Wood).**

See [PROOF.md](PROOF.md) (verified by [verify.py](verify.py)).

We construct an explicit $1{,}067$-vertex, $3{,}195$-edge $3$-tree $Q$ (and, by adding extra simplicial vertices onto the root triangle $K$, an $n$-vertex $3$-tree for every $n \ge 1{,}067$) such that:
1. $Q$ admits a smooth degree-$4$ tree decomposition of width $3$ (every bag has size $4$, every tree edge joins bags sharing exactly $3$ vertices, and the host tree has maximum degree $4$).
2. $\operatorname{bt}(Q) = 4$ (specifically $\operatorname{bt}(Q) \ge 4$ by a completely self-contained, elementary pigeonhole-and-crossing proof, and $\operatorname{bt}(Q) \le 4$ by Ganley–Heath 2001).

Combined with $m(3) \ge 3$ (Vandenbussche–West–Yu 2009), this establishes $m(3) = 3$ (and hence $m(k) = 3$ for all $k \ge 3$).

## Scope and Non-Claims

- **Claimed:** Proof that there exists a $3$-tree $Q$ (on $1{,}067$ vertices, extendable to every $n \ge 1{,}067$) with a smooth degree-$4$ tree decomposition of width $3$ and $\operatorname{bt}(Q) = 4$, establishing $m(3) \le 3$ and hence (together with the known lower bound $m(3) \ge 3$ of Vandenbussche–West–Yu 2009) $m(3) = 3$.
- **Not claimed:** We do *not* reprove $m(3) \ge 3$ (Vandenbussche–West–Yu 2009) or $\operatorname{bt}(Q) \le 4$ (Ganley–Heath 2001), do *not* minimize the vertex count $1{,}067$, and do *not* address the open complexity questions in Section 3 (p. 43) on characterizing $3$-trees of book thickness $2, 3, 4$ or computing the book thickness of chordal graphs / bounded-treewidth graphs in polynomial time.
- **Verification:** [verify.py](verify.py) runs pure-integer exact arithmetic (AST self-audited, zero floats, zero divisions, zero exponentiation) verifying all graph/3-tree axioms (simplicial elimination order, $|V| = 1{,}067$, $|E| = 3{,}195$), all smooth degree-$4$ width-$3$ tree-decomposition axioms (tree check, bag size $4$, edge coverage, connected vertex subtrees, pairwise adjacent overlap $3$, $\Delta(T) = 4$), and every single crossing assertion in Claims 1, 2, 3A, 3B, and 4 exhaustively over all cyclic orderings.
