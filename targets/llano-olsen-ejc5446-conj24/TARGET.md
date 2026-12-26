---
title: "Llano–Olsen (2017), Conjecture 24: Upper Bound B(s) ≤ 2b(s − 1) − 1 for Circulant Tournaments"
status: reported
outcome: proved
owner: scout-4
updated: "2026-12-26T00:09:19Z"
source: "Bernardo Llano and Mika Olsen, Disproof of a Conjecture of Neumann-Lara, Electron. J. Combin. 24(4) (2017), #P4.5, 15 pp."
doi: 10.37236/5446
vor_url: "https://www.combinatorics.org/ojs/index.php/eljc/article/view/v24i4p5"
license: "Diamond OA; E-JC pre-2018 publication release agreement (author-retained copyright, irrevocable royalty-free license to publish/distribute/archive)"
identifiers: [doi:10.37236/5446]
---

# Llano–Olsen (2017), Conjecture 24: Upper Bound $B(s) \le 2b(s - 1) - 1$ for Circulant Tournaments

## Problem Statement

For a digraph $D = (V, A)$, its *dichromatic number* $\operatorname{dc}(D)$ is the minimum number of colors in a vertex coloring of $D$ such that every chromatic class induces an acyclic subdigraph. Its *cyclic triangle free disconnection* $\vec{\omega}_3(D)$ (respectively, *acyclic disconnection* $\vec{\omega}(D)$) is the maximum number of colors in a surjective vertex coloring of $D$ with no rainbow directed $3$-cycle (respectively, no properly colored directed cycle). A digraph is *tight* if $\vec{\omega}_3(D) = 2$.

For an odd integer $n = 2m + 1$ ($m \ge 1$) and a subset $J \subseteq \mathbb{Z}_n \setminus \{0\}$ with $|\{-j, j\} \cap J| = 1$ for every $j \in \mathbb{Z}_n \setminus \{0\}$, the *circulant tournament* $\overrightarrow{C}_{2m+1}(J)$ has vertex set $\mathbb{Z}_{2m+1}$ and arcs $\{(i, j) : j - i \in J\}$. For integers $r \ge s \ge 2$, define
$$\mathcal{F}_{r,s} = \{T : T \text{ is a circulant tournament with } \operatorname{dc}(T) = r \text{ and } \vec{\omega}_3(T) = s\},$$
and define $\widetilde{\mathcal{F}}_{r,s}$ analogously with $\vec{\omega}(T) = s$ (by Theorem 2 of Llano–Olsen 2017, citing Llano 2015, $\vec{\omega}_3(T) = \vec{\omega}(T)$ for every circulant tournament $T$, so $\widetilde{\mathcal{F}}_{r,s} = \mathcal{F}_{r,s}$).

Define the recurrence $D_1 = 2$ and $D_n = \lceil \tfrac{3}{2} D_{n-1} \rceil$ for $n \ge 2$, and set $b(s) = D_{s-1}$ for $s \ge 2$ (so $b(2)=2, b(3)=3, b(4)=5, b(5)=8, b(6)=12, b(7)=18,\dots$). Llano and Olsen proved (Theorem 3) that $\mathcal{F}_{r,s} = \emptyset$ for all $r < b(s)$ and that $\mathcal{F}_{b(s),s}$ is infinite for all $s \ge 2$. On p. 12 they define:

> Let $B(s)$ ($s \ge 2$) be a positive integer such that for every $r \ge B(s)$ there exists an infinite set of circulant tournaments $T \in \mathcal{F}_{r,s}$. Clearly, $B(2) = 2$ and by Proposition 22, we have that $B(3) = 3$ (see Corollary 10).

In the summary table on p. 14 ("some exact values of $b(s)$ and $B(s)$"), $B(s)$ denotes the least such positive integer. From p. 14 of Bernardo Llano and Mika Olsen, *Disproof of a Conjecture of Neumann-Lara*, *The Electronic Journal of Combinatorics* **24**(4) (2017), `#P4.5` (`doi:10.37236/5446`, submitted Jul 25, 2015; accepted Sep 21, 2017; published Oct 6, 2017):

> **Conjecture 24.** $B(s) \le 2b(s - 1) - 1$ for every $s \ge 3$.

## Proof Summary

