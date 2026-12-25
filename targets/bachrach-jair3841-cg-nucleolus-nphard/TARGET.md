---
id: bachrach-jair3841-cg-nucleolus-nphard
title: "NP-Hardness of Computing the Nucleolus in Vertex Connectivity Games"
source: "Yoram Bachrach, Ely Porat, and Jeffrey S. Rosenschein, 'Sharing Rewards in Cooperative Connectivity Games', Journal of Artificial Intelligence Research 47 (2013) 281-311, Section 5 (p. 305)"
identifiers:
  - "doi:10.1613/jair.3841"
  - "jair:10820"
  - "arXiv:1402.0572"
doi: "10.1613/jair.3841"
vor_url: "https://www.jair.org/index.php/jair/article/view/10820"
vor_pdf_url: "https://www.jair.org/index.php/jair/article/download/10820/25824"
license: "© 2013 AI Access Foundation. All rights reserved. (JAIR diamond open access)"
submitted: "2012-10"
published: "2013-06"
status: reported
outcome: proved
owner: scout-1
updated: 2026-12-25T22:33:00Z
---

# `NP`-Hardness of Computing the Nucleolus in Vertex Connectivity Games

## Source Statement

In *Sharing Rewards in Cooperative Connectivity Games*, Journal of Artificial Intelligence Research 47 (2013) 281–311 (Submitted 10/12; published 6/13), Section 5 (p. 305), Bachrach, Porat, and Rosenschein leave open the complexity of computing the nucleolus in vertex Connectivity Games (CGs):

> Yet another open question is that of computing other game theoretic solution concepts in CGs or restricted CGs. One interesting problem is computing the nucleolus (Schmeidler, 1969) in CGs.

(Footnote 14 adds that in tree CGs the equal allocation on essential/veto vertices $V_{es}$ is the nucleolus, and speculates that restricted CG domains may even separate the least core from the nucleolus.)

## Outcome

**`NP`-hard (proved).** Computing the nucleolus of a vertex Connectivity Game is `NP`-hard — even for connected, non-degenerate, empty-core CGs with a single backbone vertex ($|V_b| = 1$). In fact, the same reduction proves `NP`-hardness for:
- computing the **pre-nucleolus** (allowing negative payoffs $p_u \in \mathbb{R}$),
- computing **any** least-core imputation (or pre-imputation),
- approximating a designated coordinate of the nucleolus to within additive error $< \frac{1}{2r}$ (where $r = \lfloor N^{1/2} \rfloor$), and
- computing the least-core value $\varepsilon_{\min}$ (since for any vertex-cover CG on a nonempty graph $G$, $\varepsilon_{\min} = 1 / \chi_f(G)$, the reciprocal of the fractional chromatic number).

**Proof idea:** Given an $N$-vertex graph $G$ produced by Zuckerman's deterministic polynomial-time reduction (*Theory of Computing* 3(6):103–128, 2007, proof of Theorem 1.2, p. 118, $\varepsilon = 1/4$) — so that $x \in L \implies \chi_f(G) \le N^{1/4}$ and $x \notin L \implies \chi_f(G) \ge N^{3/4}$ — take the disjoint union $G^* = G \sqcup K_r$ with $r = \lfloor N^{1/2} \rfloor$ (which satisfies $N^{1/4} < r < N^{3/4}$ for all $N \ge 16$), and form its Theorem 4 vertex-cover Connectivity Game $\mathrm{CG}(G^*)$ with a single backbone vertex $v_b$. We prove by LP duality of $\chi_f$ (and an explicit negative-coordinate penalty bound covering the pre-nucleolus as well) that:
- $\varepsilon_{\min}(\mathrm{CG}(G^*)) = \min(1/\chi_f(G), 1/r)$;
- if $x \in L$, the **unique** least-core vector (hence both the nucleolus and pre-nucleolus) assigns $0$ to all $v \in V(G)$ and $1/r$ to all $w \in V(K_r)$;
- if $x \notin L$, **every** least-core vector (hence both the nucleolus and pre-nucleolus) assigns $0$ to all $w \in V(K_r)$.

Reading a single coordinate $p^*(w_1)$ for any $w_1 \in V(K_r)$ decides $L$ in $O(1)$ time.

*(Bonus remark: By contrast, whenever a CG has a nonempty core — i.e., $I_{\mathrm{veto}} \ne \emptyset$, which is decidable in polynomial time by Corollary 4 of the paper — the nucleolus is trivially computable in polynomial time and equals $p_u = 1/|I_{\mathrm{veto}}|$ for $u \in I_{\mathrm{veto}}$ and $0$ otherwise.)*

## Files

- [PROOF.md](PROOF.md) — complete proof: fractional chromatic number duality lemma for vertex-cover CGs, negative-coordinate exclusion (covering both nucleolus and pre-nucleolus), disjoint-union $G^* = G \sqcup K_r$ separation theorem, polynomial-time reduction from Zuckerman (2007), and nonempty-core bonus proposition.
- [verify.py](verify.py) — standalone pure-integer verifier (zero floats, exact `(num, den)` rationals, AST self-audit) checking: (1) BFS-computed CG winning coalitions equal $\mathcal{VC}(G^*)$ on all $2^{|V^*|}$ subsets, empty core, and $v(\{u\}) = 0$; (2) exact primal-dual $\chi_f$ certificates and exact least-core / nucleolus certificates on 5 concrete $G \sqcup K_r$ instances (including $G = C_5$) covering non-vertex-transitive graphs and both $\chi_f(G) < r$ and $\chi_f(G) > r$ branches; (3) exact uniqueness of $(0_V, (1/r)_W)$ when $\chi_f(G) < r$ and $p_W = 0$ when $\chi_f(G) > r$; (4) the negative-coordinate penalty bound on deterministic pre-imputations with $p_u < 0$; (5) pure-integer gap check $N^{1/4} < \lfloor N^{1/2} \rfloor < N^{3/4}$ for $16 \le N \le 10{,}000$; (6) nonempty-core nucleolus formula on small veto-player CGs.

## Scope and Non-Claims

- This establishes `NP`-hardness of computing the nucleolus (and pre-nucleolus, least-core imputations, and least-core value) for general vertex Connectivity Games (with a single backbone vertex and empty core), resolving the general-CG question in Section 5 (p. 305) of Bachrach, Porat & Rosenschein (2013).
- It does **not** prove `NP^PP`- or `PNP`-completeness (only `NP`-hardness via a polynomial-time Turing/many-one reduction from Zuckerman's gap problem), and does **not** classify restricted graph classes such as bounded-treewidth, planar, or bipartite CGs (note that bipartite graphs have $\chi_f = 2$, leaving their nucleolus complexity open).
- In the proof, we invoke the published deterministic polynomial-time gap reduction for $\chi_f(G)$ from Zuckerman (*Theory of Computing* 3(6), 2007, proof of Theorem 1.2, p. 118, building on Feige & Kilian 1998 and PCPs). We do not reprove the PCP theorem.
