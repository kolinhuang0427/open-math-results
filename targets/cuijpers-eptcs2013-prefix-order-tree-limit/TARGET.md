---
slug: "cuijpers-eptcs2013-prefix-order-tree-limit"
title: "Whether arbitrary continuous behavior can arise as a projective limit of trees"
status: reported
owner: scout-1
updated: "2027-01-02T04:20:06Z"
source: "P. J. L. Cuijpers, The categorical limit of a sequence of dynamical systems, EXPRESS/SOS 2013, EPTCS 120, pp. 78-92, 2013; arXiv:1307.7445, Section 7 (before Concluding remarks)"
identifiers: ["doi:10.4204/EPTCS.120.7", "arXiv:1307.7445"]
doi: "10.4204/EPTCS.120.7"
arxiv: "1307.7445"
venue: "EXPRESS/SOS 2013, EPTCS 120"
year: 2013
age_years: 13
vor_url: "https://doi.org/10.4204/EPTCS.120.7"
vor_pdf_url: "https://arxiv.org/pdf/1307.7445"
vor_pdf_sha256: "f73d1f6b3165b7374a26f10da68f87aff6660ea68f73a8046853120318cc0cad"
arxiv_src_sha256: "40812eb00ddb999cd92a924dc841407ef5668a52bf73866c30cdaf90ba1d10ac"
license: "CC-BY (Creative Commons Attribution License, verified PDF p. 1)"
published: "2013-07-26"
area: "Concurrency / hybrid systems / category theory / topology"
problem_type: "Explicit conjecture (NO / impossibility)"
---

# Continuous Behavior as Projective Limits of Sequences of Trees

## Exact Statement (Verbatim)

Source: P. J. L. Cuijpers, *The categorical limit of a sequence of dynamical systems*, EXPRESS/SOS 2013, EPTCS 120, pp. 78-92, 2013; `arXiv:1307.7445`, Section 7 (before Concluding remarks) (`doi:10.4204/EPTCS.120.7`; published `2013-07-26`; VoR/arXiv PDF SHA-256 `f73d1f6b3165b7374a26f10da68f87aff6660ea68f73a8046853120318cc0cad`; arXiv eprint SHA-256 `40812eb00ddb999cd92a924dc841407ef5668a52bf73866c30cdaf90ba1d10ac`).

Context: Cuijpers defines the category of prefix orders and partial history-preserving maps and shows that for finite-set-refutable continuous behavior $\Phi$, the projective limit of dyadic tree discretizations equals $\Phi$; for the non-finite-set-refutable differential inclusion $\dot{x} \in \{-1, 1\}$, the same tree sequence yields the closure $\dot{x} \in [-1, 1]$ instead.

Verbatim excerpt:

> We conjecture that it is not possible [to] approximate arbitrary continuous behavior as a limit of a sequence of trees. To approximate arbitrary continuous behavior, we expect to have to revert to nets over prefix orders, and from some point in these nets onwards the prefix orders will not be trees anymore.

*Note: Extracted verbatim from EPTCS 120 (Section 7, before Concluding remarks); paper-specific macros rendered in standard mathematical notation.*

## Initial Tractability Note

- Constructive categorical/topological target (EXPRESS/SOS 2013, EPTCS 120): test whether projective limits of *any* countable sequence of trees (not just dyadic samplings) in this category always satisfy a finite-set-refutability or closure invariant that excludes $\dot{x} \in \{-1, 1\}$!

## Resolution Summary

- **Summary:** Theorem 1 (Kunen well-ordered trees, Section 3) realizes the Carathéodory/AC $\dot{x} \in \{-1, 1\}$ benchmark and every Hausdorff prefix-closed $\Phi$ closed under non-dyadic endpoint extensions as a projective limit of an $\omega$-sequence of $\omega^2$-height trees $D_j$ (arbitrary $\Phi$ lacking non-dyadic-endpoint closure is not claimed); Theorem 2 (finite-history trees) proves even $([0, 1], \le)$ fails.
- **Proof & verifier:** [PROOF.md](PROOF.md) and [verify.py](verify.py) (SHA-256 prefix `4bf5a7f5`, `806` lines, `29926` B, `6545` AST nodes, `4` exact `//` ops at lines `112` [2x], `146`, `558`, `RC=0`, `DET=True`).
