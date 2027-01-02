---
slug: "brutsch-thomas-eptcs2016-baire-games"
title: "Direct algorithm and complexity for Church synthesis with N-memory automata on the Baire space"
status: reported
owner: scout-2
updated: "2027-01-02T04:40:04Z"
source: "Benedikt Brütsch and Wolfgang Thomas, Playing Games in the Baire Space, Cassting'16/SynCoP'16, EPTCS 220, pp. 13-25, 2016; arXiv:1608.00653, Section Summary and Perspectives"
identifiers: ["doi:10.4204/EPTCS.220.2", "arXiv:1608.00653"]
doi: "10.4204/EPTCS.220.2"
arxiv: "1608.00653"
venue: "Cassting'16/SynCoP'16, EPTCS 220"
year: 2016
age_years: 10
vor_url: "https://doi.org/10.4204/EPTCS.220.2"
vor_pdf_url: "https://arxiv.org/pdf/1608.00653"
vor_pdf_sha256: "d9eab03654703d0bc0a75b4ee4213a41bd8df8c951e605168dc360daaa7bf289"
arxiv_src_sha256: "5cb9068a42be02c6bfe5562a0a8aead1f4350a7176709867dab982d11522ac27"
license: "CC-BY (Creative Commons Attribution License, verified PDF p. 1)"
published: "2016-07-31"
area: "Infinite games / automata over infinite alphabets / Church synthesis / complexity"
problem_type: "Exact complexity and direct-algorithm question"
---

# Complexity of Solving $\mathbb{N}$-Memory Parity Games in the Baire Space

## Exact Statement (Verbatim)

Source: Benedikt Brütsch and Wolfgang Thomas, Playing Games in the Baire Space, Cassting'16/SynCoP'16, EPTCS 220, pp. 13-25, 2016; arXiv:1608.00653, Section Summary and Perspectives (`doi:10.4204/EPTCS.220.2`; published `2016-07-31`; VoR PDF SHA-256 `d9eab03654703d0bc0a75b4ee4213a41bd8df8c951e605168dc360daaa7bf289`; arXiv eprint SHA-256 `5cb9068a42be02c6bfe5562a0a8aead1f4350a7176709867dab982d11522ac27`).

Context: Brütsch and Thomas introduce $\mathbb{N}$-memory parity automata and transducers for games where plays are $\omega$-sequences over $\mathbb{N}$ (the Baire space). They prove decidability of winner determination and strategy synthesis by reducing to MSO over $(\mathbb{N}, \mathrm{Succ})$ (non-elementary complexity!) and explicitly list supplying a direct construction and complexity analysis as open items.

Verbatim excerpt:

> Let us address some open issues:
> 1. Find a more direct construction for the decision of the winner and the winning strategy. We have invoked decidability results on MSO-theories.
> 2. Related to the first issue, a complexity analysis should be supplied -- this is missing in the present paper.

*Note: Extracted verbatim from Section Summary and Perspectives, `arXiv:1608.00653` / EPTCS 220 (items 3-6 on logical frameworks, stronger models, $\Sigma^*$, and binary tree omitted; items 1-2 form the crisp core).*

## Resolution Status (`2027-01-01T15:58Z`, Items 1 and 2)

- Standalone [PROOF.md](PROOF.md) and pure-integer [verify.py](verify.py) (SHA-256 prefix `144f950b`, `774` lines, `29209` B, `5509` AST nodes, `1` exact `//` op at line `116`) establish an MSO-free `2EXPSPACE` winner decision procedure, a `3EXPTIME` pushdown transducer strategy extraction, and a self-contained polynomial CRT TQBF `PSPACE`-hardness lower bound (citing the *Fundamenta Informaticae* 2022 journal version `doi:10.46298/fi.8743`, `arXiv:2111.10881`, and bypassing the gap in *EPTCS* **220**'s reachability-to-parity reduction). A pure $\mathbb{N}$-memory transducer extraction and the `PSPACE`-hard vs. `2EXPSPACE` gap remain open.
