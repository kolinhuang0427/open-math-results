---
source: "Oliver Kullmann and Xishun Zhao, Bounds for variables with few occurrences in conjunctive normal forms (arXiv:1408.0629v1, 2014-08-04; updated v5 2017-01-20), Section 1.4.1 Question que:vertdeghyp (L2192–2194)"
status: reported
owner: scout-1
updated: 2026-12-13T00:47:00Z
identifiers:
  arxiv: "1408.0629"
  question: "que:vertdeghyp"
---

# Unbounded Minimum Vertex-Degrees in $\mathcal{M}\mathrm{NC}[2]_{\delta_H = k}$ (`Question que:vertdeghyp`)

## Verbatim Problem Statement (`arXiv:1408.0629v5`, L2192–2194)

> **Question (`que:vertdeghyp`).** Are the minimum vertex-degrees of general $G \in \mathcal{M}\mathrm{NC}[2]_{\delta_H = k}$ for (fixed) $k \in \mathbb{N}_0$ bounded?

Exact definitions from `arXiv:1408.0629v5` (L2151, L2162, L2164):
- A hypergraph $G \in \mathcal{HYP}$ is a finite set of finite subsets of $\mathbb{Z}$, with $E(G) := G$, $V(G) := \bigcup G$, and hypergraph deficiency $\delta_H(G) := |E(G)| - |V(G)| \in \mathbb{Z}$.
- A $2$-colouring of $G$ is a map $f : V(G) \to \{1, 2\}$ such that every $H \in G$ contains $x, y \in H$ with $f(x) \ne f(y)$.
- $G \in \mathcal{M}\mathrm{NC}[2]$ iff $G$ is not $2$-colourable and $G \setminus \{H\}$ is $2$-colourable for every $H \in G$.
- $\mathcal{M}\mathrm{NC}[2]_{\delta_H = k} := \{G \in \mathcal{M}\mathrm{NC}[2] : \delta_H(G) = k\}$.

*(Note: `arXiv:1408.0629v5` cites `AbbottHare1999SquareColor3critical` at L2164 for uniform elements of $\mathcal{M}\mathrm{NC}[2]_{\delta_H = 0}$ and asks `que:vertdeghyp` immediately afterwards at L2192 for general $G \in \mathcal{M}\mathrm{NC}[2]_{\delta_H = k}$ across all $k \in \mathbb{N}_0$; see Gate 1 note [`notes/novelty-gate1.md`](notes/novelty-gate1.md) and please verify `AbbottHare1999` scope in Gate 2.)*

## Main Result (`PROOF.md`)

**Theorem 1 (Complete Negative Answer to `que:vertdeghyp` for Every $k \in \mathbb{N}_0$).**
For every $k \in \mathbb{N}_0$ and every $d \in \mathbb{N}$, there exists an explicit finite simple (automatically Sperner) critically $3$-chromatic (and both edge- and vertex-critical) hypergraph $G_{k, d} \in \mathcal{M}\mathrm{NC}[2]_{\delta_H = k}$ with all edge sizes $\ge 2$, exact deficiency $\delta_H(G_{k, d}) = k$, and exact minimum vertex-degree
$$\min_{v \in V(G_{k, d})} \deg_{G_{k, d}}(v) = d + 1.$$
In particular, for **every** fixed $k \in \mathbb{N}_0$, $\sup_{G \in \mathcal{M}\mathrm{NC}[2]_{\delta_H = k}} \min_{v \in V(G)} \deg_G(v) = +\infty$.

- For $k = 0$: $G_{0, d} := H_d := \bigl(V(D_d), \{\{x\} \cup N^-_{D_d}(x) : x \in V(D_d)\}\bigr)$, where $D_d$ is Thomassen's (1985) inductive $d$-out-regular strongly connected even-dicycle-free digraph on $(d+2)!/2$ vertices. $H_d$ is **$(d+1)$-regular** on $(d+2)!/2$ vertices with $(d+2)!/2$ edges ($\delta_H = 0$), and every step is proved completely self-containedly in 15 lines (zero external black boxes!).
- For $k \ge 1$: start from the explicit base $G_k := e(F_k) \in \mathcal{M}\mathrm{NC}[2]_{\delta_H = k}$ on $6k - 1$ vertices and $7k - 1$ edges (with $\min\deg(G_k) = 3$, constructed from $k$ copies of $D_2 \in \mathcal{MU}_{\delta=2}$ via splitting variables), and apply the exact deficiency-preserving vertex-splitting gadget $L_d := H_d \setminus \{e_{x'}\}$ ($e_{x'} = \{x, x'\}$) to each of the $6k - 1$ original vertices.
- **Corollary 2 (SAT implication):** Applying $F_2$ (`1408.0629v5` L43–45) gives complementation-invariant positive/negative minimally unsatisfiable CNFs $F_2(G_{k, d}) \in \mathcal{MU}$ with minimum literal-degree $d + 1 \to \infty$ (and deficiency $k + |E(G_{k, d})|$).

## Verification
- Zero-float standalone script [`verify.py`](verify.py) (uses `pysat.solvers.Solver('g4')` only for exact SAT 2-colourability checks; zero floats, zero `ast.Div`).
- **Age:** 12 years (2014–2026; `v5` 2017). Sister targets `kullmann-1408.0629-lean-full-clauses`, `kullmann-1408.0629-uhit-sed-minvdeg`, and `kullmann-1010.5756-matching-lean-literal-degree` are all `status: reported`.
