---
slug: baget-mugnier-jair918-sgcd-theta2p
status: reported
outcome: proved
owner: scout-4
updated: 2026-12-26T03:11:27Z
source: "Jean-François Baget and Marie-Laure Mugnier, Extensions of Simple Conceptual Graphs: the Complexity of Rules and Constraints, J. Artif. Intell. Res. 16 (2002), 425-465, Section 7.3, p. 458 and Table 1, p. 459"
identifiers: [doi:10.1613/jair.918, jair:10301, arxiv:1106.1800]
vor_url: https://www.jair.org/index.php/jair/article/view/10301
vor_pdf_url: https://www.jair.org/index.php/jair/article/download/10301/24586
vor_pdf_sha256: c18739d82d00d2a610f18e046d3f20688e078ca3694cd801397a6186dedc2c0b
license: "© 2002 AI Access Foundation and Morgan Kaufmann Publishers. All rights reserved. (JAIR diamond open access)"
---

# Complexity of $\mathcal{SGC}^d$-DEDUCTION and $\mathcal{SR}^{rr}\mathcal{C}^d$-DEDUCTION (and Correction of Theorem 15)

## Verbatim Open Problem

From Jean-François Baget and Marie-Laure Mugnier, *"Extensions of Simple Conceptual Graphs: the Complexity of Rules and Constraints"*, *Journal of Artificial Intelligence Research* **16** (2002), pp. 425–465 (`Submitted 06/01; published 06/02`), Section 7.3, p. 458 (= PDF p. 34):

> "We did not either manage to assign a complexity class for the $\mathcal{SGC}^d$-DEDUCTION and $\mathcal{SR}^{rr}\mathcal{C}^d$-DEDUCTION problems, though both problems trivially belong to $\Delta_2\mathrm{P}$."

Table 1 (*Summary of Complexity Results*, p. 459 = PDF p. 35) places `?` in both row `SGC-DED.` and row `SRC-DED.` under column `R&E r.r., C^d`, and places `co-DP-C` in rows `SGC-CONS.` and `SRC-CONS.` under the same column, reflecting Theorem 15 (p. 457):

> "**Theorem 15 (Complexity with disconnected constraints)** When $\mathcal{C}$ contains only disconnected constraints:
> - $\mathcal{SGC}$-CONSISTENCY *becomes co-DP-complete.*
> - $\mathcal{SRC}$-CONSISTENCY *and* $\mathcal{SRC}$-DEDUCTION *remain undecidable, but* $\mathcal{SRC}$-CONSISTENCY *becomes co-DP-complete when rules are range-restricted.*"

## Main Result

Under the paper's standing bounded-arity assumption (§7.2, p. 453; for $\mathcal{SGC}^d$, even a fixed constant support with $1$ concept type, $7$ relation types of maximum arity $3$, and no individual markers suffices), we resolve both open problems unconditionally and identify and correct the flaw in Theorem 15 (bullets 1–2, p. 457; Table 1, p. 459):

1. **Unbounded $|\mathcal{C}|$ (exact classification):** $\mathcal{SGC}^d$-DEDUCTION, $\mathcal{SR}^{rr}\mathcal{C}^d$-DEDUCTION, $\mathcal{SGC}^d$-CONSISTENCY, and $\mathcal{SR}^{rr}\mathcal{C}^d$-CONSISTENCY are all **$\Theta_2^P$-complete** (where $\Theta_2^P = \mathrm{P}^{\mathrm{NP}}_{\parallel} = \mathrm{P}^{\mathrm{NP}[O(\log n)]}$).
2. **Correction of Theorem 15 (bullets 1–2):** The proof on p. 458 checks only $|\mathcal{C}| = 1$ (*"for one constraint there is a projection of its trigger and no projection of its obligation"*), which yields $\mathrm{coDP}$-completeness only for a single disconnected constraint on a single SG $\mathcal{G}$. For unbounded $|\mathcal{C}|$, Theorem 15's `co-DP-complete` claims fail unless $\mathrm{DP} = \mathrm{coDP}$, which collapses the Boolean hierarchy to $\mathrm{DP}$ and the polynomial hierarchy to $\Sigma_3^P$ (Kadin 1988).
3. **Bounded $|\mathcal{C}| \le k$ (fixed $k \ge 1$, single SG $\mathcal{G}$):** $\mathcal{SGC}^d$-CONSISTENCY and $\mathcal{SR}^{rr}\mathcal{C}^d$-CONSISTENCY with $|\mathcal{C}| \le k$ are **$\mathrm{coBH}_{2k}$-complete** (recovering $\mathrm{coDP}$-completeness at $k = 1$), and $\mathcal{SGC}^d$-DEDUCTION and $\mathcal{SR}^{rr}\mathcal{C}^d$-DEDUCTION with $|\mathcal{C}| \le k$ are **$\mathrm{BH}_{2k+1}$-complete** ($\mathrm{BH}_3$-complete at $k = 1$; at $k = 0$, $\mathcal{SGC}^d$-DEDUCTION is $\mathrm{NP} = \mathrm{BH}_1$-complete).

