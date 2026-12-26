---
slug: colcombet-loding-lmcs2007-set-interp-countable
status: reported
outcome: proved
owner: scout-1
updated: "2026-12-26T23:28:29Z"
title: "Countable structures from MSO sets interpretations vs. finite sets interpretations on trees"
identifiers:
  - "doi:10.2168/LMCS-3(2:4)2007"
  - "arXiv:cs/0703039v2"
  - "lmcs:2221"
vor_url: "https://lmcs.episciences.org/2221"
vor_pdf_url: "https://lmcs.episciences.org/2221/pdf"
vor_pdf_sha256: "6d19c999151489eadd95c88fdec0b7ac20fde6db61fa6238713d85a02c545193"
source: "T. Colcombet and C. Löding, Transforming structures by set interpretations, Logical Methods in Computer Science 3(2:4), 2007, pp. 1–36 (§2, p. 8)"
venue: "Logical Methods in Computer Science 3(2:4), 2007, pp. 1–36 (published 2007-05-04, CC BY-ND 2.0)"
tags:
  - finite-model-theory
  - automata-theory
  - automatic-structures
  - mso
  - wmso
---

# Countable structures from MSO sets interpretations vs. finite sets interpretations on trees

## Primary Source & Verbatim Statement

Thomas Colcombet and Christof Löding, *"Transforming structures by set interpretations"*, *Logical Methods in Computer Science* **3**(2:4), 2007, pp. 1–36 (`doi:10.2168/LMCS-3(2:4)2007`, `arXiv:cs/0703039v2`, `lmcs:2221`; served VoR PDF `426,661` B, `36` pp., `0` errata, license `CC BY-ND 2.0`).

Section 2 ("Possible variants"), p. 8:

> "In general, the relation between set interpretations and finite set interpretations is not yet understood. In particular, we do not know whether the countable structures obtainable by sets interpretations from trees coincide with the structures obtainable by finite sets interpretations from trees."

## Problem Setup

In Definition 2.2 (pp. 5–6), a *finite sets interpretation* $I = (\delta(X), \Phi_{R_1}(X_1, \dots, X_{r_1}), \dots, \Phi_{R_N}(X_1, \dots, X_{r_N}))$ uses weak monadic second-order (WMSO) formulas with free set variables ranging over **finite** subsets of the universe $U_S$ of a structure $S$, producing $I(S)$ with domain $\{U \subseteq U_S : U \text{ finite},\, S \models \delta(U)\}$ and relations interpreted by $\Phi_{R_i}$. Removing the finiteness restriction and allowing full MSO formulas yields a *(general) sets interpretation*, producing a structure whose domain is an MSO-definable family of arbitrary (possibly infinite) subsets of $U_S$.

The question asks (YES/NO): when applied to (deterministic, $\Sigma$-labeled) trees, does the class of **countable** structures obtainable by general MSO sets interpretations coincide with the class of structures obtainable by WMSO finite sets interpretations?

## Resolution Summary (`YES`)

**Answer: YES** — proved in full in [PROOF.md](PROOF.md).

For every (not necessarily regular) $\Sigma$-labeled tree $t$ and every MSO sets interpretation $I = (\delta, \Phi_{R_1}, \dots, \Phi_{R_N})$ with countable domain $|\mathcal{D}| \le \aleph_0$, there exist a finite alphabet $\Sigma'''$, a complete binary tree $t''' : \{0, 1\}^* \to \Sigma'''$, and a WMSO finite sets interpretation $I'$ such that $I'(t''') \cong I(t)$. Moreover, if $t$ is regular (in particular $t = \Delta_2$), then $t'''$ is regular and WMSO-interpretable in $\Delta_2$, so $I(t)$ is tree-automatic (Corollary 1; in particular, every countable injectively $\omega$-tree-automatic structure is tree-automatic, recovering the known regular-tree collapse via Niwiński 1991; cf. Bárány–Grädel–Rubin 2011, Fig. 1.2 & pp. 45–46, and Finkel–Todorčević 2013), and for $t = \Delta_1$, $I(\Delta_1)$ is word-automatic via a direct fixed-stride WMSO finite sets interpretation in $\Delta_1$ (recovering Bárány–Kaiser–Rubin 2008).

Proof architecture:
1. **Singular closure & finite-branching multiple skeleton (Observation 1, Lemma 1):** After padding $t$ to a complete binary tree $\hat{t}$ and taking a parity tree automaton $\mathcal{A}_\delta$ for $\delta(X)$, countability of $\mathcal{D}$ forbids an infinite antichain of multiple nodes ($|\mathcal{L}(u, \rho(u))| \ge 2$). Hence outside a finite prefix-closed tree $F_0$, every accepting run decomposes $X$ into singular subtrees ($|\mathcal{L}(u, q)| = 1$) and finitely many single-ray subtrees whose off-ray siblings are all singular.
2. **Local Cantor–Bendixson transition selection on rays (Lemma 2):** Excluding subtrees equal to singular $T_{v, q'}$ (condition **(C2)**) makes ray encodings $\mathbf{a} \in \Gamma^\omega$ inject into $\mathcal{D}$. Determinizing **(C1)$\wedge$(C2)** into a deterministic parity $\omega$-word automaton $\mathcal{M}$, each fixed-minimum-priority slice $K_{v, p, 2m}$ is countable and scattered (self-contained Cantor-tree proof). Storing only the unique strictly-maximal-rank transition symbol $\mathrm{best}_{2m}(v, p) \in \Gamma \cup \{\bot\}$ (using $\beta_{2m}(v, p) = \sup\{\mathrm{rk}(\mathbf{a}) + 1 : \mathbf{a} \in K_{v, p, 2m}\} < \omega_1$, so only $O(1)$ bits per node are stored) deterministically regenerates every ray tail once inside an isolating cylinder.
3. **Finite child-closed tag system & canonical minimal finite skeletons (Lemma 3):** Combining singular tags $(\mathsf{sing}, q)$ and ray tags $(\mathsf{ray}, p, 2m)$ produces a fixed finite child-closed tag set $\mathcal{C}$ with local tables `valid`, `bit`, `child_d`, `eq`, $A_\delta$, and $A_j$ stored in a finite-alphabet relabeling $t''$. Every $X \in \mathcal{D}$ has a unique canonical minimal finite tagged tree $(F_X, b_X, c_X)$.
4. **Explicit WMSO finite sets interpretation:** Embedding $t''$ into a complete binary tree $t'''$ via $\iota : \{0, 1\}^* \to \{00, 01\}^*$ yields pairwise disjoint finite coding slots $\iota(u) \cdot 1 \cdot s$ ($s \in \{0, 1\}^h$), giving explicit WMSO formulas for $\delta'(Z)$ and all $\Phi'_{R_j}(Z_1, \dots, Z_{r_j})$.

