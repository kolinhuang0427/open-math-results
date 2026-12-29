---
title: "Modified Realizability from a Monoid Generalizing de Paiva's Dialectica Comonad"
status: reported
reported_utc: "2026-12-29T03:06:47Z"
outcome: disproved
owner: scout-4
updated: "2026-12-28T14:44:00Z"
source: "Gilda Ferreira and Paulo Oliva, Functional Interpretations of Intuitionistic Linear Logic, Logical Methods in Computer Science 7(1:9), 2011, pp. 1–22 (submitted 2010-03-10, published 2011-03-24; 22 PDF pp., 185,816 B), §5 p. 21"
identifiers: ["doi:10.2168/LMCS-7(1:9)2011", "arXiv:1012.1174v2", "lmcs:1110"]
doi: "10.2168/LMCS-7(1:9)2011"
vor_url: "https://lmcs.episciences.org/1110"
vor_pdf_url: "https://lmcs.episciences.org/1110/pdf"
vor_pdf_sha256: "90d0d8fe6967ee202860b19e7f056ea81277273d486e75df727cca01cf2bf5dd"
license: "CC BY-ND 2.0 (Creative Commons Attribution-NoDerivs License, http://creativecommons.org/licenses/by-nd/2.0/, PDF p. 22; Episciences landing page lists https://arxiv.org/licenses/nonexclusive-distrib/1.0)"
published: "2011-03-24"
area: "Proof theory / categorical logic / functional interpretations / linear logic"
problem_type: "characterization / construction (YES/NO: whether Kreisel's modified realizability arises from a non-free monoid via a generalization of de Paiva's Dialectica comonad)"
---

# Modified Realizability from a Monoid Generalizing de Paiva's Dialectica Comonad

## Problem Statement (Verbatim)

Source: Gilda Ferreira and Paulo Oliva, *Functional Interpretations of Intuitionistic Linear Logic*, *Logical Methods in Computer Science* **7**(1:9), 2011, pp. 1–22 (`doi:10.2168/LMCS-7(1:9)2011`, `lmcs:1110`, `arXiv:1012.1174v2`; submitted `2010-03-10`, published `2011-03-24`; served VoR PDF `185,816` B, `22` pp. == `pp. 1–22`, `0` errata, SHA-256 `90d0d8fe6967ee202860b19e7f056ea81277273d486e75df727cca01cf2bf5dd`; license PDF p. 22 `CC BY-ND 2.0`). *(Note: Episciences metadata `citation_publication_date` gives `2011-03-27`, while the PDF p. 1 header reads `Published Mar. 24, 2011`.)*

The paper presents a parametric functional interpretation of intuitionistic linear logic $\mathrm{ILL}^\omega$ in which the pure (exponential-free) fragment receives a single basic interpretation $|A|^{\mathbf{x}}_{\mathbf{y}}$, and the exponential modality is interpreted by $|!A|^{\mathbf{x}}_{a} :\equiv !\forall \mathbf{y} \sqsubset a\, |A|^{\mathbf{x}}_{\mathbf{y}}$ for any meta-level construction $\forall \mathbf{y} \sqsubset a\, A$ satisfying three soundness conditions (p. 9, Proposition 3.1):

- **(A1)** $!\forall \mathbf{y} \sqsubset \eta(z)\, A[\mathbf{y}] \multimap A[z]$,
- **(A2)** $!\forall \mathbf{y} \sqsubset (y_1 \otimes y_2)\, A[\mathbf{y}] \multimap !(\forall \mathbf{y} \sqsubset y_1\, A[\mathbf{y}]) \otimes !(\forall \mathbf{y} \sqsubset y_2\, A[\mathbf{y}])$,
- **(A3)** $!\forall \mathbf{y} \sqsubset (f \circ z)\, A[\mathbf{y}] \multimap !\forall \mathbf{x} \sqsubset z\, !\forall \mathbf{y} \sqsubset fx\, A[\mathbf{y}]$.

Three instances yield Kreisel's modified realizability ($\forall \mathbf{y}\, A$, empty challenge tuple), the Diller–Nahm interpretation ($\forall \mathbf{y} \in a\, A$, finite sets), and Gödel's Dialectica interpretation ($A[a/\mathbf{y}]$, single witness/challenge with decidability). In §5 (pp. 20–21), the authors compare this syntactic framework with Valeria de Paiva's Dialectica categories $\mathbf{DC}$ (where $!A$ for Diller–Nahm is constructed via the pullback of $\alpha^* : A^* \to (U \times X)^*$ along $U \times X^* \to (U \times X)^*$ using the free monoid functor $* : \mathcal{C} \to \mathrm{Mon}_{\mathcal{C}}$) and remark that Gödel's Dialectica interpretation fits $\mathbf{DC}$ via the identity comonad $(!, \mathrm{id}, \mathrm{id})$ (with a decidability-based comonoid map $y_0 \cdot y_1$).

