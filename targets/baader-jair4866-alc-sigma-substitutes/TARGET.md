---
id: baader-jair4866-alc-sigma-substitutes
title: "Computing Minimal Σ-Substitutes in Expressive Description Logics (ALC)"
status: reported
outcome: proved
owner: scout-3
created: "2026-12-26T21:02:39Z"
updated: "2026-12-28T05:43:03Z"
venue: "Journal of Artificial Intelligence Research 56 (2016), pp. 1–59"
authors: "Franz Baader, Meghyn Bienvenu, Carsten Lutz, and Frank Wolter"
year: 2016
published_date: "2016-05-30"
doi: "10.1613/jair.4866"
vor_url: "https://jair.org/index.php/jair/article/view/11005"
vor_pdf_url: "https://jair.org/index.php/jair/article/download/11005/26164"
vor_pdf_sha256: "4423471bd222a923cf6766d342e25f283969276766fef63bd75860917acdcb2c"
vor_pdf_pages: 59
vor_pdf_bytes: 529453
license: "JAIR open-access diamond VoR (PDF p. 1 copyright notice: ©2016 AI Access Foundation. All rights reserved.)"
tags: ["cs.LO", "cs.DB", "cs.AI", "description-logics", "alc", "obda", "modularity", "complexity", "jair"]
identifiers:
  - "doi:10.1613/jair.4866"
  - "jair:11005/26164"
---

# Computing Minimal $\Sigma$-Substitutes in Expressive Description Logics ($\mathcal{ALC}$)

- **Source:** F. Baader, M. Bienvenu, C. Lutz, and F. Wolter, *Query and Predicate Emptiness in Ontology-Based Data Access*, *Journal of Artificial Intelligence Research* **56** (2016), pp. 1–59 (submitted `06/15`, published `05/16`; `doi:10.1613/jair.4866`, `jair:11005/26164`), §7 **Definition 41** (p. 35) and §9 (p. 39).
- **PDF checked (publisher VoR):** `59` pages (exact match to printed `pp. 1–59`), `529,453` bytes, SHA-256 `4423471bd222a923cf6766d342e25f283969276766fef63bd75860917acdcb2c`, zero errata/corrigenda/retractions on the publisher landing page; PDF p. 1 copyright string verbatim: `©2016 AI Access Foundation. All rights reserved.`.
- **Prior-art receipt:** [notes/novelty-g2-watch-3.md](notes/novelty-g2-watch-3.md) (`G2_PASS`, confirming `Botoeva et al. 2019` restricts query signatures and does not treat $\Sigma$-substitutes, and confirming the `NEXPTIME` convention in Theorem 14 / Figure 5 / Botoeva et al. Theorem 41).

## Exact Problem Statement

