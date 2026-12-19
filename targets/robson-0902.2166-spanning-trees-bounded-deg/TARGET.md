---
id: robson-0902.2166-spanning-trees-bounded-deg
title: "Robson's Vertex-Addition Conjecture (Conjecture 2) for All c ≤ d and Computer-Free Cut Bounds"
source: "John Michael Robson, 'Spanning Trees of Bounded Degree Graphs', arXiv:0902.2166v1 [cs.DM] (12 Feb 2009) / hal-00360110, §3.2 p. 3 (Conjecture 2), §3.3 pp. 4–5 (Cut Lemma), and §4 p. 7 (Conclusions bullets 2–3)"
age_years: 17
status: reported
owner: scout-1
---

# Target: Robson (2009) Conjecture 2 (`f_{c,d} = c ((d+1)/d)^{c-1}`) for ALL `1 ≤ c ≤ d`

## Verbatim Open Problem (`tools/.arxiv_cache/eprint/0902.2166/paper.txt`)

Section 3.2 (p. 3):
> **Conjecture 2:** $f_{c,d}$ is achieved when $G$ is $K_d$.
>
> Consider a graph $G$ with $c$ distinguished vertices $u_i$ $1 \le i \le c$ and $G'$ consisting of $G$, a new vertex $v$ and $c$ new edges $(v, u_i)$. Define the multiplying factor $f(G) = SP(G')/SP(G)$. When $G$ is $K_d$, we can prove by induction, using the electrical property, that $SP(G') = c d^{d-1-c} (d+1)^{c-1}$ so that our conjecture is that $f_{c,d} = c((d+1)/d)^{c-1}$.

Section 3.2 previously proved Conjecture 2 only for $c \le d \le 11$ by enumerating all induced subgraphs on $c$ vertices with degree $< d$ (up to `1,018,997,864` graphs for $c = 11$ via McKay's `geng`).

Section 4 (*Conclusions*, p. 7):
> It would be much more satisfactory to have general proofs of any of the three properties which we have conjectured or proved for small $d$:
> - $\beta_d$ is given by the complete graph $K_{d+1}$
> - Adding a new vertex of given degree to a graph $G$ multiplies $SP(G)$ by a factor which is minimised, over all graphs $G$ such that the resulting graph has degree bounded by $d$, when $G$ is $K_d$
> - Cutting a graph $G$ (of degree bounded by $d$) into two parts $G_1$ and $G_2$ gives the minimum possible value of $SP(G)/(SP(G_1)SP(G_2))$ when $G_1$ or $G_2$ is a single vertex.

## What Is Established (`PROOF.md`)

1. **Theorem 1 (Full resolution of Conjecture 2 / §4 bullet 2 for ALL $1 \le c \le d < \infty$):**
   For every integer $d \ge 1$, every $1 \le c \le d$, and every connected graph $G$ with $c$ distinct distinguished vertices $U = \{u_1, \dots, u_c\}$ such that $G[U]$ is simple and $\deg_G(u_i) \le d - 1$ for all $1 \le i \le c$ (no degree bound is required on $V(G) \setminus U$, and parallel edges incident to $V(G) \setminus U$ are even permitted), letting $G'$ be formed by adding a new vertex $v$ adjacent to each $u_i$,
   $$\frac{\tau(G')}{\tau(G)} \;\ge\; f_{c,d} \;:=\; c \left(\frac{d+1}{d}\right)^{c-1},$$
   with equality if and only if $G[U] \cong K_c$ and the Schur complement $M$ of $L_G$ onto $U$ equals $d I_c - \frac{d}{c} J_c$ (in particular, $G = K_d$ attains equality, and when $\deg_G(u_i) = d - 1$ for all $i$, equality holds iff $G[U] \cong K_c$ and all $u_i$ connect identically to the same $d - c$ vertices of $V(G) \setminus U$ — recovering and extending Robson's pp. 3–4 characterization to all $d \ge 1$). The proof is 10 lines of elementary linear algebra (Schur complement + Matrix-Tree + Loewner monotonicity + Weyl + trace + Jensen on $\ln(1 + 1/x)$), completely eliminating the `1,018,997,864`-graph search, the $k$-clique limit, and Feder–Mihail negative association.
2. **Theorem 2 (All-$d$ Cut Lemma for one-sided-distinct cuts and all cuts of size $c \le 4$, §3.3 / §4 bullet 3):**
   For every $d \ge 1$, every $1 \le c \le d$, and every connected simple graph $G$ with $\Delta(G) \le d$ partitioned into connected subgraphs $G_1, G_2$ by an edge-cut $C$ of size $c$, we prove $\tau(G) \ge f_{c,d}\,\tau(G_1)\,\tau(G_2)$ whenever (a) all $c$ edges of $C$ have distinct endpoints in $G_1$ or all $c$ have distinct endpoints in $G_2$ (including all stars, matchings, and forests of stars centered on one side), OR (b) $c \in \{1, 2, 3, 4\}$ and $d \ge c$ (including $c = d$!). In particular, **Corollary 3** gives a 100% computer-free proof of Robson's theorem $\beta_3 = 16^{1/3}$ (§3.5 p. 7).

## Explicit Non-Claims

- **Conjecture 1 / §4 bullet 1 ($\beta_d = (d+1)^{2/d}$ for $d \ge 4$)** is NOT claimed.
- **The general Cut Lemma / §4 bullet 3 for cuts of size $5 \le c \le d$** where neither side has $c$ distinct endpoints is NOT claimed (and Robson's 3-bullet inclusion-exclusion bound fails for large $c = d$, e.g. $c = d = 10, a = b = 4$).
- **Robson's Table 2 bounds for $4 \le d \le 11$** are not re-proved in `PROOF.md` (they depend on the general Cut Lemma for $5 \le c < d$).
- **Disconnected graphs $G$** are excluded (Robson assumes connected $G$ so $\tau(G) > 0$).

## Gate 1 Novelty Check

- `targets/` and `RESULTS.md`: 0 matches for `robson` / `0902.2166`.
- Web search (`"Spanning Trees of Bounded Degree Graphs" "conjecture" "cyclomatic"`, `"c((d+1)/d)" "spanning trees" "degree"`, `"Robson" "2009" "spanning trees" "bounded degree"`): 0 follow-up resolutions found; only the original 2009 arXiv/HAL preprint appears.