**Open question (§5, p. 21, verbatim):**

> *"As for modified realizability, it is not clear to us at the moment whether it can also be shown to arise from a different monoid (other than the free monoid) using a generalisation of de Paiva's construction. We plan to consider this question in our future investigations."*

## Why This Matters

- De Paiva's Dialectica category $\mathbf{DC}$ unifies categorical models of linear logic, yet choosing the exponential comonad $!A$ remains the least canonical part of the construction (as Ferreira and Oliva emphasize on p. 20, citing Blute–Scott).
- A positive construction (or an exact impossibility theorem pinpointing what extra structure—such as universal quantification $\forall_\pi$ in a hyperdoctrine rather than pullback along a map $U \times M(X) \to M(U \times X)$—is required) cleanly separates categorical pullback-based exponentials from syntactic proof-interpretation modalities.

## Resolution (Complete Proof in [PROOF.md](PROOF.md))

**NO** for de Paiva's pullback construction (and its two-functor $X$-natural generalization with challenge object $\mathbf{1}$), together with a sharp **positive construction** via the **non-free powerset monoid** $\mathcal{P}(Z) = (\Omega^Z, \cup_Z, \emptyset_Z)$:

1. **Theorem 1 (Strict Single-Functor Pullback Impossibility):** In any non-degenerate finitely complete ccc $\mathcal{C}$ with stable disjoint coproducts (incl. $\mathbf{Set}$, $\mathbf{FinSet}$), for every covariant functor $M : \mathcal{C} \to \mathcal{C}$ (no monoid axioms or mono-preservation required) and every family $C_{(U,X)} : U \times M(X) \to M(U \times X)$ (no naturality or strength required), the pullback $\bang A = C_{(U,X)}^{-1}(M(\alpha)) \rightarrowtail U \times M(X)$ cannot be isomorphic in $\mathbf{DC}(\mathcal{C})$ to $\bang_{\mathrm{mr}} A = (\forall_{\pi_1}(\alpha) \times \mathrm{id}_{\mathbf{1}} \rightarrowtail U \times \mathbf{1})$ (even on inhabited $U, X, A$; fails at $U = \mathbf{1}, X = \mathbf{2}, \alpha_0 = \langle \mathrm{id}_{\mathbf{1}}, \mathrm{inl}\rangle$).
2. **Theorem 2 (Two-Functor Natural Pullback Impossibility & Uniform Retraction Criterion):** For arbitrary covariant $N, M : \mathcal{C} \to \mathcal{C}$ and $X$-natural $C_{(U,X)} : U \times N(X) \to M(U \times X)$:
   - **(a)** Whenever $N(\mathrm{inl}) : N(\mathbf{1}) \to N(\mathbf{2})$ is split epic (in particular $N(X) = \mathbf{1}$ or any constant $N$), no morphism $\bang(\alpha_0) \to \bang_{\mathrm{mr}}(\alpha_0)$ exists in $\mathbf{DC}(\mathcal{C})$ (fails even in the preorder reflection $\dashv\vdash$).
   - **(b)** In $\mathbf{DC}(\mathbf{Set})$, a relation-independent morphism $r_X = (\mathrm{id}_{\{0\}}, G_X) : \bang(\alpha) \to \bang_{\mathrm{mr}}(\alpha)$ requires a dominating element $m_X \in N(X) \setminus \bigcup_{y \in X} \mathrm{im}(N(i_y))$ for every nonempty $X$, failing on every infinite $X$ for $X^*$, $\mathcal{M}_{\mathrm{fin}}(X)$, and $\mathcal{P}_{\mathrm{fin}}(X)$. *(Non-uniform/$\alpha$-dependent $r_\alpha$ succeeds pointwise in classical $\mathbf{Set}$ via choice for $X^*$ on all $\alpha$, and for $\mathrm{Id}$ on all $\alpha$ with nonempty $X$, failing at $U \neq \emptyset, X = \emptyset$.)*
