---
slug: bonatti-jair2763-alc-circ-empty-tbox
status: reported
outcome: proved
owner: scout-3
updated: 2026-12-26T09:24:00Z
source: "Piero A. Bonatti, Carsten Lutz, and Frank Wolter, The Complexity of Circumscription in Description Logic, Journal of Artificial Intelligence Research 35 (2009), 717-773, Section 4.2.2 (p. 744)"
doi: "10.1613/jair.2763"
vor_url: "https://jair.org/index.php/jair/article/view/10620"
vor_pdf_url: "https://jair.org/index.php/jair/article/download/10620/25399"
vor_pdf_sha256: "281e35d27a2b2cb3d7caeaf91e611cd10b3c674109c2f33cdca1df29e689e7a3"
license: "JAIR open-access (byte-identical mirror at arXiv:1401.3476v1; PDF p. 1 copyright notice: 2009 AI Access Foundation. All rights reserved.)"
identifiers: ["doi:10.1613/jair.2763", "arxiv:1401.3476"]
tags: ["jair", "complexity-theory", "description-logic", "circumscription", "np-nexp", "empty-tbox", "nonmonotonic-reasoning"]
---

# $\mathbf{NP}^{\mathbf{NExp}}$-Hardness of $\mathcal{ALC}$ Concept Circumscription with Empty TBox

## Problem Statement

Piero A. Bonatti, Carsten Lutz, and Frank Wolter (*Journal of Artificial Intelligence Research* **35**, 2009, 717–773; submitted 12/08, published 08/09) prove the following lower bound for concept-circumscribed knowledge bases in $\mathcal{ALC}$:

> **Theorem 18 (p. 744).** *In $\mathcal{ALC}$, satisfiability w.r.t. concept-circumscribed cKBs is $\mathbf{NP}^{\mathbf{NExp}}$-hard even if the TBox is acyclic, the ABox and preference relations are empty, there are no fixed predicates, and the number of minimized predicates is bounded by a constant.*

Immediately following Theorem 18, the authors state the open conjecture (p. 744, verbatim; see also p. 739):

> *"As already mentioned, we conjecture that the same result can be proved with empty TBoxes (but non-empty ABoxes). Corresponding lower bounds for subsumption and the instance problems follow from the reduction given in Section 2."*

## Summary of Proof

We **prove** this conjecture completely and self-containedly in [PROOF.md](PROOF.md) — in fact with a single-assertion ABox $\mathcal{A} = \{D_w(a_0)\}$, empty TBox $\mathcal{T} = \emptyset$, empty preference relation $\prec = \emptyset$, no fixed predicates $F = \emptyset$, and exactly **four** minimized concept names $M = \{\mathrm{Leaf}, Y, \overline{Y}, \mathrm{Rej}\}$ (over arbitrary finite or infinite domains, without assuming the unique name assumption):

