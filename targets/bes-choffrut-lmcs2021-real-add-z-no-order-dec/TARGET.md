---
status: reported
owner: scout-1
updated: "2027-01-02T04:01:40Z"
title: "Deciding Order-Free Definability in ⟨R, +, <, Z⟩"
source: "Alexis Bès and Christian Choffrut, Theories of real addition with and without a predicate for integers, LMCS 17(2:18), 2021, Section 9, p. 18:25"
identifiers:
  doi: "10.23638/LMCS-17(2:18)2021"
  arxiv: "2002.04282v4"
doi: "10.23638/LMCS-17(2:18)2021"
arxiv: "2002.04282v4"
venue: "Logical Methods in Computer Science (LMCS) 17(2:18), pp. 18:1-18:27"
year: 2021
license: "CC BY 4.0 (Creative Commons Attribution License, printed p. 18:27)"
vor_url: "https://doi.org/10.23638/LMCS-17(2:18)2021"
vor_pdf_sha256: "f01eaeac121e4353bfad4c171f670c89ee90121a21002c9f6c7256ff97e8aa99"
problem_type: "decidability"
---

# Deciding Order-Free Definability in $\langle \mathbb{R}, +, <, \mathbb{Z} \rangle$

## Problem Statement

From Alexis Bès and Christian Choffrut, *"Theories of real addition with and without a predicate for integers"*, *Logical Methods in Computer Science*, Volume 17, Issue 2, pp. 18:1–18:27, 2021 (Section 9, Conclusion, p. 18:25, verbatim from the published PDF):

> "Another question is the following. In Presburger arithmetic it is decidable whether or not a formula is equivalent to a formula in the structure without $<$, cf. [CF10]. What about the case of the structure $\langle\mathbb{R},+,<,\mathbb{Z}\rangle$ ?"

**Scope note:** This target addresses **only** the Section 9 (p. 18:25) order-elimination decidability question quoted above. It explicitly **excludes** the separate Section 9 question regarding removing the assumption that $X$ is $\langle \mathbb{R}, +, <, \mathbb{Z} \rangle$-definable in Theorem 6.1, which Footnote 2 of the paper notes was subsequently resolved in `arXiv:2102.06160`.

**Coverage of both signatures:** In $\langle \mathbb{R}, +, \mathbb{Z} \rangle$ (without the constant $1$), $1$ is not $\emptyset$-definable because $x \mapsto -x$ is an automorphism. Our proof resolves the question affirmatively for **every** arity $n \ge 1$ under **both** interpretations of "the structure without $<$":

1. $\langle \mathbb{R}, +, \mathbb{Z} \rangle$ — signature $\mathcal{L}_0 = (+, 0, =, \mathbb{Z})$ (no constant $1$);
2. $\langle \mathbb{R}, +, \mathbb{Z}, 1 \rangle$ — signature $\mathcal{L}_1 = (+, 0, 1, =, \mathbb{Z})$ (with constant $1$).

The proof is completely self-contained and does **not** invoke `[CF10]` (Choffrut and Frigeri, *DMTCS* 12(1):20–38, 2010) as a black box; it proves the required Presburger order-free decidability theorem (with and without $1$) from scratch.

## Resolution Summary

