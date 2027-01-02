---
slug: "herrmann-sokoli-ziegler-eptcs2013-7d-cross"
title: "Computational complexity of satisfiability of 7-dimensional cross product equations over R"
status: reported
owner: scout-2
updated: "2027-01-02T03:37:58Z"
source: "Christian Herrmann, Johanna Sokoli, and Martin Ziegler, Satisfiability of cross product terms is complete for real nondeterministic polytime Blum-Shub-Smale machines, Machines, Computations and Universality (MCU 2013), EPTCS 128, pp. 85-92, 2013; arXiv:1309.1270, Section 4, Conclusion (p. 91)"
identifiers: ["doi:10.4204/EPTCS.128.16", "arXiv:1309.1270"]
doi: "10.4204/EPTCS.128.16"
arxiv: "1309.1270"
venue: "MCU 2013, EPTCS 128"
year: 2013
age_years: 13
vor_url: "https://doi.org/10.4204/EPTCS.128.16"
vor_pdf_url: "https://arxiv.org/pdf/1309.1270"
vor_pdf_sha256: "49d101f11308434ede9c82b7e19cf8d9adcb9505fbcf4814769ff71e00e2d0a8"
arxiv_src_sha256: "5730a5c77efea46eec8f73c4f732977c6d9173c3ad10e51cb21fde742aa11881"
license: "CC-BY (Creative Commons Attribution License, verified PDF p. 1)"
published: "2013-09-04"
area: "Algebraic complexity / Blum-Shub-Smale / exterior algebra / octonions"
problem_type: "Exact complexity classification (completeness for BP(NP_R^0))"
---

# Complexity of Satisfiability for 7-Dimensional Cross Product Equations

## Exact Statement (Verbatim)

Source: Christian Herrmann, Johanna Sokoli, and Martin Ziegler, Satisfiability of cross product terms is complete for real nondeterministic polytime Blum-Shub-Smale machines, Machines, Computations and Universality (MCU 2013), EPTCS 128, pp. 85-92, 2013; arXiv:1309.1270, Section 4, Conclusion, p. 91 (`doi:10.4204/EPTCS.128.16`; published `2013-09-04`; VoR PDF SHA-256 `49d101f11308434ede9c82b7e19cf8d9adcb9505fbcf4814769ff71e00e2d0a8`; arXiv eprint SHA-256 `5730a5c77efea46eec8f73c4f732977c6d9173c3ad10e51cb21fde742aa11881`).

Context: Herrmann, Sokoli, and Ziegler prove that satisfiability of a single equation built purely by iterating the 3-dimensional cross product on $\mathbb{R}^3$ is complete for $\mathrm{NP}_{\mathbb{R}}^0$ (and its discrete part $\exists\mathbb{R} = \mathrm{BP}(\mathrm{NP}_{\mathbb{R}}^0)$). Notice in the arXiv v1 source (commented out and not printed in the compiled VoR PDF) that the authors mention not relying on a nonexistent "Fact c)", yet they explicitly leave open the complexity of equations over the 7-dimensional (octonionic) cross product in Section 4 (p. 91).

Verbatim excerpt:

> Moreover our proof yields a cross product equation $t'''_{X^2-2}(Y,A,B,C)=A$ solvable over $\mathbb{P}^2(\mathbb{R})$ but not over $\mathbb{P}^2(\mathbb{Q})$, the rational projective plane. In fact the decidability of $\mathrm{XSAT}^0_{\mathbb{P}^2(\mathbb{Q})}$ is equivalent to a long-standing open question [Poon09].
>
> We wonder about the computational complexity of equations over the 7-dimensional cross product.

*Note: Extracted verbatim from the compiled EPTCS 128 VoR PDF, Section 4, p. 91 (`[Poon09]` cited on p. 92; Poonen's rational-projective-plane decidability is flagged as background context only — the target question is the 7D cross product complexity!).*

## Resolution Summary

- Standalone [PROOF.md](PROOF.md) and pure-integer [verify.py](verify.py) (SHA-256 prefix `b3d2550a`, `551` lines, `19703` B, `4913` AST nodes, `2` exact `//` ops at line `125`, `RC=0`) establish the full 7D cross-product satisfiability complexity classification matching 3D (`BP(NP^0_F)`-complete on $\mathbb{P}^6(\mathbb{F})$ for $\mathbb{F} \subseteq \mathbb{R}$, `BP(NP^0_R)`-complete for $\mathrm{XSAT}^0_{\mathbb{R}^7}$, `NP_R`-complete for $\mathrm{XSAT}_{\mathbb{R}^7}$ and $\mathrm{XSAT}_{\mathbb{P}^6(\mathbb{R})}$, and circuit-`PIT`-equivalent for `NONTRIV`/`UNITVEC`/`NONEQUIV`).
