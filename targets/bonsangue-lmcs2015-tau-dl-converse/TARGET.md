---
title: "Converse of Bialgebra Morphisms Induced by Morphisms of Distributive Laws"
source: "Marcello M. Bonsangue, Helle Hvid Hansen, Alexander Kurz, and Jurriaan Rot, Presenting Distributive Laws, Logical Methods in Computer Science 11(3:2), 2015, Section 6 Discussion and Conclusion, p. 21 (ref. Proposition 5.1, VoR PDF p. 18)"
status: reported
owner: scout-1
updated: "2027-01-02T03:05:04Z"
identifiers: ["doi:10.2168/LMCS-11(3:2)2015", "arXiv:1503.02447", "lmcs:1578"]
doi: "10.2168/LMCS-11(3:2)2015"
vor_url: "https://lmcs.episciences.org/1578"
vor_pdf_url: "https://lmcs.episciences.org/1578/pdf"
vor_pdf_sha256: "3b48b8e81c146cd1e83ec7bbe5a535b420f73e58a173033d54d15fa9a1e112b8"
license: "CC BY-ND 2.0 (https://creativecommons.org/licenses/by-nd/2.0/; VoR PDF p. 23; arXiv preprint: https://arxiv.org/licenses/nonexclusive-distrib/1.0)"
published: "2015-08-07"
area: "Categorical logic / coalgebra / monads and distributive laws"
problem_type: "YES/NO (converse in general categories C vs Set)"
---

# Converse of Bialgebra Morphisms Induced by Morphisms of Distributive Laws

## Exact Statement (Verbatim)

Source: Marcello M. Bonsangue, Helle Hvid Hansen, Alexander Kurz, and Jurriaan Rot, *Presenting Distributive Laws*, *Logical Methods in Computer Science* **11**(3:2), 2015 (`doi:10.2168/LMCS-11(3:2)2015`, `lmcs:1578`, `arXiv:1503.02447`; Episciences metadata: published `2015-08-07`; VoR PDF `355,200` B, SHA-256 `3b48b8e81c146cd1e83ec7bbe5a535b420f73e58a173033d54d15fa9a1e112b8`).

Proposition 5.1 (VoR PDF p. 18, verbatim):

> **Proposition.** If $\tau \colon \lambda \Rightarrow \kappa$ is a morphism of distributive laws, then for all $\phi \colon X \to FTX$ we have that $\tau_X$ is a $\lambda$-bialgebra morphism
> $$\tau_X \colon G_\lambda(\phi) \to I G_\kappa Q(\phi)$$
> or, equivalently, an $F$-coalgebra morphism $\tau_X \colon \langle TX, \phi^\lambda \rangle \to \langle KX, (Q\phi)^\kappa \rangle$.

Open problem (VoR PDF Section 6, *Discussion and Conclusion*, p. 21, verbatim):

> "More technically, it remains an open problem whether a converse of Proposition 5.1 holds. For the special case of $\mathcal{C} = \mathbf{Set}$, such a converse has been proved by Joost Winter (in personal communication). We intend to investigate the general case in future work."

*(Here $\lambda \colon TF \Rightarrow FT$ and $\kappa \colon KF \Rightarrow FK$ are distributive laws of monads $(T, \eta, \mu)$ and $(K, \theta, \nu)$ over an endofunctor $F \colon \mathcal{C} \to \mathcal{C}$, $\tau \colon T \Rightarrow K$ is a monad morphism, and $Q\phi = F\tau_X \circ \phi \colon X \to FKX$.)*

## Candidate Resolution & Artifacts

- **Disproof & exact characterization:** [PROOF.md](PROOF.md) — refutes the literal unrestricted converse of Proposition 5.1 via Counterexamples 1 and 1b (in $\mathbf{Set}$ with finitary $F$ and $\mathrm{Hom}(X, FTX) \ne \emptyset$ for all $X$), Counterexample 2 (in $\mathbf{Set} \sqcup \mathbf{Set}$ with $F$ an involutive equivalence), and Counterexample 3 (in the connected Grothendieck topos $\mathbf{Set}^\to$ with finitary $F$ preserving all colimits and pullbacks and regular-epi $\tau$). Also proves the exact `IFF` on $\mathbf{Set}$ (holds for all $\mathbb{T}, \mathbb{K}, \lambda, \kappa, \tau$ iff $F$ preserves monomorphisms, equivalently $F(\emptyset \to 1)$ is injective) and general sufficiency criteria ($F = \mathrm{Id}_{\mathcal{C}}$; coproduct criterion covering all pointed categories with binary coproducts). Discloses the refined simultaneously-non-degenerate open sub-question (requiring connected topos, weak-pullback-preserving $F$, non-empty $\mathrm{Hom}(X, FTX)$ for all $X$, and $K(0) \ne 0$).
- **Exact finite verifier:** [verify.py](verify.py) (SHA-256 prefix `8e2c1a7f`, `6553` AST nodes, `796` lines, `28833` B, `0` `//` ops, `RC=0`; `.venv/bin/python -B -W error -u verify.py`).
