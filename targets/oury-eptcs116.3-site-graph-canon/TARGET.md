---
slug: oury-eptcs116.3-site-graph-canon
title: "Sub-Quadratic Canonical Labelling of Site Graphs and Complexity of Parallel Edge Enumeration (Oury, Pedersen & Petersen, CompMod 2013 / EPTCS 116.3)"
source: "Nicolas Oury, Michael Pedersen, and Rasmus Petersen, 'Canonical Labelling of Site Graphs', CompMod 2013, EPTCS 116 (2013), pp. 13–28, doi:10.4204/EPTCS.116.3, arXiv:1306.2405"
status: reported
owner: scout-3
updated: "2027-01-02T04:20:06Z"
age_years: 13.5
doi: "10.4204/EPTCS.116.3"
vor_url: "https://doi.org/10.4204/EPTCS.116.3"
vor_pdf_url: "https://arxiv.org/pdf/1306.2405.pdf"
vor_pdf_sha256: "0bcb5e460d34806bc05c0064581ce56f11c67440b1a62d38d7a7607cd83c1c8e"
arxiv_src_sha256: "a04aa42c7379da8b42065b8bcdc62902b6f43e66d09265508e09d5f7bfdecda4"
license: "EPTCS Open Access (author-retained copyright; perpetual electronic distribution via EPTCS/arXiv)"
identifiers:
  - "doi:10.4204/EPTCS.116.3"
  - "arXiv:1306.2405"
  - "venue:CompMod 2013, EPTCS 116:13-28"
  - "age_years: 13.5"
---

# Sub-Quadratic Canonical Labelling of Site Graphs & Parallel Edge Enumeration

## Primary Source Statements (Verbatim)

From Nicolas Oury, Michael Pedersen, and Rasmus Petersen, *"Canonical Labelling of Site Graphs"*, *CompMod 2013*, *EPTCS* **116** (2013), pp. 13–28 (`doi:10.4204/EPTCS.116.3`, `arXiv:1306.2405`, VoR PDF `234,184` bytes, 16 pp.; VoR §3.3 pp. 19–20, §4.3 p. 24, §5 p. 24):

> **Parallel Algorithm Complexity Open Question (VoR §3.3, pp. 19–20):** "The key question is how Algorithm 3 behaves in cases where there are *few* automorphisms, i.e. when the number of automorphisms is sub-linear in the number of vertices. One can hypothesise that asymmetry is then discovered sufficiently early to yield an $O(|V_G|\cdot\log(|V_G|))$ time complexity. If so, an overall $O(|V_G|\cdot\log(|V_G|))$ algorithm is obtained by running the pairwise and the parallel algorithms simultaneously, terminating when the first of the two algorithms terminates. However, this question remains open. Therefore also the question of whether a sub-quadratic time complexity bound exists in the general case remains open."

> **Few-Bisimulations Conjecture (VoR §4.3, p. 24):** "Finally, we note that there is an open question of how the parallel edge enumeration algorithm behaves on graphs with 'few' bisimulations. We conjecture that the algorithm may in these cases run in $O(|V_G|\cdot\log(|V_G|))$ time."

> **Conclusions (VoR §5, p. 24):** "However, the question of how the parallel algorithm performs in cases with few automorphisms remains open. If it is found to run in $O(|V_G|\cdot\log(|V_G|))$ time, this yields an overall $O(|V_G|\cdot\log(|V_G|))$ average-case algorithm and hence resolves the open question of whether such an algorithm exists."

## Definitions (VoR §3.1–§3.3 & Appendix A, pp. 17–19, 26)

- **Site graph (`Def. 16`, p. 26):** $S = (V, E, \varphi_p)$ with disjoint linearly ordered protein/site name sets $(\Sigma_p, \le_p)$, $(\Sigma_s, \le_s)$, vertex labelling $\varphi_p : V \to \Sigma_p$, and undirected site-labelled edges $E \subseteq \binom{V \times \Sigma_s}{2}$ that are pairwise disjoint (each site appears at most once per vertex). Reduces in linear time/size (`Prop. 18`, p. 27) to edge-coloured directed graphs $G = (V_G, E_G, \varphi_G)$ with $|E_G| = O(|V_G|)$ (for fixed $|\Sigma_s|$).
- **BFS Edge Enumerator (`Alg. 1`, p. 17):** From start vertex $v$, dequeues vertices in BFS order, visits `Sort_≺(Adj(v))` appended with `Sort_≺(Adj^{-1}(v))` (using Algorithm 1's list-append operator), records each unvisited edge with alpha-renamed endpoints (`1, 2, ...`).
- **Parallel Canonical Labeller (`Alg. 3`, p. 19):** Initializes `Pending := {eta_L(G, v) : v in V_G}`. While `Pending` is not a set of completed graphs, advances every pending lazy enumerator by one edge step `((v, v'), color)`, counts multiplicities in `Steps`, picks `LeastEdge` among those with minimum multiplicity, and retains only enumerators emitting `LeastEdge`.

## Resolution Summary

- **Proof:** [PROOF.md](PROOF.md) — Unconditional $\Omega(N^{7/6})$ lower bound on Algorithm 3 (and Algorithms 2+3 in parallel) via rigid ($|\mathrm{Aut}| = 1$, $1$ bisimulation class) $4$-site $\mathrm{SL}_2(\mathbb{F}_p)$ two-$2$-switch site graphs $\rho(S_p)$ ($p \ge 29$, $N = p(p^2-1)$), refuting the §3.3 (and §5) $O(|V_G|\log|V_G|)$ hypothesis and the literal §4.2–4.3 $|V_G/\rho_G| = O(|V_G|)$ reading. (The general $o(N^2)$ bound and the intended small-class $|M| = O(1)$ reading of §4.3 remain open.)
- **Verifier:** [verify.py](verify.py) (SHA-256 prefix `052dfc86`, `863` lines, `29051` B, `7007` AST nodes, `2` exact `//` ops at lines `695`, `781`, `RC=0`, `DET=True`).
