---
id: cfmy-0809.2493-bounded-rainbow-diameter
title: "Bounded rainbow diameter (strong rainbow connection) under linear minimum degree"
source: "arXiv:0809.2493v1 §4 L991–1005 (15 Sep 2008); arXiv:0902.1255v2 §6 L846–860 (7/17 Feb 2009); STACS 2009; J. Comb. Optim. 21:330–347 (2011) doi:10.1007/s10878-009-9250-9; Li–Sun arXiv:1101.5747v2 Conj. thm152 L1471–1474; Li–Shi–Sun Graphs Combin. 29:1–38 (2013) doi:10.1007/s00373-012-1243-2; Li–Sun Theory Appl. Graphs 4(1) (2017)"
posed_date: 2008-09-15
age_years: 18.26
status: reported
verdict: FALSE
domain: combinatorics/graph-theory
scout: scout-5
prover: scout-5
---

# Bounded Rainbow Diameter Conjecture (CFMY 2008)

## Statement (verbatim from `arXiv:0809.2493v1`, §4, L991–1005)

> A parameter related to rainbow connection is the *rainbow diameter*. In this case we ask for an edge coloring so that for any two vertices, there is a rainbow *shortest* path connecting them. The rainbow diameter, denoted $rd(G)$ is the smallest number of colors used in such a coloring. ... It would be interesting to prove a version of Theorem `\ref{thm:main}` for rainbow diameter. We conjecture that, indeed, if $G$ is a connected graph with minimum degree at least $\epsilon n$ then it has a bounded rainbow diameter.

Here Theorem `\ref{thm:main}` (`arXiv:0809.2493v1`, L143–149) states: for every $\epsilon > 0$ there is a constant $C = C(\epsilon)$ such that if $G$ is a connected $n$-vertex graph with minimum degree at least $\epsilon n$, then $rc(G) \le C$. The parameter $rd(G)$ is identically the *strong rainbow connection number* $\mathrm{src}(G)$ (Chartrand–Johns–McKeon–Zhang 2008).

## Resolution Summary

**FALSE** — see [PROOF.md](PROOF.md) and [verify.py](verify.py).

- **Theorem 1 (100% self-contained, zero external theorems):** For every $\varepsilon \in (0, 1/4)$ and every $C \ge 1$, the simple undirected split graph $G_{m,b}$ (universal vertex $w$, independent set $U = \{(i,j) : 1 \le i < j \le 2m\}$, clique $B = \binom{[2m]}{m} \times [b]$, edge $(i,j)-(S,r)$ iff $i \in S$ and $j \notin S$) satisfies $\mathrm{diam}(G_{m,b}) = 2$, $\delta(G_{m,b}) = \kappa(G_{m,b}) > \varepsilon n$, and $\mathrm{rd}(G_{m,b}) = \mathrm{src}(G_{m,b}) \ge \lceil \log_2(2m) \rceil \ge C + 1$ (taking $m = 2^C$ and suitable $b$; for $b = 1$, every $m \ge 2$ gives $\delta(G_{m,1}) > n/8$). For every triple $1 \le i < j < k \le 2m$, $(i,j)-w-(j,k)$ is the unique shortest path, forcing $f(i,j) := c(w,(i,j))$ to properly color the shift graph $\mathrm{Sh}(2m)$; the color sets $C_j = \{f(i,j) : 1 \le i < j\}$ are pairwise distinct subsets of $[t]$, giving $2m \le 2^t$.
- **Theorem 2 (sharp threshold strengthening to every $\varepsilon \in (0, 1/2)$):** Replacing $U, B$ by $U = \binom{[r]}{s}$ and $B = [r] \times [b]$ ($r = 2s + k$, edge $A-(i,j)$ iff $i \in A$) forces a proper coloring of the Kneser graph $KG(r, s)$, yielding $\mathrm{rd}(H_{r,s,b}) \ge r - 2s + 2 = k + 2$ via Lovász's theorem (1978) with $\delta(H_{r,s,b}) = \kappa(H_{r,s,b}) > \varepsilon n$ and $\mathrm{diam}(H_{r,s,b}) = 2$.

## Scope / Non-claims

- Does **not** address the Dirac threshold $\delta(G) \ge (n - 1)/2$ (cf. Question `q:strong-rainbow` in Barát–Boyadzhiyska–Freschi, `arXiv:2609.11437v1`, Sep 2026) or regular graphs.
- Paywalled Springer VoR PDF `10.1007/s10878-009-9250-9` and `10.1007/s00373-012-1243-2` were not read directly; exact wording checked in cached `arXiv:0809.2493v1`, `arXiv:0902.1255v2`, and `arXiv:1101.5747v2` (see [notes/scout-5-screen.md](notes/scout-5-screen.md)).