> **Definition 41 (p. 35).** *Let $\mathcal{T}' \subseteq \mathcal{T}$ and $\mathcal{Q} \in \{\mathrm{IQ}, \mathrm{CQ}\}$. Then $\mathcal{T}'$ is a $\Sigma$-substitute for $\mathcal{T}$ w.r.t. $\mathcal{Q}$ if for all $\Sigma$-ABoxes $\mathcal{A}$ and all $q \in \mathcal{Q}$, we have that $\mathrm{cert}_{\mathcal{T}',\mathcal{A}}(q) = \mathrm{cert}_{\mathcal{T},\mathcal{A}}(q)$.*

> **Open Question (§9, p. 39).** *"Finally, it would be relevant to investigate the notion of a $\Sigma$-substitute introduced in our application to modularity in more detail. For example, it is an open question how to compute minimal $\Sigma$-substitutes in expressive DLs such as $\mathcal{ALC}$ in practice, and what are the involved complexities."*

## Resolution Summary (`PROOF.md`)

A complete proof is presented in [PROOF.md](PROOF.md), establishing a sharp dichotomy for $\mathcal{ALC}$ TBoxes (both with and without UNA):

1. **Theorem 1 ($\mathrm{CQ}$ $\Sigma$-substitutes — undecidable / uncomputable):** Combining the rectangle-tiling KBs and enriched $\Gamma$-abstraction of Botoeva, Lutz, Ryzhikov, Wolter, & Zakharyaschev (*Artificial Intelligence* **272**, 2019, pp. 1–51, `doi:10.1016/j.artint.2018.09.003`, `arXiv:1902.00014`, §4.1 & §4.3 — where $\Gamma = \mathrm{sig}(\mathcal{T}_2^{\mathrm{CQ}}) \setminus \Sigma_{\mathrm{CQ}}$ contains **no role names** and both TBoxes admit trivial models) with a single-CI collapse $\alpha := \top \sqsubseteq \bigsqcap_{(C \sqsubseteq D) \in (\mathcal{T}_2^{\mathrm{CQ}})^{\uparrow\Gamma}} (\neg C \sqcup D)$ yields $\mathcal{T}_1 = \mathcal{T}_1^{\mathrm{CQ}} \cup \mathcal{T}_\Gamma^\exists \in \mathcal{EL}$, $\mathcal{T}_2'' = \mathcal{T}_1 \cup \{\alpha\} \in \mathcal{ALC}$, and $\Sigma = \{A\}$ such that:
   - $\mathcal{T}_1$ is a $\{A\}$-substitute of $\mathcal{T}_2''$ w.r.t. $\mathrm{CQ}$ iff $\mathbf{T}$ admits no rectangle tiling (covering $\mathcal{A} = \emptyset$, multi-individual $\mathcal{A}$, non-Boolean CQs, and $B \in \Gamma$);
   - every CI $\beta \in \mathcal{T}_1$ is essential in $\mathcal{T}_2''$ (via explicit finite witness models), so $\mathcal{T}_1$ and $\mathcal{T}_2''$ are the only possible $\{A\}$-substitutes.
   Hence $\mathrm{CQ}$ $\Sigma$-substitute recognition is **$\Pi_1^0$-complete** (even for $\Sigma = \{A\}$, $\mathcal{T}' \in \mathcal{EL}$, $|\mathcal{T} \setminus \mathcal{T}'| = 1$), inclusion-minimality testing is **$\Sigma_1^0$-complete**, cardinality-minimality decision is **$\Pi_1^0$-complete**, and computing any minimal $\mathrm{CQ}$ $\Sigma$-substitute is **Turing-uncomputable**.
2. **Theorem 2 ($\mathrm{IQ}$ $\Sigma$-substitutes — `NEXPTIME`-complete):** Reduces in polynomial time to $\mathcal{T}$-satisfiability, $\Sigma_\perp$-entailment (Botoeva et al. 2019, Theorem 41, p. 33), and $|\mathrm{sig}(\mathcal{T})|$ instances of $\mathrm{IQ}$ $\Sigma$-containment (Baader et al. 2016, Figure 5, p. 38), with matching `NEXPTIME`-hardness from $\mathrm{IQ}$ emptiness (Theorem 14, p. 15 & Figure 5) via $\mathcal{T}_1 = \mathcal{T}$, $\mathcal{T}_2 = \mathcal{T} \cup \{B \sqsubseteq A_0\}$ (fresh $A_0$).

## Verification Output

Command (exit code `0`):
```text
.venv/bin/python -B -W error -u targets/baader-jair4866-alc-sigma-substitutes/verify.py
```

Verbatim stdout:
```text
AST_SELF_AUDIT=PASS nodes=3085 imports=['ast', 'sys'] binops=['Add', 'Sub'] augops=[] unops=['Not', 'USub'] | HB_ABS_OK=True COLLAPSE_CHECKS=256 ESSENTIAL_WITNESSES=5 IQ_RED_OK=True | ALL_CHECKS_PASSED
```

[verify.py](verify.py) is strictly deterministic, pure-integer, and AST-audited (`imports=['ast', 'sys']`, zero floats/complex/division/modulo/exponentiation/shifts/bitwise ops).

## Scope and Non-Claims

- Resolves the complexity and computability question of §9 (p. 39) for $\mathcal{ALC}$ ($\mathrm{CQ}$ and $\mathrm{IQ}$), showing exact minimal $\mathrm{CQ}$ $\Sigma$-substitute computation is impossible in general (leaving approximations such as semantic $\bot$-modules or UCQ-based substitutes as the only feasible algorithmic route).
- Does not settle $\mathrm{UCQ}$ $\Sigma$-substitutes in $\mathcal{ALC}$, tight $\mathrm{Horn}\text{-}\mathcal{ALC}$ $\mathrm{CQ}$ bounds, or the `rCQ` restriction.
- Note: Theorem 2 follows the `NEXPTIME` classification of Baader et al. (2016, Theorem 14 & Figure 5) and Botoeva et al. (2019, Theorem 41); the underlying conference paper Bienvenu, Lutz, & Wolter (*KR 2012*) was not directly inspected.
- **Disclaimer:** Nothing in this file or in [PROOF.md](PROOF.md) has been externally peer-reviewed or formalized in Lean 4.
