---
status: reported
owner: attack-b-4
updated: 2026-12-14T07:05:00Z
origin: doi:10.1142/S0129054109006437
authors: Yoshio Okamoto (Dagstuhl Seminar 08431); Heidi Gebauer & Yoshio Okamoto
title: "Forest Counting in Graph Classes (Dagstuhl Seminar 08431 Open Problems)"
year: 2008
venue: "DagSemProc.08431.3, pp. 7–8 (2008) / Int. J. Found. Comput. Sci. 20(1):25–44 (2009)"
age_years: 18.1
topic: "Complexity (#P-complete vs. P-time) of counting forests (#Forests = T_G(2, 1)) in cographs and in unit interval graphs"
---

# `okamoto-2008-forest-counting`

## Verbatim Open Problem (`DagSemProc.08431.3`, Yoshio Okamoto, 2008, p. 7; Remark p. 8)

> **Forest Counting in Graph Classes:** *"Input: A undirected graph $G = (V, E)$ from a fixed graph class $\mathcal{G}$. Output: The number of forests in $G$. Here, a forest means an edge-subset $F \subseteq E$ that does not embrace any cycle.*
> ***Question: Is the problem `#P`-complete or polynomial-time solvable when $\mathcal{G}$ is the class of cographs? What if $\mathcal{G}$ is the class of unit interval graphs?***"

*(Known context: `Gebauer & Okamoto` *IJFCS* 2009 proved `#Forests` is `#P`-complete on chordal graphs and regular graphs, and gave $O^*(1.9706^m)$ for unit interval graphs. `Giménez, Hliněný, & Noy` *SIDMA* 2006 gave $\exp(O(n^{2/3}))$ for the Tutte polynomial and forest counting on cographs.)*

## Resolution Summary (`PROOF.md` + `verify.py`)

- **Cographs completely resolved in deterministic polynomial time (`FP`) — improving $\exp(O(n^{2/3}))$ to $O(n^3)$ arithmetic / $O(n^5 \log^2 n)$ bit operations for `#Forests(G) = T_G(2, 1)`, and $O(n^4)$ arithmetic / $O(n^6 \log^2 n)$ bit operations for the entire $y = 1$ Tutte line $T_G(x, 1)$ (all $k$-component forest counts $f_j(G)$ simultaneously)!**
- **Core Theorem 1 (Universal Two-Term Forest-Join Identity, valid for ANY two finite simple graphs $G_1, G_2$):** With $P_G(w, u) := \sum_{F \in \mathcal{F}(G)} w^{|F|} \prod_{C \in \mathrm{cc}(F)} (1 + |C| u)$ and $H_G(w, u) := (n P_G(w, u) - \partial_u P_G(w, u))/u \in \mathbb{Z}[w, u]$,
  $$P_{G_1 \bowtie G_2}(w, x) \;=\; \Bigl[e^{-w\,\partial_u \partial_v}\bigl(P_{G_1}(w, u)\, P_{G_2}(w, v) - w^2 H_{G_1}(w, u)\, H_{G_2}(w, v)\bigr)\Bigr]_{u = x + w n_2,\; v = x + w n_1},$$
  proved completely self-containedly from Euler's tree identity $|V(C)| - |E(C)| = 1$, Cauchy–Binet All-Minors Matrix-Tree Theorem (Lemma 1), and a 1-line rank-1 Schur complement (Lemma 2).
- **Explicit open scope boundaries:** Does **not** settle Okamoto's second question on **unit interval graphs** (whose staircase Ferrers-cut Hankel matrix has near-full Bell rank $2/2, 5/5, 14/15$ for $n = 2, 3, 4$) or off-$y = 1$ Tutte evaluations $T_G(x, y)$ ($y \neq 1$) on cographs.

## Gate 1 Novelty Receipt (`2026-12-13T16:47Z`)

- Standalone untruncated `git show origin/main:RESULTS.md`: `0` hits.
- `targets/`: `0` collisions.
- `watch/snapshots/hexagonmath/works.json`: `2/2` orthogonal (`2612.00103`, `2611.00771`).
- **`S2 DOI:10.1142/S0129054109006437` (`200 OK`):** ALL `3/3` citers inspected & orthogonal (`2019` bounded tw, `2016` parameterized counting, `2007` Björklund+).
- `arXiv` API: `0` relevant hits.
- `gh api search/issues`: `1/1` (`ARCHIVED`) + top `10/10` = noise.
- `google_search`: `0` resolutions in 18.1 years.
- **Flags for Gate 2:** Check `S2` for `Giménez–Hliněný–Noy` *SIDMA* 2006 (`10.1137/050645208`) + `DagSemProc.08431.3` + `gh api search/code` + `isitsolved`.
