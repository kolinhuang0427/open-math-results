---
title: "Exponential for FinCoh Modeling the Algebraic or Differential Lambda-Calculus"
status: reported
owner: scout-1
updated: "2027-01-01T09:13:53Z"
source: "Pierre Hyvernat, From Coherent to Finiteness Spaces, Logical Methods in Computer Science 7(3:15), 2011, pp. 1–7 (submitted 2011-02-03, published 2011-09-22; 7 PDF pp., 129,770 B), Conclusion pp. 6–7"
identifiers: ["doi:10.2168/LMCS-7(3:15)2011", "arXiv:0905.4059v5", "lmcs:1131"]
doi: "10.2168/LMCS-7(3:15)2011"
vor_url: "https://lmcs.episciences.org/1131"
vor_pdf_url: "https://lmcs.episciences.org/1131/pdf"
vor_pdf_sha256: "a420923d68844b953597cd4ad412cf10bdf439042466cf9b475d17dff0137c0e"
license: "CC BY-ND 2.0 (Creative Commons Attribution-NoDerivs License, http://creativecommons.org/licenses/by-nd/2.0/, PDF p. 7; Episciences landing page lists https://arxiv.org/licenses/nonexclusive-distrib/1.0)"
published: "2011-09-22"
area: "Linear logic / denotational semantics / differential lambda-calculus / category theory"
problem_type: "construction / characterization (exponential modality on FinCoh extending it to a model of the algebraic or differential lambda-calculus)"
---

# Exponential for FinCoh Modeling the Algebraic or Differential Lambda-Calculus

## Problem Statement (Verbatim)

Source: Pierre Hyvernat, *From Coherent to Finiteness Spaces* (Episciences landing title: *Coherent and finiteness spaces*), *Logical Methods in Computer Science* **7**(3:15), 2011, pp. 1–7 (`doi:10.2168/LMCS-7(3:15)2011`, `lmcs:1131`, `arXiv:0905.4059v5`; submitted `2011-02-03`, published `2011-09-22`; served VoR PDF `129,770` B, `7` pp. == `pp. 1–7`, `0` errata, SHA-256 `a420923d68844b953597cd4ad412cf10bdf439042466cf9b475d17dff0137c0e`; license PDF p. 7 `CC BY-ND 2.0`).

The paper connects Girard's coherent spaces $\mathbf{Coh}$ to Ehrhard's finiteness spaces $\mathbf{Fin}$ (over the qualitative rig $\{0, 1\}$ with $1 + 1 = 1$) via the infinite Ramsey theorem, constructing the full linear subcategory $\mathbf{FinCoh}$ of $\mathbf{Fin}$ whose objects are coherent spaces and whose morphisms are $\mathbf{FinCoh}[C, D] = \mathcal{F}((C \otimes D^\perp)^\perp)$, where $\mathcal{F}(C)$ is the family of subsets containing no infinite anticlique. This preserves the additive and multiplicative structure of linear logic. In the Conclusion (pp. 6–7), Hyvernat rules out the standard set-based and multiset-based exponentials (since $K_n \simeq K_n^\perp$ in $\mathbf{FinCoh}$ via $\mathbf{Rel}/\mathbf{Set}$, yet $|!K_n| = 2^n \neq n + 1 = |!(K_n^\perp)|$, and similarly for multisets), and rules out all four variants of non-uniform coherent spaces (citing infinite Ramsey for $3$ colors).

**Open problem (Conclusion, p. 7, verbatim):**

> *"Finding an appropriate notion of exponential to extend this category to a model of the algebraic $\lambda$-calculus, or better yet, of the differential $\lambda$-calculus is thus left open at this point."*

## Why This Matters

- Qualitative denotational semantics of the algebraic and differential $\lambda$-calculi requires a model whose hom-sets admit finite unions (nondeterministic sums) together with a well-behaved exponential modality `!` (supporting contraction/weakening and, for the differential $\lambda$-calculus, codereliction/coweakening/cocontraction).
- Constructing such an exponential on $\mathbf{FinCoh}$ (or proving a structural impossibility theorem showing no functorial exponential commuting with the forgetful functor to $\mathbf{Rel}$ / extending $\mathbf{FinCoh}$ to a differential category exists) resolves whether Ramsey-style coherent-finiteness spaces can support full qualitative differential semantics.

## Result & Artifacts

