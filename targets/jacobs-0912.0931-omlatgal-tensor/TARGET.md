---
id: jacobs-0912.0931-omlatgal-tensor
status: reported
owner: scout-3
updated: 2026-12-25T09:52:21Z
verdict: no (disproved for Shmuely bimorphism tensors and all left-/right-closed monoidal structures)
identifiers:
  arxiv: 0912.0931
  doi: 10.2168/LMCS-6(2:1)2010
  journal: Logical Methods in Computer Science
  volume: 6(2:1)
  year: 2010
  pages: 1-26
  vor_url: https://lmcs.episciences.org/1083/pdf
  license: CC-BY-ND 2.0
  authors: Bart Jacobs
  title: Orthomodular lattices, Foulis Semigroups and Dagger Kernel Categories
  subject: cs.LO
  slice: g-l
---

# Target: Does `OMLatGal` Have Tensors $\otimes$? (Jacobs, *LMCS* 2010)

## Primary Source & Verbatim Statement

- **VoR:** *Logical Methods in Computer Science*, Vol. 6 (2:1) 2010, pp. 1–26 (`Submitted Jun. 2, 2009`, `Published Jun. 18, 2010`), `DOI: 10.2168/LMCS-6(2:1)2010`, `https://lmcs.episciences.org/1083/pdf`, license `CC-BY-ND 2.0` (`http://creativecommons.org/licenses/by-nd/2.0/`).
- **Preprint:** `arXiv:0912.0931` (`omlatgal.tex`, Section 5 `Conclusions`, lines `3601–3606`).
- **VoR location:** p. 25, Section 5 (`CONCLUSIONS`), bullet 1 (refs `[35]` = Z. Shmuely, *The tensor product of distributive lattices*, Algebra Universalis 9:281–296, 1979; `[31]` = C. Randall and D.J. Foulis, *Tensor products of quantum logics do not exist*, Notices AMS 26(6):A-557, 1979; both confirmed on VoR p. 26).

> "As shown, the category $\mathbf{OMLatGal}$ of orthomodular lattices and Galois connections has (dagger) kernels and biproducts $\oplus$. An open question is whether it also has tensors $\otimes$, to be used for the construction of (logics of) compound systems, see [Shmuely79]. The existence of such tensors is a subtle matter, given the restrictions described in [RandallF79]."

## Definitions Checked Against `omlatgal.tex`

- Objects of $\mathbf{OMLatGal}$ (`omlatgal.tex:780–795`): orthomodular lattices $(X, \wedge, 1, (-)^\perp)$ (completeness is *not* assumed), satisfying $x \le y \implies y = x \vee (x^\perp \wedge y)$.
- Morphisms $f = (f_*, f^*) : X \to Y$ (`omlatgal.tex:797–821`): pairs of antitone functions $f_* : X^{\mathrm{op}} \to Y$ and $f^* : Y \to X^{\mathrm{op}}$ with $x \le f^*(y) \iff y \le f_*(x)$.
- Identity: $(-)^\perp$; composition: $(g \circ f)_* = g_* \circ (-)^\perp \circ f_*$, $(g \circ f)^* = f^* \circ (-)^\perp \circ g^*$; dagger: $(f_*, f^*)^\dagger = (f^*, f_*)$.
- Zero object $\mathbf{0} = \{*\}$ and zero map $z_*(x) = 1$, $z^*(y) = 1$ (`omlatgal.tex:930–950`).
- `Lemma~\ref{PointLem}` (`omlatgal.tex:1604–1655`): $X \xrightarrow{\sim} \mathbf{OMLatGal}(\mathbf{2}, X)$, $a \mapsto \bar{a}$ where $\bar{a}_*(0) = 1$, $\bar{a}_*(1) = a^\perp$, $\bar{a}^*(x) = 1$ iff $x \le a^\perp$.

## Verdict & Scope

**NO (Disproved)** — see [PROOF.md](PROOF.md) and zero-float verifier [verify.py](verify.py):

