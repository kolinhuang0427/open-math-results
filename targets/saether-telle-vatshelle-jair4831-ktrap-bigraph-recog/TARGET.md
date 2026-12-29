---
slug: saether-telle-vatshelle-jair4831-ktrap-bigraph-recog
title: "NP-Completeness of Recognizing Connected k-Trapezoid Bigraphs (k=2, k=3, and Input k)"
parent_target: saether-telle-vatshelle-jair4831-pswidth-decomp
status: reported
reported_utc: 2026-12-29T23:33:07Z
outcome: settled-negative-nphard
owner: attack-4
updated: "2026-12-29T23:33:07Z"
source: "S. H. Sæther, J. A. Telle, & M. Vatshelle, Solving #SAT and MaxSAT by Dynamic Programming, Journal of Artificial Intelligence Research 54 (2015), 59-82, Section 7 (p. 79) and Section 4 (pp. 73-75); conference precursor SAT 2014 (doi:10.1007/978-3-319-09284-3_3, arXiv:1402.6485v1)"
doi: "10.1613/jair.4831"
vor_url: "https://www.jair.org/index.php/jair/article/view/10958"
vor_pdf_url: "https://www.jair.org/index.php/jair/article/download/10958/26099"
vor_pdf_sha256: "b38d7ca04d48e72900f5ea2f97aeb977020d908bbed46f8db5281b02ce5cf9c2"
license: "JAIR open-access diamond VoR (PDF p. 1 copyright notice: 2015 AI Access Foundation. All rights reserved.)"
identifiers: ["doi:10.1613/jair.4831", "jair:10958/26099", "doi:10.1007/978-3-319-09284-3_3", "arXiv:1402.6485v1"]
tags: ["graph-algorithms", "complexity-theory", "np-complete", "bigraphs", "trapezoid-graphs", "poset-dimension", "diamond-oa"]
---

# $\mathsf{NP}$-Completeness of Recognizing Connected $k$-Trapezoid Bigraphs ($k = 2$, $k = 3$, and Input $k$)

> **Disclaimer (`2026-12-29T23:33:07Z`):** **STANDALONE SPLIT `#410` (`written proof, internally audited`)** — settles the $k$-trapezoid bigraph recognition half of *JAIR* **54** (2015) §7 p. 79 negatively for **$k = 2$, $k = 3$, and input $k$** ($\mathsf{NP}$-complete). **Circular-arc bigraph recognition and fixed $k \ge 4$ explicitly remain open** in parent [`targets/saether-telle-vatshelle-jair4831-pswidth-decomp`](../saether-telle-vatshelle-jair4831-pswidth-decomp) (`status: screened`). Not externally peer reviewed, and not formalized in Lean 4.

## Verbatim Open Problem (*JAIR* 54 (2015), §7 p. 79 / PDF p. 21)

> "Using the concept of interval bigraphs we also showed a polynomial time algorithm that actually finds such a decomposition, for formulas having an interval ordering. Could one devise such an algorithm also for the larger class of circular arc bigraphs, or maybe even for the even larger class of $k$-trapezoid bigraphs? In other words, is the problem of recognizing if a bipartite input graph is a circular arc bigraph, or a $k$-trapezoid bigraph, polynomial-time solvable?"

## Result Summary (`reported` `2026-12-29T23:33:07Z` as `#410`, `written proof, internally audited`)

Complete standalone proofs in [`PROOF.md`](PROOF.md) (verbatim copy of parent `notes/attack-4-attack.md` `f4358179…`; promoted [`verify.py`](verify.py) exit `0`, `AST_SELF_AUDIT=PASS nodes=9591 ... ALL_CHECKS_PASSED`; blind Pro `audit-1` **R1 PASS** with `0` blocking / `0` math nits / `S1` minor prose note in [`AUDIT.md`](AUDIT.md); disjoint G2 `watch-1` `CLEAR`; disjoint G3 `watch-2` `CLEAR`):
- **Theorem 1 ($k = 2$, trapezoid bigraphs):** Recognizing connected $2$-trapezoid bigraphs is **$\mathsf{NP}$-complete** (contrasting with non-bipartite $2$-trapezoid graphs in $\mathsf{P}$ via Ma–Spinrad 1994). Elementary NAE-3SAT reduction via $C_4$-free incidence poset decomposition, Universal Cores, Acyclicity, and $K_{6,6}$ Pigeonhole Lemma ($\le 1$ defector/side).
- **Theorem 2 ($k = 3$):** Recognizing connected $3$-trapezoid bigraphs is **$\mathsf{NP}$-complete** (via Schnyder 1989, bipartite-planar Euler bound, $K_{13,13}$ Pigeonhole Lemma forcing $\le 2$ defectors/side, 7 disjoint $K_5$ clause copies, and explicit $I(K_4)$ 3-realizer).
- **Corollary 3 (input $k$):** Recognizing $k$-trapezoid bigraphs when $k$ is part of the input is **$\mathsf{NP}$-complete** (from $k = 2$ + $\mathsf{NP}$ membership via integer rank compression and $\le 2|E|$ witness lines).
- **Proposition 6.1 ($k \ge 4$ threshold):** $\dim(I(K_{m,m})) \le 4$ explicitly (verified $m = 3, 4, 5$).

## Scope and Non-Claims

- **Open parts NOT claimed (remain in parent `saether-telle-vatshelle-jair4831-pswidth-decomp`, `status: screened`):** (1) **circular-arc bigraph recognition** (Section 7 of `PROOF.md` isolates exact 2-endpoint / annulus barriers without resolving it), and (2) **fixed $k \ge 4$** $k$-trapezoid bigraph recognition.
- Novelty residuals (`OA filter`/`S2`/`CR` `429`, `DC` TO, `GH search/repositories` `403`, broad `ZN jair.4831`, paywalled bodies, `DBLP`/`zbMATH` not bypassed) are disclosed in [`AUDIT.md`](AUDIT.md).
- This is an internally audited proof, not external peer review, and not formalized in Lean 4.
