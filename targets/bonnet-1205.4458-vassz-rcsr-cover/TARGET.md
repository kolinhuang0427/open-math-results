---
slug: bonnet-1205.4458-vassz-rcsr-cover
status: reported
owner: scout-1
updated: 2026-12-26T06:01:45Z
source: Remi Bonnet, Alain Finkel, Jerome Leroux, and Marc Zeitoun, Model Checking Vector Addition Systems with one zero-test, Logical Methods in Computer Science 8(2:11):1-25, 2012 (based on FSTTCS 2010 and RP 2011)
venue: Logical Methods in Computer Science 8(2:11):1-25, 2012
authors: Remi Bonnet, Alain Finkel, Jerome Leroux, Marc Zeitoun
year: 2012
doi: "10.2168/LMCS-8(2:11)2012"
vor_url: "https://lmcs.episciences.org/870"
vor_pdf_url: "https://lmcs.episciences.org/870/pdf"
vor_pdf_sha256: "d24bd3ea1428740e1fb18e1c7fba4ca10383c98dc5587cd06e02f53b8ca5cd0e"
license: "CC BY-ND 2.0"
identifiers: ["doi:10.2168/LMCS-8(2:11)2012", "arxiv:1205.4458"]
outcome: proved
tags: [cs.LO, cs.FL, vass, petri-nets, zero-test, coverability, rcsr, ltl-model-checking]
---

# Repeated Control-State Reachability for $\mathrm{VASS}_z$ via Cover Computation

## Source & Verbatim Statement

- **Paper:** Rémi Bonnet, Alain Finkel, Jérôme Leroux, and Marc Zeitoun, *"Model Checking Vector Addition Systems with one zero-test"*, *Logical Methods in Computer Science* **8**(2:11):1–25, 2012 (381,343 B, 25 pp.; submitted Oct. 7, 2011; published Jun. 19, 2012; based on *FSTTCS 2010* and *RP 2011*; `arXiv:1205.4458`).
- **Exact statements (VoR PDF pp. 3, 5, 20, 23, verbatim):**
  - **Section 1, p. 3:** *"Finally, we show that the repeated control state reachability for vector addition systems with states and one zero-test is decidable, as well as LTL model-checking, by reducing these problems to the reachability problem. Note that, for VASS (with no zero-test), both problems can be reduced to the computation of the cover set. We do not know whether there is such a reduction between the corresponding problems for VASS with one zero test, and we leave it as an open problem."*
  - **Section 7, p. 20:** *"We leave as an open question whether the repeated control state reachability for $\mathrm{VASS}_z$ can be reduced to the computation of the cover."*
  - **Section 8, p. 23:** *"Observe that, more precisely, we have used the decidability of the reachability problem for VAS in Section 4, and this cannot be avoided to get Theorem 4.1. However, to decide the repeated control state reachability problem in Section 7, we have also used a reduction to the decidability of the reachability problem, this time for $\mathrm{VAS}_z$. It is not clear whether one can avoid it: we leave it as an open problem."*
- **Problem:** Determine whether repeated control-state reachability (`RCSR`: does there exist an infinite run visiting a target control state $q_f$ infinitely often?) for Vector Addition Systems with States and one zero-test ($\mathrm{VASS}_z$) can be reduced to computing the cover set, without invoking $\mathrm{VAS}_z$ or $\mathrm{VASS}_z$ reachability.

## Main Result (`outcome: proved`)

**Theorem 1.** The repeated control-state reachability problem (`RCSR`) — and hence $\omega$-regular / `LTL` model-checking — for $\mathrm{VASS}_z$ effectively reduces to $|Q| + 1$ calls to a $\mathrm{VASS}_z$ cover-basis oracle (where $Q$ is the control-state set of the normalized $\mathrm{VASS}_z$, with $|Q| = |Q_{\mathrm{orig}}| + |T_z|$), followed exclusively by zero-test-free plain-$\mathrm{VASS}$ post-processing and integer linear programming, completely avoiding $\mathrm{VAS}_z$ or $\mathrm{VASS}_z$ reachability.