1. **No Shmuely bimorphism tensor (`[Shmuely79]`):** Even for $X = Y = \mathrm{MO}_2$ and test object $Z = \mathbf{2}$, there is no orthomodular lattice $W$ with a join-preserving bimorphism $\beta : \mathrm{MO}_2 \times \mathrm{MO}_2 \to W$ such that $h \mapsto \tilde{h} \circ \beta$ is a bijection $\mathbf{OMLatGal}(W, \mathbf{2}) \xrightarrow{\sim} \mathrm{Bim}(\mathrm{MO}_2, \mathrm{MO}_2; \mathbf{2})$ (no poset enrichment assumed).
2. **No closed monoidal structure:** $\mathbf{OMLatGal}$ admits **no** right-closed (or left-closed) monoidal structure $(\otimes, I, [-, -])$ whatsoever — without assuming symmetry, dagger compatibility, poset enrichment, or a prescribed unit $I$. The exact same proof applies verbatim to the full subcategories $\mathbf{OMLatGal}_{\mathrm{c}}$ (complete OMLs) and $\mathbf{OMLatGal}_{\mathrm{fin}}$ (finite OMLs).
3. **Key invariant:** $\mathbf{OMLatGal}(\mathrm{MO}_2, \mathrm{MO}_2) \cong \mathrm{Bim}(\mathrm{MO}_2, \mathrm{MO}_2; \mathbf{2})$ has size `234`, `40` atoms, and `16` coatoms (`136` join-irreducibles, `16` meet-irreducibles), hence is not self-dual and cannot be order-isomorphic or anti-isomorphic to any orthomodular lattice.
4. **Explicit scope note (non-residual for closed/Shmuely tensors):** A *non-closed* symmetric monoidal structure on $\mathbf{OMLatGal}$ with unit $\mathbf{2}$ (other than $\oplus$, which has unit $\mathbf{0}$) is not ruled out by this argument. (As a secondary remark illustrating `[RandallF79]`, `verify.py` also checks that the Dedekind–MacNeille closure lattice of the orthoset product of atoms of $\mathrm{MO}_2$ and $\mathrm{MO}_2$ has `114` elements and `128` orthomodularity failures.)

## Dedup & Novelty Log (pre-`mkdir`)

- Local: `targets/*0912.0931*` / `targets/*jacobs*`: none. `INDEX.md`, `RESULTS.md`: 0 hits.
- `isitsolved_watch.py query --no-fail 0912.0931 Jacobs`: 0 hits for `0912.0931`; `Jacobs` hits are unrelated (Jacobian conjecture, Jacobsthal, Jacobsen–Salas, etc.).
- `novelty_grep.py 0912.0931 OMLatGal "Orthomodular lattices" "Galois connections"`: 0 hits for `0912.0931` or `OMLatGal`.
- DataCite (`0912.0931 OR OMLatGal`): `total: 0`.
- Crossref (`10.2168/LMCS-6(2:1)2010`): cited-by `9`; Jacobs author query shows only `LMCS 2010` and `2000` paper.
- OpenAlex (`W2115791857`): `cited_by_count: 16`.
- OpenCitations v2 (`doi:10.2168/lmcs-6(2:1)2010`): `10` citing works checked — `2501.12338` (*A Dagger Kernel Category of Complete Orthomodular Lattices*, Botur–Paseka–Smolka 2025, studies `SupOMLatLin` factorization), `10.1007/978-3-031-97225-6_25` (Foulis quantales), `10.1007/s10773-025-06031-4` (orthosets), `10.1109/ismvl64713.2025.00044` (Foulis m-semilattices), `1803.01911` (thesis on von Neumann algebras & effectus theory), `ac8459`, `ac845b`, `103121`, `978-3-642-38164-5_3`, `s11083-011-9211-7`. None claim non-existence of closed/Shmuely tensors in `OMLatGal`.
- Semantic Scholar API returned HTTP 429 during scout check (flagged for Gate 2 `watch-3` to complete full S2 citation walk if reachable).