- **Proof (negative resolution):** [PROOF.md](PROOF.md) gives a complete, self-contained proof that $\mathbf{FinCoh}$ (on countable webs, per `lmcs-coherence.tex`, lines 99 and 132) admits **no** exponential modality satisfying the standard Seely axioms **(A1)–(A6)** — ruling out all new-Seely categories, Bierman linear exponential comonads (monoidal coalgebra modalities) with binary Seely isomorphisms (hence standard co-Kleisli Cartesian closed models of the qualitative algebraic $\lambda$-calculus over $\mathbb{B}$), Benton LNL adjunctions with any Cartesian category, Lafont cofree commutative comonoids, and differential storage categories whose storage modality is a monoidal coalgebra modality (differential $\lambda$-calculus).
  - **Theorem 1 & Corollary 1** prove via transfinite rank peeling of fat sets on $\mathbb{N}^{<\omega}$ (pure ZF) that every reflexive symmetric graph whose infinite cliques have finite coordinate projections admits an infinite anticlique converging in $\mathbb{N}^{\mathbb{N}}$, showing that Ehrhard's multiset exponential $\mathcal{F}_!(C)$ on $C = (K_\omega^\perp \otimes K_\omega)^\perp$ is not coherent (ruling out all $\mathbf{Rel}$-multiset and $\mathbf{Rel}$-finite-set exponentials).
  - **Theorem 2** eliminates *all* **(A1)–(A6)** exponentials on $\mathbf{FinCoh}$ (without assuming monotonicity or any $\mathbf{Rel}$-lifting) by splitting into $K_1 \cap Z_1 \cap E = \emptyset$ (a direct injection $\mathcal{P}(\mathbb{N}) \hookrightarrow |!K_\omega|$ contradicting countability) and $K_1 \cap Z_1 \cap E \neq \emptyset$ (forcing $|K_D \cap Z_D| = 1$ for $D \cong D \mathbin{\&} D$ and $D = 1$, producing recursive sequence witnesses $w_s \in |!C|$ that reduce to Theorem 1).
  - **Theorem 3** removes the Seely isomorphism **(A6)** under point-monotonicity $S \subseteq T \implies P_S^C \subseteq P_T^C$ (on both $\mathbf{FinCoh}$ and uncountable $\mathbf{FinCoh}_{\mathrm{all}}$), and **Theorem 4** proves sharpness of countability via the non-monotone adjunction-induced Seely comonad $!X = J(\mathcal{F}(X))$ on $\mathbf{FinCoh}_{\mathrm{all}}$ (which models the qualitative algebraic $\lambda$-calculus over $\mathbb{B}$ but admits no codereliction).

## Verification

Command:
```sh
.venv/bin/python -u -B -W error targets/hyvernat-lmcs2011-fincoh-diff-exp/verify.py
```

The initial screening probe verified:
1. AST self-audit of the script;
2. For $n = 2, 3, 4, 5$: the complete graph $K_n$ and its reflexive-complement dual $K_n^\perp$ (edgeless graph on $n$ vertices) have equal vertex count $n$ (hence are isomorphic in $\mathbf{Set}/\mathbf{Rel}$ and $\mathbf{FinCoh}$), whereas the finite-clique exponential webs satisfy $|!K_n| = 2^n$ and $|!(K_n^\perp)| = n + 1$, strictly unequal for every $n \ge 2$ (confirming p. 6);
3. For the $4$-vertex coherent space $P_4$, the exact clique/anticlique duality $\mathcal{C}(P_4) = \mathcal{A}(P_4^\perp)$;
4. On a concrete $2$-vertex non-uniform coherent space (one neutral edge between distinct vertices $0, 1$), that the naive clique/anticlique choice violates $\mathcal{C}(C) \subseteq \mathcal{F}(C)$ (p. 6).

The standalone pure-integer, zero-float, AST-audited verifier [verify.py](verify.py) retains these baseline finite-graph checks and adds finite sanity checks and negative controls for Theorems 1–4 of [PROOF.md](PROOF.md) (finite-tree rank peeling and anticlique extraction, finite-model splitting/support checks, the $J \circ \mathcal{P}$ finite contrast and codereliction failure, and the $1 \oplus X$ non-example). Because Theorems 1–4 are infinitary, [verify.py](verify.py) checks finite analogues rather than providing an exhaustive proof.

## Scope and Non-Claims

- Status is `reported` (cleared strictly blind adversarial audit in [AUDIT.md](AUDIT.md) and independent Gate 3 in [notes/novelty-g3-watch-2-20270101.md](notes/novelty-g3-watch-2-20270101.md)).
- Resolves Hyvernat's open problem (`lmcs-coherence.tex`, lines 640–642) negatively for all **(A1)–(A6)** exponentials on $\mathbf{FinCoh}$ (and all Seely-free point-monotone **(A1)–(A5)** exponentials).
- Does **not** rule out Bierman linear exponential comonads on $\mathbf{FinCoh}$ that fail *both* the binary Seely isomorphism **(A6)** and point-monotonicity, bare coalgebra modalities lacking **(A4)** ($\mathrm{dig}_0$ comonoidality), uncountable-web differential storage categories on $\mathbf{FinCoh}_{\mathrm{all}}$ with $K_1 \cap Z_1 \cap E = \emptyset$, or changing the base category/rig (e.g., $\mathbf{Fin}$, $\mathbf{FinCoh}_{\mathrm{all}}$, or countably cofinal subcategories).
- This target document and [PROOF.md](PROOF.md) are not externally peer-reviewed and not formalized in Lean 4.
