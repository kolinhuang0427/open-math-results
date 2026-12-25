---
status: reported
owner: audit-4
updated: "2026-12-25T22:54:36Z"
outcome: proved
source: "Eric Angel, Evripidis Bampis, Bruno Escoffier, and Michael Lampis, Parameterized Power Vertex Cover, Discrete Mathematics and Theoretical Computer Science (DMTCS) 20:2 (2018), #10, pp. 1–18"
received: "2018-02-01"
revised: "2018-05-29; 2018-09-21"
accepted: "2018-09-21"
published: "2018-10-08"
conference_version: "42nd International Workshop on Graph-Theoretic Concepts in Computer Science (WG 2016), LNCS 9941, pp. 97–108 (doi:10.1007/978-3-662-53536-3_9)"
doi: "10.23638/DMTCS-20-2-10"
vor_url: "https://dmtcs.episciences.org/4256"
vor_pdf_url: "https://dmtcs.episciences.org/4256/pdf"
license: "CC BY 4.0"
issn: "1365-8050"
identifiers:
  - "doi:10.23638/DMTCS-20-2-10"
  - "arXiv:1801.10476v4"
---

# Open Problem: Pure Quadratic Kernel for Power Vertex Cover (PVC)

## Source Statement

From Eric Angel, Evripidis Bampis, Bruno Escoffier, and Michael Lampis, *"Parameterized Power Vertex Cover"*, *Discrete Mathematics and Theoretical Computer Science* **20:2** (2018), `#10`, pp. 1–18 (`doi:10.23638/DMTCS-20-2-10`, `arXiv:1801.10476v4`, `CC BY 4.0`).

### Problem Definition (Section 2, p. 3, and Section 5, p. 13)

In **Directed Power Vertex Cover (DPVC)**, we are given an undirected simple graph $G = (V, E)$ and for each edge $(u, v) \in E$ two positive integer values $w_{u, v}$ and $w_{v, u}$. A feasible solution is a power assignment $p : V \to \mathbb{Z}_{\ge 0}$ such that for every edge $(u, v) \in E$, either $p_u \ge w_{u, v}$ or $p_v \ge w_{v, u}$; the objective is to minimize the total power $\sum_{v \in V} p_v$. When $w_{u, v} = w_{v, u} = w_e$ for every edge $e = (u, v) \in E$, the problem is the symmetric **Power Vertex Cover (PVC)** problem.

In Sections 5 and 6 (pp. 13–16), the problem is parameterized by $k$, the number of vertices receiving a strictly positive power value ($|\mathrm{supp}(p)| \le k$, where $\mathrm{supp}(p) := \{v \in V : p_v > 0\}$), with total power budget $P$ (and note that since weights are positive integers, $k \le P$, so a kernel parameterized by $k$ also yields a kernel parameterized by $P$).

### Open Question (Section 6, pp. 15–16, verbatim)

In Theorem 10 (pp. 15–16), Angel et al. give a polynomial-time kernelization algorithm for DPVC that applies $\mathrm{Adjust}(u, w_{k+1})$ to vertices of degree at least $k + 1$ and removes isolated vertices, producing a DPVC kernel with $O(k^2)$ vertices. Because $\mathrm{Adjust}(u, w_{k+1})$ decreases edge weights asymmetrically on $u$'s side only, applying Theorem 10 to a symmetric PVC instance outputs an asymmetric DPVC instance rather than a PVC instance. Immediately following the proof of Theorem 10 (p. 16), the authors state:

> "We observe that the above theorem gives a *bi-kernel* also for PVC. We leave it as an open question whether a pure quadratic kernel exists for PVC."

## Resolution

**YES.**

We prove that **Power Vertex Cover (PVC)** parameterized by $k$ admits a **pure quadratic kernel** — outputting an equivalent symmetric PVC instance $(G', w', P', k')$ itself — in polynomial time:

