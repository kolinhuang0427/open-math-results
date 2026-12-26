---
slug: grigore-1209.0680-hra-bisimilarity
status: reported
owner: scout-1
updated: 2026-12-26T06:01:45Z
source: Radu Grigore and Nikos Tzevelekos, History-Register Automata, Logical Methods in Computer Science 12(1:7):1-32, 2016 (journal version of FoSSaCS 2013)
venue: Logical Methods in Computer Science 12(1:7):1-32, 2016
authors: Radu Grigore, Nikos Tzevelekos
year: 2016
doi: "10.2168/LMCS-12(1:7)2016"
vor_url: "https://lmcs.episciences.org/1630"
vor_pdf_url: "https://lmcs.episciences.org/1630/pdf"
vor_pdf_sha256: "f700ce95e7e7a0390d35813464cd3471356f48d53cd69bb68a162b6a181e764b"
license: "Creative Commons Attribution-NoDerivs 2.0 (CC BY-ND 2.0, PDF p. 32; Episciences HTML lists arXiv.org non-exclusive license to distribute)"
identifiers: ["doi:10.2168/LMCS-12(1:7)2016", "arxiv:1209.0680", "zbl:1448.68264"]
outcome: proved
tags: [cs.FL, cs.LO, automata, history-register-automata, bisimilarity, decidability, ackermann]
---

# Decidability and Ackermann-Completeness of Bisimilarity for History-Register Automata

## Source & Verbatim Statement

- **Paper:** Radu Grigore and Nikos Tzevelekos, *"History-Register Automata"*, *Logical Methods in Computer Science* **12**(1:7):1–32, 2016 (544,967 B, 32 pp.; journal version of *FoSSaCS 2013*, *LNCS* 7794, pp. 17–32; submitted Sep. 10, 2015; published Mar. 31, 2016 on VoR PDF p. 1 [Episciences HTML lists Mar. 29, 2016]; preprint `arXiv:1209.0680`).
- **Exact statement (Section 9, p. 30, Definition 2.6, verbatim):**
  > *"Finally, a problem left open here is decidability and complexity of bisimilarity. (In a private communication, Piotrek Hofman sketched a proof that bisimilarity is decidable.)"*
- **Problem:** Given two $(m, n)$-History-Register Automata $A_1, A_2$, decide whether $A_1 \sim A_2$ (Definition 2.6 weak-$\varepsilon$ bisimilarity), and determine its exact computational complexity.

## Main Result (`outcome: proved`)

**Theorem.** The bisimilarity problem for History-Register Automata (Grigore–Tzevelekos, *LMCS* **12**(1:7), 2016, Definition 2.6) is **decidable and Ackermann-complete ($\mathbf{F}_\omega$-complete)**.

See [PROOF.md](PROOF.md) for the full proof:
1. **General HRAs:** $\mathbf{F}_\omega$-complete (Ackermann-complete); hardness already holds for $(m, 0)$-HRAs and strongly deterministic HRAs via an $O(|A|)$ reduction $L(A) = \emptyset \iff A \sim A_\emptyset$.
2. **Fixed-parameter upper bounds:** For fixed $(m, n)$ with $m + 2n \ge 1$, decidable in $\mathbf{F}_{4^{m + 2n}}$ (and $\mathbf{F}_{4^m}$ for fixed $(m, 0)$-HRAs; $\mathbf{P}$ for $(0, 0)$-HRAs).
3. **Subclasses:** Non-reset HRA bisimilarity is decidable (in $\mathbf{F}_\omega$) and $\mathbf{EXPSPACE}$-hard; unary $(1, n)$-HRA bisimilarity is decidable (in $\mathbf{F}_{4^{1 + 2n}}$ for fixed $n$, $\mathbf{F}_\omega$ for variable $n$) and $\mathbf{PSPACE}$-hard.
4. **Core mechanism:** After reducing to packed register-free $(m + 2n, 0)$-HRAs, Defender's enabled responses on a chosen name $a$ depend only on the history mask of $a$, making non-bisimilarity upward-closed on $Q_1 \times Q_2 \times \mathbb{N}^{4^m - 1}$ and yielding a simultaneous $\ell_\infty$-truncation lemma and a self-contained bad-sequence potential bound.

## Verification

- [verify.py](verify.py): pure exact-integer verification suite checking AST restrictions, register/$\varepsilon$-elimination packing invariants, upward-closure and truncation invariants, exact symbolic preimage vs grid bisimulation solvers, the emptiness reduction $L(A) = \emptyset \iff A \sim A_\emptyset$, and small-parameter potential/FGH inequalities.

## Scope and Non-Claims

- **Scope:** Settles the open problem stated in Grigore and Tzevelekos (*LMCS* **12**(1:7), 2016, Section 9, p. 30) for exact Definition 2.6 weak-$\varepsilon$ bisimilarity of $(m, n)$-HRAs.
- **Non-Claims:** Strong bisimilarity (visible $\varepsilon$-resets) and standard weak bisimilarity are **not** claimed and lie outside the scope of this result (Proposition 2.2's Type-1 $\varepsilon$-resets are tailored to Definition 2.6 and do not preserve standard weak bisimilarity for $n \ge 1$). This proof has not undergone external peer review and has not been formalized in Lean 4 or any other interactive proof assistant. Tight upper bounds matching $\mathbf{EXPSPACE}$ for non-reset HRAs or $\mathbf{PSPACE}$ for unary $(1, n)$-HRAs are not claimed.