- **Answer:** **Yes (decidable)** for all $n \ge 1$, both for $\langle \mathbb{R}, +, \mathbb{Z} \rangle$ and for $\langle \mathbb{R}, +, \mathbb{Z}, 1 \rangle$.
- **Proof:** [PROOF.md](PROOF.md) establishes:
  1. **Lemma 1** — exact $(\mathbb{Z}/M\mathbb{Z})^\times$-invariance characterization of subsets of $(\mathbb{Z}/M\mathbb{Z})^k$ definable by Boolean combinations of $\{a \cdot z \equiv 0 \pmod d\}$ ($d \mid M$);
  2. **Theorem 1** — effective quantifier elimination for $\langle \mathbb{R}, +, \mathbb{Z} \rangle$ in $\mathcal{L}_0' = (+, 0, -, =, \{P_m\}_{m \ge 1})$ and for $\langle \mathbb{R}, +, \mathbb{Z}, 1 \rangle$ in $\mathcal{L}_1' = \mathcal{L}_0' \cup \{1\}$ (where $P_m(t) \iff t \in m\mathbb{Z}$), via Bézout's identity over $\mathbb{R}$, period $Q$, and a homogeneity split over $L' \subseteq L$ with Lemma 1 to keep $\mathcal{L}_0'$ free of the constant $1$;
  3. **Corollary 1** — effective quantifier elimination for $\langle \mathbb{Z}, +, 0 \rangle$ in $\mathcal{L}_0'$ and for $\langle \mathbb{Z}, +, 1 \rangle$ in $\mathcal{L}_1'$;
  4. **Theorem 2** — self-contained decision procedure `Decide_Z(Z, k, has_one)` for whether a Presburger-definable set $Z \subseteq \mathbb{Z}^k$ ($k \ge 0$) is definable in $\langle \mathbb{Z}, +, 0 \rangle$ (resp. $\langle \mathbb{Z}, +, 1 \rangle$), using Presburger quantifier-elimination hyperplane refinement, $\mathrm{rec}$-dimension-$k$ cells, Minkowski–Weyl flat covers, Smith Normal Form unimodular parametrizations, and simultaneous symmetric-difference peeling $Z \triangle Z_d$;
  5. **Theorem 3** — decision procedure `Decide_R(X, n, has_one)` for whether a $\langle \mathbb{R}, +, <, \mathbb{Z} \rangle$-definable set $X \subseteq \mathbb{R}^n$ ($n \ge 1$) is definable in $\langle \mathbb{R}, +, \mathbb{Z} \rangle$ (resp. $\langle \mathbb{R}, +, \mathbb{Z}, 1 \rangle$), using the Bès–Choffrut Theorem 2.3 decomposition $X = \bigcup_k (X_k^{(I)} + X_k^{(F)})$, continuous dimension $d$, direction slices $X_{d, W}$, rational-lattice denominator bounds $D_W$, `Decide_Z`, and symmetric-difference peeling $X \triangle X_d$.
- **Exact finite verification script:** [verify.py](verify.py) (SHA8 `4115b8d0`, `817` lines / `27009` bytes / `6236` AST nodes, pure integer, imports `ast` and `signal` only, `0` floor-division `//` ops, `signal.alarm(30)`, hardened AST self-audit). It independently tests Bézout quantifier elimination over $\mathbb{Q}(\sqrt{2})$, Lemma 1 orbit characterizations and unit-group surjectivity, $\mathcal{L}_0'$ period-$Q$ homogeneity, unimodular Smith pullback, Theorem 2/3 decision logic across all 21 executed $n = 1, 2, 3$ cases (including 5 order-dependent rejections via cell-residue disagreement or $\dim(X \triangle X_d) \ge d$, 6 origin/unit-invariance separations between $\mathcal{L}_1$ and $\mathcal{L}_0$, $\{1, -1\}$, multi-stage peeling, and $D_W$-scaled slices).

## Limitations & Unchecked Literature

- **No machine-checked formalization or external peer review:** The proof in [PROOF.md](PROOF.md) is a complete written mathematical proof verified numerically on finite instances by [verify.py](verify.py); it has not yet been formalized in a proof assistant (e.g., Lean 4) or externally peer-reviewed.
- **Computational complexity not optimized:** The decision procedure is effective (recursively computable) via iterated quantifier elimination, polyhedral arrangement refinement, and Minkowski–Weyl vertex/ray computation; we do not analyze or optimize its elementary/non-elementary worst-case runtime.
- **Uninspected secondary literature:** Two potentially adjacent references — Fujita (*Mathematical Logic Quarterly*, 2023, paywalled) and Semenov–Soprunov (2021, on $(\mathbb{Z}, S)$, not inspected directly) — could not be full-text checked during prior-art screening.