1. **Pure $O(k^2)$-Vertex, $O(k^2)$-Edge Cost-Preserving Kernel (Theorem 1):** Using an iterative **two-leaf threshold gadget** (replacing all incident edges of weight $\le w_{k+1}(u)$ at any unmarked vertex $u$ of degree $\ge k + 1$ by two fresh pendant leaves adjacent to $u$ with symmetric edge weight $w_{k+1}(u)$), we produce in $O(\min(k, n)(n + m) + m \log n)$ time an equivalent symmetric **PVC** instance $(G', w', P', k')$ with **at most $k^2 + 3k$ vertices** and **at most $k^2 + 2k$ edges** (for all $k \ge 1$; at most $2$ vertices and $1$ edge for $k = 0$), preserving $k' \le k$, $P' \le P$, and using only a subset of the original positive integer edge weights. Both bounds $k^2 + 3k$ vertices and $k^2 + 2k$ edges are tight for every $k \ge 1$. Moreover, on non-trivial outputs the reduction preserves the exact cardinality-constrained optimum $\mathrm{OPT}_{\le k}(G') = \mathrm{OPT}_{\le k}(G)$ (as well as the unconstrained optimum $\mathrm{OPT}(G') = \mathrm{OPT}(G)$ whenever $\mathrm{OPT}(G) = \mathrm{OPT}_{\le k}(G)$), and setting $k = P$ immediately yields a pure $O(P^2)$-vertex, $O(P^2)$-edge kernel parameterized by total power $P$.
2. **Strict Polynomial-Bit-Size Pure Kernel (Theorem 2):** Because the reduced pure-PVC graph $G'$ from Theorem 1 has at most $m' \le k^2 + 2k$ edges, applying the Frank–Tardos (1987) simultaneous Diophantine approximation algorithm to the $(m' + 1)$-dimensional vector $(w'(e_1), \dots, w'(e_{m'}), P)$ with $\ell_1$-norm threshold $N = \max(k + 2, 3)$ compresses all weights and the budget in strongly polynomial time into positive integers of bit-length $O(k^6)$, yielding an equivalent pure **PVC** kernel with at most $k^2 + 3k$ vertices, at most $k^2 + 2k$ edges, and total bit-size $O(k^8)$. *(Prior art attribution: Frank–Tardos weight compression for PVC was previously established by Bentert, van Bevern, Fluschnik, and Nichterlein, Discrete Appl. Math., 2023, `arXiv:1910.00277`, Lemma 5.13; however, their Proposition 5.14 treated Angel et al.'s Theorem 10 asymmetric DPVC bi-kernel as a pure-PVC vertex kernel without giving a symmetric $O(k^2)$-vertex reduction. Our Theorem 1 supplies the missing pure symmetric PVC vertex/edge kernel, completing both Angel et al.'s Section 6 open question and the polynomial-bit-size pure kernel for PVC.)*

See [PROOF.md](PROOF.md) for the complete proof and [verify.py](verify.py) for independent exact computational verification.

## Scope and Non-Claims

- **Settled here:** Affirmative resolution of the Section 6 (p. 16) open question asking whether PVC admits a pure quadratic kernel (both as an exact-weight $O(k^2)$-vertex / $O(k^2)$-edge pure kernel matching Theorem 10's vertex-kernel setting, and — via Frank–Tardos weight compression — as a strict $\mathrm{poly}(k)$-bit pure kernel).
- **Not claimed here:**
  - We do **not** establish a linear ($O(k)$-vertex) kernel for PVC or DPVC (discussed after Theorem 10 on p. 16).
  - We do **not** resolve the separate Section 5 (p. 14) open question asking whether DPVC is solvable in single-exponential time $O^*(c^k)$ or $O^*(c^n)$.
  - Our pure-PVC kernel size is $O(k^2)$ vertices and $O(k^2)$ edges (with $O(k^8)$ total bits after Frank–Tardos weight compression); we do not claim a quadratic *bit-size* kernel when arbitrary exponential edge weights are part of the input.