## Files

- [PROOF.md](PROOF.md) — Complete self-contained proofs of $\Theta_2^P$ membership, constant-support $\Theta_2^P$-hardness directly from $\mathrm{P}^{\mathrm{NP}}_{\parallel}$, the Theorem 15 correction, and exact fixed-$k$ $\mathrm{coBH}_{2k}$ / $\mathrm{BH}_{2k+1}$ completeness.
- [verify.py](verify.py) — Exact zero-float pure-integer verifier checking the constant-support SG projection gadget, cross-component isolation, `U_k`/`W_k` reduction against simulated $\mathrm{P}^{\mathrm{NP}}_{\parallel}$ machines, forward-chaining $\mathcal{SR}^{rr}\mathcal{C}^d$ closure and Definition 13 equivalence, mutation rejections, and fixed-$k$ Boolean-hierarchy alternation ranks for $k = 1, 2, 3$.

## Scope and Non-Claims

- **Bounded arity:** Following §7.2 (p. 453) of Baget & Mugnier (2002), $\Theta_2^P$ and $\mathrm{coBH}_{2k}/\mathrm{BH}_{2k+1}$ membership for $\mathcal{SR}^{rr}\mathcal{C}^d$ rely on the paper's standing assumption that the maximum arity of relation types in $\mathcal{R}$ is bounded by a constant (ensuring polynomial-length derivations via Properties 11–12, pp. 452–453). Unbounded-arity range-restricted rules are outside that standing assumption. For $\mathcal{SGC}^d$ ($\mathcal{R} = \emptyset$), no arity bound is needed for either membership or hardness (and our hardness construction uses constant support with max arity $3$).
- **Single SG vs. finite set of SGs:** The $\Theta_2^P$-completeness theorem holds both when $\mathcal{G}$ is a single SG (as in Definitions 11 and 13 and Property 8, p. 449) and when $\mathcal{G} = \{G_1, \dots, G_s\}$ is a finite set of SGs checked individually against every constraint in $\mathcal{C}$. The fixed-$k$ ($|\mathcal{C}| \le k$) Boolean-hierarchy classification assumes $\mathcal{G}$ is a single SG (equivalently, the disjoint union of facts, matching Property 8); if $|\mathcal{G}|$ is unbounded while $|\mathcal{C}| = 1$ and each $G_\ell \in \mathcal{G}$ is checked separately, consistency again becomes $\Theta_2^P$-complete.
- **Unresolved sibling problems:** This proof does **not** address $\mathcal{SGC}^{rr}$-DEDUCTION (range-restricted, non-disconnected constraints, mentioned on p. 458 immediately above our target quote), nor $\mathcal{SR}^{rr}\mathcal{C}^{rr}$-DEDUCTION, nor any undecidable/semi-decidable entries of Table 1.
- **No external peer review or formalization:** This is a self-contained written proof with an exact finite computational check (`verify.py`); it has not been externally peer-reviewed or formalized in a proof assistant (e.g., Lean 4). The collapse remark on Theorem 15 relies on the standard complexity-theoretic consequence $\mathrm{DP} = \mathrm{coDP} \implies \mathrm{PH} \subseteq \Sigma_3^P$ (Kadin 1988).