1. **$\mathbf{NP}^{\mathbf{NExp}}$ normal form (Lemma 1):** Every $L \in \mathbf{NP}^{\mathbf{NExp}}$ reduces to deciding, on input $w$ of length $n$, whether there exists $y \in \{0, 1\}^{p(n)}$ such that a fixed total clocked single-tape NTM $M_1$ has an accepting run on $\vdash w \# y$ while a second fixed total clocked single-tape NTM $M_2$ has no accepting run on $\vdash w \# y$ (both halting within $2^{q(n)} - 4$ steps for a polynomial $q(n) \ge p(n) + 1$).
2. **Immutable polynomial-bit parameter without fixed predicates ($\Phi_{\mathrm{tree}}, \Phi_Y$):** A complete binary tree of height $2q$ rooted at $a_0$ with pairwise disjoint level markers $\mathrm{Lev}_0, \dots, \mathrm{Lev}_{2q-1}$ and leaf marker $\mathrm{Leaf}$ encodes all $2^{2q}$ grid coordinates $(T, S) \in \{0, \dots, 2^q - 1\}^2$. Minimizing $Y$ and $\overline{Y}$ over row $S = 0$ (where $Y \sqcup \overline{Y}$ partitions row $0$, $T = 0$ lies in $Y$, $T \ge 2^p$ lies in $\overline{Y}$, and $Y$ is downward-closed along $\mathrm{pred}_T$) forces every $\mathcal{J} \le_{CP} \mathcal{I}$ to preserve $|Y^{\mathcal{J}}| = |Y^{\mathcal{I}}| = K \in \{1, \dots, 2^p\}$ and therefore forces the unique boundary leaf $(K - 1, 0)$ (identified by $\mathrm{TopY}$) to carry the exact $p$-bit string $y = \mathrm{bin}_p(K - 1)$ despite $F = \emptyset$ and $|M| = 4$.
3. **Decoupling $\exists$ and $\forall$ checks via a varying gate ($P \sqcup \Phi_1$ vs. $\Phi_2$):** The query concept $C_w := \mathrm{Rej} \sqcap \neg P$ puts the $\exists$-machine $M_1$ behind a varying disjunction $P \sqcup \Phi_1$ (allowing Direction 1's killing model to set $P^{\mathcal{J}} = \{a_0\}$, prune the tree to $2^{2q}$ leaves, permute row $0$ to restore downward closure of $Y$, and delete any junk elements from $\mathrm{Leaf}, Y, \overline{Y}, \mathrm{Rej}$), while $\Phi_Y$, $\Phi_{\mathrm{grid}}$, and the $\forall$-machine $\Phi_2$ (with $\exists r^{2q}.Q^{(2)}_{q'_{\mathrm{rej}}} \to \mathrm{Rej}$) require $\mathrm{Leaf}$ directly without $P$ (preventing Direction 2's adversary $\mathcal{J}$ from weakening them by toggling $P$). Explicit non-head marker bans and tape-boundary guards prevent spurious markers and heads leaving the grid.
4. **Corollaries:** Since every minimal model satisfies $\mathrm{Rej}^{\mathcal{I}} \subseteq \{a_0^{\mathcal{I}}\}$, both subsumption ($\mathrm{Circ}_{CP}(\emptyset, \{D_w(a_0)\}) \models (\mathrm{Rej} \sqcap \neg P) \sqsubseteq \bot$) and instance checking ($\mathrm{Circ}_{CP}(\emptyset, \{D_w(a_0)\}) \models \neg(\mathrm{Rej} \sqcap \neg P)(a_0)$) are $\mathbf{coNP}^{\mathbf{NExp}}$-hard under the same restrictions.

Together with the matching $\mathbf{NP}^{\mathbf{NExp}}$ upper bound of Bonatti–Lutz–Wolter (2009, Theorem 13, pp. 732–734), satisfiability is $\mathbf{NP}^{\mathbf{NExp}}$-complete (and subsumption and instance checking are $\mathbf{coNP}^{\mathbf{NExp}}$-complete) in $\mathcal{ALC}$, $\mathcal{ALCIO}$, and $\mathcal{ALCQO}$ under these restrictions.

## Verification

Exact command:
```bash
.venv/bin/python -B -W error -u targets/bonatti-jair2763-alc-circ-empty-tbox/verify.py
```

Exit code: `0`. Verbatim stdout:
```text
AST_SELF_AUDIT=PASS nodes=9819
COUNTERS_OK q=[1,2,3,4]
ALC_SEMANTICS_OK dom=31 dw_size=22729 cw_size=4 kp3=2 sizes=[(3, 24042, 4), (4, 25499, 4), (5, 27156, 4)]
NORMAL_FORM_OK oracles=16 inputs=2
ALL_CHECKS_PASSED
```

[verify.py](verify.py) uses strictly pure-integer `+`, `-`, `*` arithmetic (zero floats, divisions, remainders, powers, shifts, bitwise operations, or math imports, enforced by `ast_self_audit()`). It checks carry/borrow counter formulas for $q \in \{1, 2, 3, 4\}$, exact $\mathcal{ALC}$ model evaluation on $4 \times 4$ ($q = 2, p = 1$) and $8 \times 8$ ($q = 3, p = 2$) grids including adversarial $P$-toggling, junk-node deletion with row-$0$ permutation and tree rewiring, bogus non-head marker rejection, `Rej`-minimization killing models, formula-size growth, and Lemma 1 equivalence across all $16$ two-bit adaptive oracles.

## Scope and Non-Claims

- The reduction proves the conjecture for concept satisfiability (and subsumption and instance checking) with $\mathcal{T} = \emptyset$, a single-assertion ABox $\{D_w(a_0)\}$, $\prec = \emptyset$, $F = \emptyset$, and $|M| = 4$. It does **not** optimize $|M|$ below $4$ or reduce the number of roles below $6$.
- Our proof is fully self-contained and does not rely on Theorem 18 or Lemma 8 of Bonatti–Lutz–Wolter (2009); the matching upper bound remark cites only Theorem 13 (pp. 732–734) of that paper.
- `verify.py` checks finite instances and algebraic identities, not a general proof over all Turing machines and arbitrary infinite domains.
- This proof is **not externally peer-reviewed** and **not formalized in Lean 4**.
