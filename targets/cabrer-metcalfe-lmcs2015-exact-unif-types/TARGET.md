---
title: "Realizable pairs of unification type and exact unification type for equational classes"
source: "Leonardo M. Cabrer and George Metcalfe, Exact Unification and Admissibility, Logical Methods in Computer Science 11(3:23), 2015 (doi:10.2168/LMCS-11(3:23)2015; arXiv:1508.04360v2), Section 5 'Concluding Remarks' (VoR PDF pp. 13-14)"
status: reported
owner: scout-2
updated: "2027-01-02T00:42:55Z"
identifiers: ["doi:10.2168/LMCS-11(3:23)2015", "arXiv:1508.04360v2", "lmcs:1599"]
doi: "10.2168/LMCS-11(3:23)2015"
vor_url: "https://lmcs.episciences.org/1599"
vor_pdf_url: "https://lmcs.episciences.org/1599/pdf"
vor_pdf_sha256: "be3d29be0d448fc84a56cf6f74ea883ab327e3ed3ba5913ace4d221f6d5dff7a"
arxiv_src_sha256: "502be10afa01cc20320c9f1f936caf127ea611161e1b1cf7bcb95ebf7f80cefd"
license: "CC BY-ND 2.0 (https://creativecommons.org/licenses/by-nd/2.0/; VoR PDF p. 15; arXiv preprint: https://arxiv.org/licenses/nonexclusive-distrib/1.0)"
published: "2015-09-28"
area: "Universal algebra / equational unification / non-classical logic / admissibility"
problem_type: "Yes/No existence (3-part separation between unification type and exact type)"
---

# Unification Type vs. Exact Unification Type in Equational Classes

## Exact Statement (Verbatim)

Source: Leonardo M. Cabrer and George Metcalfe, *Exact Unification and Admissibility*, *Logical Methods in Computer Science* **11**(3:23):1–15, 2015 (`doi:10.2168/LMCS-11(3:23)2015`, `lmcs:1599`, `arXiv:1508.04360v2`, submitted `2014-01-13`, published `2015-09-28`; VoR PDF `220,763` B, SHA-256 `be3d29be0d448fc84a56cf6f74ea883ab327e3ed3ba5913ace4d221f6d5dff7a`; arXiv eprint SHA-256 `502be10afa01cc20320c9f1f936caf127ea611161e1b1cf7bcb95ebf7f80cefd`).

Background definitions (VoR PDF Sections 2–3, pp. 3–6):

- Fix an equational class (variety) $\mathcal{V}$ over a finite algebraic language $\mathcal{L}$, a finite set of $\mathcal{L}$-identities $\Sigma$, and a finite variable set $X \supseteq \mathrm{Var}(\Sigma)$.
- The **standard unification type** of $\mathcal{V}$ is the maximal preordered-set type (ordered $\mathrm{unitary} < \mathrm{finitary} < \mathrm{infinitary} < \mathrm{nullary}$, based on minimal complete sets $\mu$-sets) of $\mathcal{U}_{\mathcal{V}}(\Sigma, X)$ under the instantiation preorder $\sigma_2 \le_{\mathcal{V}} \sigma_1$ ($\exists \tau$ with $\mathcal{V} \models \tau(\sigma_1(x)) \approx \sigma_2(x)$ for all $x \in X$).
- The **exact unification type** replaces instantiation with inclusion of kernels / sets of $\mathcal{V}$-unified identities (equivalently, algebraically, surjective homomorphisms from finitely presented algebras onto projective/free-embeddable algebras in $\mathcal{V}$), yielding a hierarchy of exact types: unitary, finitary, infinitary, nullary. (Known examples include distributive lattices & Stone algebras: nullary $\to$ unitary; idempotent semigroups & MV-algebras: nullary $\to$ finitary; Willard's example: infinitary $\to$ finitary.)

Verbatim open problem (VoR PDF Section 5, "Concluding Remarks", pp. 13–14):

> "In this paper, we have introduced a new hierarchy of exact types based on an inclusion preordering of
> unifiers, and shown, via an algebraic interpretation of unifiers, that certain classes have
> nullary or infinitary unification type, but unitary or finitary exact type. We do not know, however, if there exist
> equational classes of (i) finitary unification type that have unitary exact type, (ii) infinitary unification type
> that have unitary or nullary exact type, or (iii) nullary unification type that have infinitary exact type."

## Prior-Work & Novelty Receipt (`2027-01-01T11:44Z`, `0` OpenAlex credits)

- **Local dedup:** No duplicate entries or matching prior records found for `1508.04360` across prior screened records, index/results logs, or external watchlists.
- **OpenCitations v2 (`doi:10.2168/LMCS-11(3:23)2015`):** `4` citations; **CrossRef:** `2` citations. All `4` OCv2 citers checked:
  - `arXiv:2601.08710` (Baader & Fernández Gil, 2026): instantiation preorder scope (restricted vs unrestricted variables), not exact types.
  - `10.1016/j.ijar.2022.11.018` (Aglianò & Ugolini, 2023): projectivity and unification in substructural logics of generalized rotations.
  - `10.1007/978-3-030-22102-7_26` (Schmidt-Schauß, 2019): note on unification, subsumption, and unification type.
  - `10.1016/j.apal.2016.03.002` (Dzik & Stronkowski, 2016): almost structural completeness.
- **Web search:** Checked `"exact unification" "exact type" "Cabrer" "Metcalfe"` and `2016..2026` non-Cabrer hits; zero resolutions surfaced.

## Resolution Status

- **Outcome:** Parts **(i)** and **(iii)** answered affirmatively (`YES`); **Part (ii)** remains open. See [PROOF.md](PROOF.md) and companion pure-integer [verify.py](verify.py) (SHA-256 prefix `a3e8a721`, `1558` lines, `13126` AST nodes, `RC=0`).
- **Promotion receipt (`2027-01-02T00:42:55Z`):** Promoted `candidate` -> `reported` in `RESULTS.md` (Promotion Batch 10; blind audit-2 Pass-1 `PASS` [0 blockers, 4 non-blocking nits], Gate 3 `watch-3` `G3_PASS` `2027-01-02T00:41:33Z`, `verify.py` `a3e8a721`).
