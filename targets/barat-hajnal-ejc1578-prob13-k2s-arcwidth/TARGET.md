---
title: "Barát–Hajnal (2001), Problem 13: Edge Deletions from K_{2s} Preserving Arc-Width"
status: reported
outcome: proved
owner: scout-2
updated: "2026-12-25T22:58:12Z"
source: "János Barát and Péter Hajnal, The arc-width of a graph, Electron. J. Combin. 8 (2001), #R34, 8 pp."
doi: 10.37236/1578
vor_url: "https://www.combinatorics.org/ojs/index.php/eljc/article/view/v8i1r34"
license: "Diamond OA; E-JC pre-2018 publication release agreement (author-retained copyright, irrevocable royalty-free license to publish/distribute/archive)"
identifiers: [doi:10.37236/1578]
---

# Barát–Hajnal (2001), Problem 13: Edge Deletions from $K_{2s}$ Preserving Arc-Width

## Problem Statement

An *arc-representation* of a finite simple graph $G = (V, E)$ maps each vertex $v \in V$ to a closed proper arc $\rho(v) = \operatorname{arc}(l(v), r(v))$ of the circle $S^1$ (with $l(v)$ its counterclockwise endpoint and $r(v)$ its clockwise endpoint) such that $\rho(u) \cap \rho(v) \neq \emptyset$ for every edge $uv \in E$. The *width* of a point $p \in S^1$ is $w_\rho(p) := |\{v \in V : p \in \rho(v)\}|$, the width of $\rho$ is $W(\rho) := \max_{p \in S^1} w_\rho(p)$, and the *arc-width* of $G$ is $aw(G) := \min_\rho W(\rho)$. (Restricting to closed proper arcs does not change $aw(G)$; see Section 1, p. 2 of the paper.)

Lemma 10 (p. 4) states that $aw(K_n) = \lfloor n/2 \rfloor + 1$ (so $aw(K_{2s}) = s + 1$), and Theorem 12 (p. 5) proves $aw(K_{s,s}) = s$. From Section 4 (*Concluding remarks*, p. 7) of János Barát and Péter Hajnal, *The arc-width of a graph*, *The Electronic Journal of Combinatorics* **8** (2001), `#R34`, 8 pp. (`doi:10.37236/1578`, submitted January 23, 2001; accepted June 13, 2001):

> The results of Lemma 10 and Theorem 12 show that $K_{s,s}$ has much fewer edges than $K_{2s}$, but its arc-width is less only by one. Hence we ask the following:
>
> **Problem 13** *How many edges of $K_{2s}$ can be deleted without decreasing the arc-width?*

## Verdict

**Exact answer: $s - 1$** (for every integer $s \ge 1$).

More precisely, for every integer $s \ge 1$:
1. For **every** edge subset $F \subseteq E(K_{2s})$ with $|F| \le s - 1$, one has $aw(K_{2s} - F) = s + 1 = aw(K_{2s})$.
2. For any perfect matching $M \subseteq E(K_{2s})$ (so $|M| = s$), one has $aw(K_{2s} - M) = s < s + 1$.

Thus $s - 1$ is the maximum number of edges that can be arbitrarily deleted from $K_{2s}$ without decreasing its arc-width, and $s$ is the minimum number of edge deletions from $K_{2s}$ that decreases its arc-width.

## Proof Overview

See [PROOF.md](PROOF.md) for the complete self-contained proof and [verify.py](verify.py) for the pure-integer verification script.

1. **General double-counting lower bound (Proposition 1):** For any integers $n \ge 1$, $k \ge 1$ and any $F \subseteq E(K_n)$, if $aw(K_n - F) \le k$ (allowing even improper arcs equal to $S^1$), then
   $$2|F| \ge n(n - 2k + 1).$$
   For proper closed arcs, let $L_v = \{w \neq v : l(v) \in \rho(w)\}$, $R_v = \{w \neq v : r(v) \in \rho(w)\}$, and $C_v = \{w \neq v : \rho(w) \subseteq \rho(v) \setminus \{l(v), r(v)\}\}$. Connectivity forces $N_G(v) \subseteq L_v \cup R_v \cup C_v$, and the width bound gives $|L_v|, |R_v| \le k - 1$, so
   $$|L_v \cap R_v| - |C_v| + (n - 2k + 1) \le \deg_F(v).$$
   Reversing ordered pairs $(v, w) \mapsto (w, v)$ injects $\{(v, w) : w \in C_v\}$ into $\{(w, v) : v \in L_w \cap R_w\}$, so $\sum_v |L_v \cap R_v| \ge \sum_v |C_v|$. Summing over $v \in V$ yields $2|F| \ge n(n - 2k + 1)$.
2. **Lower bound for $K_{2s} - F$:** Setting $n = 2s$ and $k = s$ yields $|F| \ge s$ whenever $aw(K_{2s} - F) \le s$. Setting $n = 2s$ and $k = s - 1$ yields $|F| \ge 3s$ whenever $aw(K_{2s} - F) \le s - 1$.
3. **Matching upper bounds:** On $S^1 = \mathbb{R}/(2s\mathbb{Z})$, the arcs $\rho_0(j) = [j, j+s]$ ($0 \le j \le 2s - 1$) witness $aw(K_{2s}) \le s + 1$ (giving $aw(K_{2s} - F) = s + 1$ for all $|F| \le s - 1$), and the paired arcs $\rho(x_j) = [j, j+s-1]$, $\rho(y_j) = [j+s, j+2s-1]$ ($0 \le j \le s - 1$) witness $aw(K_{2s} - M) \le s$ (hence $aw(K_{2s} - M) = s$).

## Scope and Non-Claims

- This proof resolves **Problem 13** under the worst-case deletion formulation (the maximum $m$ such that $aw(K_{2s} - F) = aw(K_{2s})$ for every $F \subseteq E(K_{2s})$ of size $|F| \le m$, equivalently $\min\{|F| : aw(K_{2s} - F) < aw(K_{2s})\} - 1$).
- It makes **no claim** about the separate existential variant $\max\{|F| : aw(K_{2s} - F) = s + 1\}$ (for instance, classifying all $F$ of size $|F| = s$ with $aw(K_{2s} - F) = s$ versus $s + 1$).
- It makes **no claim** about Problem 14 or Problem 15 of the paper.
- The checks in [verify.py](verify.py) are finite exact integer verifications (constructions for $s \le 12$, double-counting checks on sampled and exhaustive discrete arc families, and base-case checks); the general theorem for all $s \ge 1$ rests entirely on the deductive proof in [PROOF.md](PROOF.md).
