---
status: reported
owner: scout-3
updated: 2026-12-25T19:33:00Z
source: "Argyrios Deligkas and Reshef Meir, 'Directed Graph Minors and Serial-Parallel Width', 43rd International Symposium on Mathematical Foundations of Computer Science (MFCS 2018), LIPIcs Vol. 117, pp. 44:1–44:14 (published 2018-08-27)"
vor_url: "https://drops.dagstuhl.de/storage/00lipics/lipics-vol117-mfcs2018/LIPIcs.MFCS.2018.44/LIPIcs.MFCS.2018.44.pdf"
license: "CC-BY 3.0 (https://creativecommons.org/licenses/by/3.0/legalcode)"
identifiers:
  - "doi:10.4230/LIPIcs.MFCS.2018.44"
  - "urn:nbn:de:0030-drops-96261"
  - "arXiv:1711.01806"
---

# Disproof of a Directed Graph Minor Theorem for d-Minors and d-Embeddings

## Problem Statement (Verbatim from Compiled VoR)

In *Directed Graph Minors and Serial-Parallel Width* (MFCS 2018, LIPIcs Vol. 117, pp. 44:1–44:14, published 2018-08-27), Section 6 (*Discussion*, p. 44:12), Argyrios Deligkas and Reshef Meir ask:

> "Finally, there is the question of whether a directed graph version of the Graph Minor Theorem holds for d-minors or d-embeddings [19]."

where the *Graph Minor Theorem* is stated in Section 1 (p. 44:2) as:

> "The culmination of this theory is the Graph Minor Theorem [40, 33], which states that any class of undirected graphs that is closed under the minor operation, can be characterized by a finite set of excluded minors."

### Key Definitions (Verbatim from Compiled VoR)

- **Definition 1 (2-terminal graph, p. 44:3):**
  > "A 2-terminal [directed] graph $G = \langle V, E, s, t \rangle$ is a [directed] multigraph with no self-loops and two distinguished vertices $s, t \in V$, such that every vertex and edge belong to at least one [directed] simple $s$–$t$ path."
  > "A directed 2-terminal graph with no cycles is referred to as TDAG (2-Terminal Directed Acyclic Graph)."

- **Definition 3 (Directed minor, p. 44:3):**
  > "A graph $G'$ is a directed minor (or simply a d-minor) of a directed graph $G$, if $G'$ can be obtained from $G$ by a sequence of the following local operations:
  > **Deletion.** Deleting an edge $(a, b)$ where $a$ has outdegree at least $2$, and $b$ has indegree at least $2$.
  > **Backward contraction.** Contracting an edge $(a, b)$ where $b$ has indegree $1$.
  > **Forward contraction.** Contracting an edge $(a, b)$ where $a$ has outdegree $1$."

- **Definition 5 (Homeomorphic embedding, p. 44:4):**
  > "A [directed] graph $G'$ is h-embedded in (or a topological minor of) $G$, if $G$ (or a graph isomorphic to $G$) can be derived from $G'$ by a sequence of the following operations:
  > **Addition.** The addition of a new edge joining two existing vertices.
  > **Subdivision.** Replacement of an edge $(a, b)$ by two edges $(a, x)$ and $(x, b)$.
  > **Terminal extension.** (only for 2-terminal graphs) Addition of a new edge $e$ joining $s$ or $t$ with a new vertex, which becomes the new source or target."

- **Definition 6 (Directed embedding, p. 44:4):**
  > "A directed graph $G'$ is d-embedded in a directed graph $G$ if $G'$ is isomorphic to $G$ or to a graph derived from $G$ by a sequence of the following operations:
  > **Addition.** Addition of a new edge $(a, b)$, such that there is no path $b$–$a$.
  > **Forward split.** Replacement of node $a \neq t$ with outdegree greater than zero, by two nodes $a_1$ and $a_2$ and an edge $(a_1, a_2)$, where $a_1$ retains all incoming edges, and $a_2$ retains at least one outgoing edge.
  > **Backward split.** Replacement of node $a \neq s$ with indegree greater than zero, by two nodes $a_1$ and $a_2$ and an edge $(a_1, a_2)$, where $a_2$ retains all outgoing edges, and $a_1$ retains at least one incoming edge."

  *(Note: The opening sentence of Definition 6 in the VoR inadvertently swaps the names $G$ and $G'$; as established by Figure 1b, Lemma 7, and Theorem 11, the intended meaning matches Definition 5: $G$ is isomorphic to $G'$ or to a graph derived from $G'$ by a sequence of addition, forward split, and backward split operations, with subdivision and terminal extension explicitly allowed as derived operations.)*

- **Lemma 4 (p. 44:3) & Lemma 7 (p. 44:4):** Directed acyclic graphs are closed under d-minor operations and under d-embedding operations.
- **Theorem 11 (p. 44:5):** For TDAGs $G$ and $G'$, $G'$ is d-embedded in $G$ if and only if $G'$ is a d-minor of $G$.

## Result Summary

**NO — false for both d-minors and d-embeddings** (and also for butterfly minors and h-embeddings), even when restricted to simple, planar, strictly 4-layered TDAGs of serial-parallel width $2$.

We construct the explicit family $\{G_n\}_{n \ge 2}$ where $G_n$ has vertices $\{s, t, u_0, \dots, u_{n-1}, v_0, \dots, v_{n-1}\}$ and edges
$$\{(s, u_i),\; (v_i, t),\; (u_i, v_i),\; (u_i, v_{(i+1) \bmod n}) : i \in \mathbb{Z}_n\}.$$
We prove a strict-reachability poset embedding lemma (**Lemma 1**): every d-minor, d-embedding, h-embedding, or butterfly minor relation $G' \preceq G$ between DAGs induces an injective map $\varphi : V(G') \hookrightarrow V(G)$ preserving strict directed reachability ($x <_{G'} y \implies \varphi(x) <_G \varphi(y)$). This immediately yields that $\{G_n\}_{n \ge 2}$ is an **infinite antichain** under all four relations (**Theorem 1**), and consequently gives a closed class $\mathcal{C}$ (within general digraphs, DAGs, TDAGs, planar TDAGs, or $\mathrm{SPW} \le 2$ TDAGs) whose exact set of minimal excluded d-minors (resp. d-embeddings) is the infinite set $\{G_n\}_{n \ge 2}$ (**Corollary 1**).

## Deliverables

- Full self-contained proof and counterexample: [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md)
- Zero-float pure-integer verification script: [verify.py](verify.py)

## Scope and Non-Claims

- We refute a directed Graph Minor Theorem (both finite excluded-minor characterization and well-quasi-ordering) for d-minors and d-embeddings — and simultaneously for butterfly minors and h-embeddings — over general digraphs, DAGs, TDAGs, planar TDAGs, and TDAGs of serial-parallel width at most $2$, under both unrooted and terminal-preserving conventions.
- Note that the vertices $s$ and $t$ of $G_n$ have degree $n$, and the parallel width of $G_n$ is $\mathrm{PW}(G_n) = 2n$. We do **not** claim to resolve well-quasi-ordering for bounded-degree digraphs/TDAGs, bounded parallel-width TDAGs, or TDAGs of serial-parallel width $1$ (directed series-parallel graphs).
- Verification is a written mathematical proof paired with exact finite Python checks on small instances ($n \le 8$, exhaustive d-minor closure of $G_3$); it is not formalized in a proof assistant and has not undergone external peer review.