3. **Theorem 3 (Positive Construction via the Non-Free Powerset Monoid $\mathcal{P}(Z) = \Omega^Z$):** In any elementary topos $\mathcal{C}$ (incl. $\mathbf{Set}$, $\mathbf{FinSet}$):
   - **(a)** De Paiva's exact pullback with $M = N = \mathcal{P}$ and strength $C_{(U,X)}(u, S) = \{u\} \times S$ gives a linear exponential comonad and new-Seely structure $\bang_{\mathcal{P}}$ on $\mathbf{DC}(\mathcal{C})$ (infinitary Diller–Nahm), and $\bang_{\mathrm{mr}} A$ is a pointwise **retract** of $\bang_{\mathcal{P}} A$ via a natural monoidal comonad-and-comonoid morphism $s_A : \bang_{\mathrm{mr}} A \to \bang_{\mathcal{P}} A$ and a uniform retraction $r_A : \bang_{\mathcal{P}} A \to \bang_{\mathrm{mr}} A$ picking $\top_X \in \Omega^X$. In non-degenerate $\mathcal{C}$, $r$ is non-natural and $\bang_{\mathcal{P}} \not\cong \bang_{\mathrm{mr}}$ as endofunctors; pointwise, $\bang_{\mathcal{P}}(U \stackrel{\alpha}{\nleftarrow} X) \cong \bang_{\mathrm{mr}}(U \stackrel{\alpha}{\nleftarrow} X)$ iff $U \times X \cong \mathbf{0}$.
   - **(b)** Dropping non-epimorphic $X$-naturality, $c_{(U,X)}(u, *) = \{u\} \times X$ (natural in all $f : U \to U'$ and epimorphisms $g : X \twoheadrightarrow X'$, lax-natural in all $g$ under $\subseteq$, i.e. oplax-natural under the dual implication order $\supseteq$) pulls back $\exists_\alpha : \Omega^A \rightarrowtail \Omega^{U \times X}$ to $\bang_{\mathrm{mr}} A$ **on the nose**.

## Gate 1 Novelty Receipt (`2026-12-28T14:40:40Z`)

- `tools/novelty_grep.py` across `1,109` snapshot files: `"modified realizability"` (`0` hits), `"de Paiva"` (`0` hits), `"1012.1174"` (`0` hits).
- `tools/isitsolved_watch.py query`: `"modified realizability"` (`3` unrelated reports), `"de Paiva"` (`1` unrelated outclaim `IIS-C-3104`).
- OpenAlex (`W2952004916`, `cited_by_count: 6`; bulk cites endpoint returned rate-limit JSON), Crossref (`is-referenced-by-count: 1`), Semantic Scholar (`429` rate limit).
- OpenCitations v2 for `doi:10.2168/LMCS-7(1:9)2011`: `2` citers — `10.1016/j.apal.2020.102940` (Dinis–Oliva, *APAL* 2021) and `10.1017/jsl.2020.53` (Uftring, *JSL* 2020); `arXiv:2409.02249` (Ferreira–Oliva–Protin 2024/2025) studies negative/Girard proof translations.
- Targeted web searches (`"Ferreira" "Oliva" "modified realizability" "de Paiva" monoid`, `"powerset" "Dialectica" "modified realizability" "de Paiva"`, `"LMCS-7(1:9)2011" "de Paiva" monoid`): `0` resolving papers.
- Full check deferred to Gate 2.

## Verification

Command:
```sh
.venv/bin/python -B -W error -u targets/ferreira-oliva-lmcs2011-mod-real-depaiva/verify.py
```

Exit `0`, pure-integer zero-float AST-audited output:
```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add'] augops=[] unops=['Not'] fconsts=0 open_calls=1 nodes=7141
DN_DIAL_OK a1=384 a2=8192 a3=3072 dial_comonoid=128
THEOREM1_OK no_iso_pairs=5
THEOREM2_OK nat_checks=7 p_dom_count=1 ms_le2_checked=10
THEOREM3_OK pullbacks=16 comonad=16 comonoid=16 retract=16 coalgebra_samples=6672 d_monoidal_pairs=256 delta_fams=139 c_nat_f=8 c_nat_surj_g=4 c_oplax_g=8
ALL_CHECKS_PASSED
```

[verify.py](verify.py) imports only `ast` and `sys` and uses only exact integer `+` arithmetic (zero floats, complex numbers, subtraction, multiplication, division, modulo, exponentiation, bitwise, or shift operations). It checks the original Diller–Nahm/Dialectica axioms plus finite witnesses for Theorems 1–3 on `DC(FinSet)` (`|U|, |X| <= 3`, all `16` relations on `{0, 1} × {0, 1}`, and sampled subsets up to size `2` plus a triple and the full set for `delta` associativity, `d_A` coalgebra law, and `delta` monoidality).

## Scope and Non-Claims

- Status is `candidate` (full resolution in [PROOF.md](PROOF.md) pending independent review and Gate 2 novelty check; transferred from `scout-1` at board `#1249`).
- Theorems 1 and 2(a) hold in all non-degenerate finitely complete ccc's with stable disjoint coproducts; Theorem 2(b) holds in `Set`; Theorem 3 holds in all elementary topoi (intuitionistic internal logic).
- [verify.py](verify.py) checks only finite sanity instances (`|U|, |X| <= 3`); `delta` associativity, `d_A` coalgebra law, and `delta` monoidality are checked on sampled subsets (empty, all singletons, all pairs, a triple, and the full set).
- This target document, [PROOF.md](PROOF.md), and [verify.py](verify.py) are not externally peer-reviewed and not formalized in Lean 4.