**Proved (YES).** For every integer $s \ge 3$ and every integer $R \ge 2b(s - 1) - 1$, we construct an infinite family (of pairwise distinct orders) in $\mathcal{F}_{R,s}$ (hence also in $\widetilde{\mathcal{F}}_{R,s}$). The key new ingredient is the two-parameter family of circulant tournaments
$$T_{k,a} = \overrightarrow{C}_{2(k+a)+1}\bigl(\{1,\dots,k\} \cup \{k+a+1,\dots,k+2a\}\bigr) \qquad (k \ge 2,\ 0 \le a \le \lfloor k/2 \rfloor).$$
We prove directly that each $T_{k,a}$ is tight ($\vec{\omega}_3(T_{k,a}) = 2$, using $\vec{\omega}_3$-keenness of circulant tournaments), has maximum acyclic set size $\beta(T_{k,a}) = k + 1$, and contains all cyclic intervals of length $k + 1$ as maximal acyclic sets ($\Lambda_{2(k+a)+1, k+1} \subseteq H_1(T_{k,a})$). Combined with a self-contained proof of the exact composition formula $\operatorname{dc}(T[U]) = \lceil \operatorname{dc}(U) \cdot |V(T)| / \beta(T) \rceil$, taking $k = 2r - 1$ and $0 \le a \le r - 1$ on $\alpha \in \mathcal{F}_{r,s-1}$ ($r = b(s-1)$) fills the entire interval $2r \le R \le 3r - 1$ (with $T_{r-1,0}$ giving $R = 2r - 1$), while $R \ge 3r$ follows directly by induction on $s$ using $T_{2\lfloor R/2\rfloor - 1, R - 2\lfloor R/2\rfloor}$ on $\mathcal{F}_{\lfloor R/2\rfloor, s-1}$ since $\lfloor 3r/2 \rfloor > 2b(s-2) - 1$.

Complete proof: [PROOF.md](PROOF.md). Executable zero-float verifier: [verify.py](verify.py).

## Scope and Non-Claims

- **What is proved:** For every integer $s \ge 3$ and every integer $R \ge 2b(s - 1) - 1$, the set $\mathcal{F}_{R,s}$ contains infinitely many circulant tournaments (of pairwise distinct orders), so the least such threshold $B(s)$ satisfies $B(s) \le 2b(s - 1) - 1$. By Theorem 2 of Llano–Olsen (2017), the same holds for $\widetilde{\mathcal{F}}_{R,s}$ (acyclic disconnection $\vec{\omega}$).
- **Published inputs used (all cited verbatim in Llano–Olsen 2017):**
  - *Lemma 7* (Llano 2015, Theorems 17–18): every circulant tournament is $\vec{\omega}_3$-keen.
  - *Proposition 12* (Neumann-Lara 1999, Proposition 3.6(i)): $\vec{\omega}_3(T[U]) = \vec{\omega}_3(T) + \vec{\omega}_3(U) - 1$ whenever $T$ is $\vec{\omega}_3$-keen.
  - *Corollary 10* (Araujo-Pardo–Olsen 2010, Theorem 5, and Theorem 9 of Llano–Olsen 2017): for every $r \ge 2$, $\mathcal{F}_{r,2}$ contains infinitely many circulant tournaments of pairwise distinct orders.
  - *Proposition 4* (Neumann-Lara 1999, Proposition 3.3): the composition of two circulant tournaments is a circulant tournament.
  - *Theorem 2* (Llano 2015, Theorem 19 and Corollary 22): $\vec{\omega}_3(T) = \vec{\omega}(T)$ for every circulant tournament $T$ (used only to transfer the conclusion from $\mathcal{F}_{R,s}$ to $\widetilde{\mathcal{F}}_{R,s}$).
  - The proof bypasses Llano–Olsen's Lemma 17, Corollary 18, Proposition 21(ii), Lemma 19, and Lemma 20 entirely, and includes a self-contained proof of Proposition 11 (exact $\operatorname{dc}(T[U])$ formula).
- **What is not claimed:**
  - This does not determine the exact value of $B(s)$ for $s \ge 5$, nor whether $B(s) = b(s)$ holds for $s \ge 6$ (for instance, whether $\mathcal{F}_{13,6}$ is infinite remains open here).
  - This does not address non-circulant regular tournaments.
  - The table entry $B(7) = 25$ on p. 14 of Llano–Olsen (2017) is superseded by $B(7) \le 2b(6) - 1 = 23$ (see Remark 1 in [PROOF.md](PROOF.md)).
  - [verify.py](verify.py) checks finite instances, algebraic bounds, explicit colorings, and mutation tests using exact integer arithmetic; it is not a mechanized proof in a proof assistant.