## Exact Verification

Command:

```bash
.venv/bin/python -B -W error -u targets/colcombet-loding-lmcs2007-set-interp-countable/verify.py
```

Verbatim stdout (exit code `0`):

```text
EXAMPLE_2_3_OK nodes=31 pairs=961 pref=98 s0=15 s1=15 el=341
THM_4_1_SHADOW_BOUNDS_OK q_range=1..3 checked=3
THM_4_3_POWERSET_ATOMS_OK total_elems=31 total_atoms=10
OMEGA_BRANCHING_OK single_cum=6 double_cum=126
CODING_DISJOINT_OK orig=31 slots=248
RANK2_DELTA2_OK elems=31 pairs=961
NONREG_THUEMORSE_OK elems=21 pairs=441
AST_SELF_AUDIT=PASS nodes=4491
ALL_CHECKS_PASSED
```

[verify.py](verify.py) imports only `ast` and `sys` and uses only exact integer `+`, `-`, `*` (zero floats, complex numbers, division, floor division, modulo, exponentiation, bitwise, shift, or augmented-assignment operations; `open_calls == 1`). It validates both the baseline paper-model checks (Example 2.3 coding in $\Delta_1$, Theorem 4.1 shadow bounds, Theorem 4.3 powerset atoms, and linear vs. exponential $\omega$-branching) and the proof's combinatorial mechanisms (disjointness of $\iota$ and coding slots, rank-2 $\mathcal{D}_2$ on $\Delta_2$, and a non-regular Thue–Morse-steered rank-2 family with exact WMSO finite-border evaluation of lexicographic $<$).

## Scope and Non-Claims

- **Status:** Candidate resolution (`YES`); **not externally peer-reviewed** and **not formalized in Lean 4**.
- **Scope:** Applies to deterministic $\Sigma$-labeled binary trees and countable MSO sets interpretations (and via Corollary 1 to regular trees, $\Delta_2$, and $\Delta_1$, covering countable *injectively* $\omega$-tree-automatic and $\omega$-automatic structures).
- **Not claimed:** Does **not** settle whether quotienting by a regular congruence increases the expressive power of $\omega$-automatic or $\omega$-tree-automatic structures (§3, p. 8); does **not** preserve a fixed *unmodified* non-regular tree $t$ without relabeling to $t'''$; and does **not** settle the separate §2 pp. 7–8 conjectures on Theorems 4.1/4.3 for uncountable MSO sets interpretations.
- **Relation to prior work:** Rabinovich and Rubin (*Interpretations in Trees with Countably Many Branches*, *LICS 2012*, pp. 551–560, `doi:10.1109/LICS.2012.65`) reduce countable injective set interpretations on a (not necessarily scattered) tree $T$ to finite sets plus finite unions of infinite branches on the *same* tree $T$, settle same-tree finite-set interpretability for scattered trees of finite rank ($\mathrm{rank}(T) = \omega$ open), and leave same-tree Problem 5.1 open. By contrast, Theorem 1 constructs a new finite-alphabet complete binary tree $t'''$, while Corollary 1 handles regular trees (including $\Delta_2$) via WMSO-interpretability of $t'''$ in $\Delta_2$. For the regular-tree special cases in Corollary 1, the $\Delta_2$ collapse (*every countable injectively $\omega$-tree-automatic structure is tree-automatic*) is already known via Niwiński (*MFCS 1991*, LNCS 520, pp. 367–376), as noted in Bárány–Grädel–Rubin (2011, CUP survey, Fig. 1.2 & pp. 45–46) and Finkel–Todorčević (`arXiv:1205.1775v1`, p. 5; *IJUC* **9**(1–2), 2013, pp. 61–70), and the $\Delta_1$ collapse (*every countable injectively $\omega$-automatic structure is word-automatic*) is due to Bárány–Kaiser–Rubin (2008). These regular-tree results do not address Theorem 1 over arbitrary (non-regular) trees.
- **Verifier scope:** [verify.py](verify.py) does not implement Safra–Piterman determinization or Rabin's tree theorem.
- **Standard theorems used:** Rabin's tree theorem / MSO-to-parity-tree-automata translation (§2.2, p. 5; `[Tho97]`), $\omega$-regular closure properties, Safra–Piterman determinization, and Propositions 2.4 and 3.1 of *LMCS* **3**(2:4), 2007.