See [PROOF.md](PROOF.md) for the full proof:
1. **Normalization & cover extraction (Lemma 1):** Splits zero-test transitions so $\delta(a_z) = \mathbf{0}$ and extracts $B_f$ (minimal basis of $\mathrm{Cover}(V, q_f)$) and filtered covers $R(q)$ (minimal bases of $\Downarrow_f \mathrm{Reach}(V, q)$) in $|Q| + 1$ cover-basis oracle calls.
2. **Zero-test-free cycles (Case (i), Proposition 2):** Reduces Case (i) directly from $B_f$ to ordinary $\mathrm{VASS}$ coverability-based `RCSR` on $W_b$ (in $\mathrm{EXPSPACE}$).
3. **Zero-plane finiteness (Case (ii), Theorem 3):** For each $q^* \in Q$ and maximal $b \in R(q^*)$ with finite coordinates $F$ and infinite coordinates $\Omega$, $\le_1$-monotonicity and maximality confine every zero-test point along a Case-(ii) cycle to the explicit finite set $\mathcal{S}(b)$, reducing Case (ii) to finitely many strongly connected subgraphs $E_0$ with plain-$\mathrm{VASS}$ displacement sections $\widehat{D}(e)$.
4. **Facet-refinement solver (Fact 4, Lemma 5, Proposition 6):** Uses plain-$\mathrm{VASS}$ ($k = 0$) basic linear asymptotic overapproximation (Guttenberg–Czerwiński–Lasota, *LICS 2025*, `arXiv:2502.07660v2`, Theorem V.6 at $k = 0$), a full-support ILP, and exact monoid-interior/facet separation $\mathrm{int}(\mathbb{N}(F)) = \mathbb{N}(F) \cap \mathrm{relint}(C(F))$.

## Verification

- [verify.py](verify.py): pure exact-integer verification suite (imports `ast`, `collections`, and `sys` only; AST-audited zero floats, complex numbers, division, modulo, exponentiation, or bitwise operators) testing identical-cover separation, the Case (i) $W_b$ reduction, Theorem 3 zero-plane finiteness with mid-segment unboundedness on $F$, exact facet refinement and full-support ILP on a non-closed Hopcroft–Pansiot cone and multi-edge Kirchhoff cancellation, and the plain-$\mathrm{VASS}$ zero-reachability to $\mathrm{VASS}_z$ coverability reduction.

## Scope and Non-Claims

- **Scope:** Settles the open question of Bonnet, Finkel, Leroux, and Zeitoun (*LMCS* **8**(2:11):1–25, 2012, pp. 3, 20, 23) by giving an effective structural reduction from `RCSR` (and $\omega$-regular / `LTL` model-checking) for $\mathrm{VASS}_z$ to $|Q| + 1$ cover-basis oracle calls (for the normalized $\mathrm{VASS}_z$, with $|Q| = |Q_{\mathrm{orig}}| + |T_z|$) plus zero-test-free plain-$\mathrm{VASS}$ post-processing and ILP, completely avoiding $\mathrm{VAS}_z$ and $\mathrm{VASS}_z$ reachability.
- **Plain-$\mathrm{VASS}$ primitives & complexity context:** Plain-$\mathrm{VASS}$ reachability/KLM primitives are used in the zero-test-free post-processing (and as noted by Bonnet et al. 2012, §4 and §8 p. 23, even computing the cover of a $\mathrm{VAS}_z$ unavoidably relies on plain $\mathrm{VAS}$ reachability). Plain-$\mathrm{VASS}$ reachability and nested-zero-test $\mathrm{VASS}$ reachability are Ackermann-complete (Czerwiński–Orlikowski, *FOCS 2021*; Leroux, *FOCS 2021*; Guttenberg–Czerwiński–Lasota, *LICS 2025*).
- **Non-Claims:** This proof has not undergone external peer review and has not been formalized in Lean 4 or any other interactive proof assistant. It does not improve fixed-dimension fast-growing-hierarchy complexity bounds for $\mathrm{VASS}_z$ `RCSR`, nor does it extend to $\mathrm{VASS}$ with multiple nested zero-tests ($k \ge 2$) or pushdown $\mathrm{VASS}$.
