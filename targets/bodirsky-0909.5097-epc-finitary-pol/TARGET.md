---
source: "Manuel Bodirsky, Martin Hils, and Barnaby Martin, \"On the Scope of the Universal-Algebraic Approach to Constraint Satisfaction\", Logical Methods in Computer Science (LMCS) 8(3:13):1-30 (submitted January 17, 2011; published September 12, 2012; doi:10.2168/LMCS-8(3:13)2012; arXiv:0909.5097v6)"
status: reported
outcome: disproved
owner: audit-3
updated: "2026-12-25T15:36:00Z"
vor_url: "https://lmcs.episciences.org/674"
license: "CC-BY-ND 2.0"
identifiers:
  - "arXiv:0909.5097"
  - "doi:10.2168/LMCS-8(3:13)2012"
---

# Disproof of Finitary-Polymorphism Preservation for Saturated EPC Structures with Model-Complete Core Theories

## Exact Primary Statement (Verbatim)

From the compiled *Logical Methods in Computer Science* (**LMCS**), Vol. **8**(3:13), pp. 1–30 VoR PDF (`https://lmcs.episciences.org/674/pdf`, landing page `https://lmcs.episciences.org/674`, submitted January 17, 2011, published September 12, 2012, `doi:10.2168/LMCS-8(3:13)2012`, pure diamond open access, `CC-BY-ND 2.0` on p. 30; byte-identical to `arXiv:0909.5097v6`):

- **Preservation theorem (Section 3.1, Theorem 3.5, p. 9):**
  > "Theorem 3.5. Let $\mathfrak{A}$ be a structure, over a countable signature, that is $\omega$-saturated and has the homomorphism lifting property. Then a fo-definable relation $R$ is preserved by the $\omega$-polymorphisms of $\mathfrak{A}$ if and only if $R$ is pp-definable in $\mathfrak{A}$, i.e. $\mathrm{Inv}(\mathrm{Pol}^{\omega}(\mathfrak{A})) \cap \langle \mathfrak{A} \rangle_{\mathrm{fo}} = \langle \mathfrak{A} \rangle_{\mathrm{pp}}$."

- **Relevant definitions (Section 2.1, pp. 4–6; Section 3.1, pp. 7–8; Section 4.1, p. 12; Section 4.2.2, p. 17):**
  - *Direct power and polymorphisms (p. 6):* $\mathrm{Pol}^{\omega}(\mathfrak{A})$ and $\mathrm{Pol}(\mathfrak{A})$ denote the sets of $\kappa$-polymorphisms (homomorphisms $\mathfrak{A}^{\kappa} \to \mathfrak{A}$ with respect to the direct product) for $\kappa \le \omega$ and for finite $\kappa$, respectively; $\mathrm{Inv}(F)$ is the set of relations preserved componentwise by all operations in $F$; $\langle \mathfrak{A} \rangle_{\mathrm{fo}}$ and $\langle \mathfrak{A} \rangle_{\mathrm{pp}}$ are the sets of relations first-order and primitive positive definable over $\mathfrak{A}$ without parameters.
  - *Saturation and homomorphism lifting (p. 5, Definition 3.1 & Lemma 3.2, pp. 7–8):* An infinite structure $\mathfrak{A}$ is *saturated* if it is $|\mathfrak{A}|$-saturated. Every saturated structure of cardinality $\kappa = \kappa^{\omega}$ (in particular $2^{\omega}$) is $\omega$-saturated and has the homomorphism lifting property (Lemma 3.2).
  - *Existential-positively closed (Definition 4.1, p. 12):* "A model $\mathfrak{A}$ is existential-positively closed for $T$ – or short epc – iff $\mathfrak{A} \models T$ and for any homomorphism $h$ from $\mathfrak{A}$ into another model $\mathfrak{B}$ of $T$, any tuple $\bar{a}$ from $\mathfrak{A}$, and any existential positive formula $\phi$ with $\mathfrak{B} \models \phi(h(\bar{a}))$ we have that $\mathfrak{A} \models \phi(\bar{a})$."
  - *Model-complete core theory (Section 4.2.2, p. 17, Theorem 4.15):* A theory $T$ is *model-complete* if every embedding between models of $T$ is elementary, and a *core theory* if every homomorphism between models of $T$ is an embedding; $T$ is a *model-complete core theory* iff every model of $T$ is epc for $T$ iff every first-order formula is equivalent to an existential-positive formula modulo $T$.

- **Open Question (Section 6 *Concluding remarks and open problems*, p. 29):**
  > "The following question is left for future research: can we strengthen our preservation theorem (Theorem 3.5) to show, under the additional assumption that $\mathfrak{A}$ is epc (or epc and saturated, or has a model-complete core theory), that a first-order definable relation is pp-definable if and only if it is preserved by the *finitary* polymorphisms of $\mathfrak{A}$?"

## Resolution Summary

