---
slug: farago-cjtcs2010.005-geom-pos
status: reported
verdict: answered-no
owner: scout-1
updated: 2026-12-25T09:33:17Z
source: András Faragó, "On the Structure of Classes of Random Graphs", Chicago Journal of Theoretical Computer Science (CJTCS) 2010, Article 5, pp. 1–15 (Special Issue for CATS 2009)
doi: 10.4086/cjtcs.2010.005
license: CC-BY (pure diamond-OA; no paywalled journal extension found)
year: 2010
open_problem: Section 5, Open problem 2 (p. 14)
---

# Do Local Name-Invariant or Free Geometric Random Graphs Have Positively Correlated Edges?

## Problem Statement (verbatim, p. 14)

> **Open problem 2.** Is it true that in every local and name invariant geometric model the edges are positively correlated? In other words, does $\mathbf{GEOM}(loc, inv) \preceq \mathbf{POS}$ hold? Or does at least $\mathbf{GEOM}(loc, free) \preceq \mathbf{POS}$ hold?

Here (Definitions 2.2–2.8, 2.14, pp. 3–7):
- $M \in \mathbf{GEOM}(loc)$: $Y_{ij}^{(n)} = f^{(n)}(X_i, X_j, \xi_{ij}) \in \{0,1\}$ (symmetric, $i \neq j$, i.i.d. $\xi_{ij} \sim U[0,1]$ independent of $X_1, X_2, \dots$; $f^{(n)}$ has no access to $i, j$).
- $M \in \mathbf{GEOM}(inv)$: node variables $X_1, X_2, \dots$ are exchangeable.
- $M \in \mathbf{GEOM}(free)$: node variables $X_1, X_2, \dots$ are mutually independent.
- $M \in \mathbf{POS}$: for every $n$ and every set $e_1, \dots, e_k$ of distinct edges of $G_n$, $\Pr(e_1, \dots, e_k) \ge \Pr(e_1)\cdots\Pr(e_k)$.
- $C_1 \preceq C_2$: for every $M_1 \in C_1$ there exists $M_2 \in C_2$ with $M_1 \sim M_2$, where $M_1 \sim M_2$ means $\Pr(G_n = G) = \Pr(\widetilde{G}_n = G)$ for every $n$ and every graph $G$ up to isomorphism.

## Answer

**NO** to both questions: $\mathbf{GEOM}(loc, inv) \not\preceq \mathbf{POS}$ and $\mathbf{GEOM}(loc, free) \not\preceq \mathbf{POS}$.

The random complete bipartite graph $M^*$ ($S = \{0,1\}$, $X_1, X_2, \dots \stackrel{\text{i.i.d.}}{\sim} \mathrm{Bernoulli}(1/2)$, $f^{(n)}(x,y,z) = \mathbf{1}[x \neq y]$) lies in $\mathbf{GEOM}(loc, free) \cap \mathbf{GEOM}(loc, inv)$, fails $\mathbf{POS}$ directly for every $n \ge 3$ on any triangle ($\Pr(e_{12}, e_{23}, e_{13}) = 0 < 1/8$), and admits **no** equivalent model $\widetilde{M} \in \mathbf{POS}$ with $\widetilde{M} \sim M^*$ for any $n \ge 4$ (because any labeled copies $H_1 \cong K_{1,n-1}$ and $H_2 \cong K_{2,n-2}$ in the support force a triangle $K_3 \subseteq E(H_1) \cup E(H_2)$ of positive-probability edges while $\Pr(K_3 \subseteq \widetilde{G}_n) = 0$).

See [PROOF.md](PROOF.md) for the complete proof (plus sharpness remarks on $n = 3$ and $k = 2$) and [verify.py](verify.py) for exact zero-float `Fraction` verification.