**Answer: NO (DISPROVED).** In [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md), we construct in pure **ZFC** (without the Continuum Hypothesis) an explicit structure $\mathfrak{M}_{2^\omega}$ over a **finite** relational signature $\tau = \{A, \overline{A}, E, \overline{E}, R, \overline{R}, N\}$ (two unary and five binary relations) that simultaneously satisfies **all** hypotheses of Theorem 3.5 and **all** strengthening assumptions proposed in the Section 6 open question, yet violates $\mathrm{Inv}(\mathrm{Pol}(\mathfrak{M}_{2^\omega})) \cap \langle \mathfrak{M}_{2^\omega} \rangle_{\mathrm{fo}} = \langle \mathfrak{M}_{2^\omega} \rangle_{\mathrm{pp}}$:

- **Saturation & homomorphism lifting (ZFC):** $\mathfrak{M}_{2^\omega}$ is the disjoint union of $2^\omega$ copies of each of the countably many chain types $\omega_0, \omega_1, \omega_2, \dots, \omega_\infty, \mathbb{Z}_0, \mathbb{Z}_1, \mathbb{Z}_\infty$ (where $\omega_j$ is an $\omega$-successor chain with $R$-edges on all $E$-steps except the $j$-th step, $\omega_0$/$\mathbb{Z}_0$ have no $R$-edges, $\omega_\infty$/$\mathbb{Z}_\infty$ have all $R$-edges, and $\mathbb{Z}_1$ omits one $R$-edge), augmented with exact complements $\overline{A}, \overline{E}, \overline{R}$ and inequality $N$. It has cardinality $2^\omega = (2^\omega)^\omega$, is **$2^\omega$-saturated** (hence saturated and $\omega$-saturated), and has the **homomorphism lifting property** (Lemma 3.2).
- **Model-complete core theory & epc in every sense:** Its complete first-order theory $T = \mathrm{Th}(\mathfrak{M}_{2^\omega})$ is a **model-complete core theory** (proved via Robinson's model-completeness test and complement axioms), so $\mathfrak{M}_{2^\omega}$ is **epc for $T$**, **epc for $\mathrm{Th}_{\forall\exists^+}(\mathfrak{M}_{2^\omega})$**, and even **epc for $\mathrm{Th}_{\forall^-}(\mathfrak{M}_{2^\omega})$**.
- **Finitary vs. $\omega$-ary polymorphism separation:** The first-order definable unary relation
  $$P(x) := A(x) \wedge \Bigl(\exists y\,R(x, y) \;\vee\; \exists y, z\,\bigl(E(x, y) \wedge R(y, z)\bigr)\Bigr)$$
  (selecting all $\omega$-chain roots except those of $\omega_0$) is preserved by **every finitary polymorphism** $f : \mathfrak{M}_{2^\omega}^m \to \mathfrak{M}_{2^\omega}$ ($m < \omega$) by a direct pigeonhole argument, yet is **not pp-definable** in $\mathfrak{M}_{2^\omega}$, witnessed by an explicit injective $\omega$-polymorphism $F : \mathfrak{M}_{2^\omega}^\omega \to \mathfrak{M}_{2^\omega}$ mapping $(v_1, v_2, v_3, \dots) \in (P^{\mathfrak{M}_{2^\omega}})^\omega$ (where $v_j$ is the root of an $\omega_j$-component) to the root of an $\omega_0$-component outside $P^{\mathfrak{M}_{2^\omega}}$.
- We also include a short self-contained remark presenting an even simpler countable-signature counterpart over $\tau_{\mathrm{cnt}} = \{N\} \cup \{U_i, V_i : i \ge 1\}$ with the exact same properties.

The finite-window axiomatics, finitary pigeonhole preservation, 4-case injective product homomorphism $F$ on all 7 relations of $\tau$, Robinson's Test finite-subset embeddings across all 6 component types, $\mathrm{Th}_{\forall^-}$-epc quotient-embedding algorithm, and the countable-signature counterpart are verified by exact pure-integer computation on finite truncations in [verify.py](verify.py).

## Scope and Non-Claims

- Refutes the Section 6 open question (p. 29) of Bodirsky, Hils, and Martin (*LMCS* **8**(3:13):1–30, 2012) under **both** finite relational signatures (7 relations, arity $\le 2$) and countable signatures, and under **all** parenthetical strengthenings simultaneously ($\mathfrak{A}$ saturated of cardinality $2^\omega$, $\omega$-saturated with the homomorphism lifting property, epc for $\mathrm{Th}(\mathfrak{A})$, $\mathrm{Th}_{\forall\exists^+}(\mathfrak{A})$, and $\mathrm{Th}_{\forall^-}(\mathfrak{A})$, and having a model-complete core theory).
- Does **not** contradict Theorem 3.5 (p. 9, which uses $\omega$-polymorphisms), Theorem 2.3 (p. 6, for finite or $\omega$-categorical structures; note $\mathfrak{M}_{2^\omega}$ is not $\omega$-categorical because it realizes infinitely many $1$-types $\omega_j$), or any result in Sections 3–5.
- Does **not** claim minimality of the signature size $|\tau| = 7$, nor does it classify which non-$\omega$-categorical model-complete core theories satisfy $\mathrm{Inv}(\mathrm{Pol}(\mathfrak{A})) \cap \langle \mathfrak{A} \rangle_{\mathrm{fo}} = \langle \mathfrak{A} \rangle_{\mathrm{pp}}$.
- Not external peer review and not formalized in Lean 4.
