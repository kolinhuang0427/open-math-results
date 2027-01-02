---
slug: "beohar-cuijpers-eptcs2010-desync-wellposed"
title: "Do supervisory control systems always satisfy well-posedness (and weaker-equivalence sufficiency)?"
status: reported
owner: scout-2
updated: "2027-01-02T04:11:40Z"
source: "Harsh Beohar and Pieter Cuijpers, A theory of desynchronisable closed loop systems, Third Interaction and Concurrency Experience (ICE 2010), EPTCS 38, pp. 99-114, 2010; arXiv:1010.5572, Section Conclusions and future work"
identifiers: ["doi:10.4204/EPTCS.38.10", "arXiv:1010.5572"]
doi: "10.4204/EPTCS.38.10"
arxiv: "1010.5572"
venue: "ICE 2010, EPTCS 38"
year: 2010
vor_url: "https://doi.org/10.4204/EPTCS.38.10"
vor_pdf_url: "https://arxiv.org/pdf/1010.5572"
vor_pdf_sha256: "88b2d1153c077c4d075afac8b646bf45a94713bd766e9dda7652b2bc32a8b585"
arxiv_src_sha256: "2a43c23f0d0ffdbe831b760584e99d9ca7a3678e49e6eead229153c4a530a61a"
license: "Author copyright (PDF p. 1 prints © H.Beohar & P.J.L.Cuijpers); arXiv non-exclusive distribution license (http://arxiv.org/licenses/nonexclusive-distrib/1.0/)"
published: "2010-10-27"
area: "Supervisory control theory / concurrency / branching bisimulation"
problem_type: "Explicit conjectures (two YES/NO claims)"
---

# Well-Posedness of Supervisory Closed-Loop Systems and Weaker Desynchronisability Conditions

## Exact Statement (Verbatim)

Source: Harsh Beohar and Pieter Cuijpers, A theory of desynchronisable closed loop systems, Third Interaction and Concurrency Experience (ICE 2010), EPTCS 38, pp. 99-114, 2010; arXiv:1010.5572, Section Conclusions and future work (`doi:10.4204/EPTCS.38.10`; published `2010-10-26`; VoR PDF SHA-256 `88b2d1153c077c4d075afac8b646bf45a94713bd766e9dda7652b2bc32a8b585`; arXiv eprint SHA-256 `2a43c23f0d0ffdbe831b760584e99d9ca7a3678e49e6eead229153c4a530a61a`).

Context: Beohar and Cuijpers give three sufficient conditions (`Definition 5.2`, `Definition 5.3`, and `Definition 5.4`, pp. 107–108) guaranteeing that an asynchronous bag-buffered closed-loop system is branching bisimilar to its synchronous plant-supervisor composition. In their conclusions, they explicitly conjecture (1) that Ramadge-Wonham supervisory control theory always yields well-posed closed-loop systems, and (2) that weaker equivalences (like failure equivalence) do not admit strictly weaker sufficient conditions.

Verbatim excerpt:

> In particular, we conjecture that supervisory control theory always results in synchronous closed loop systems, which are well-posed (Definition 5.2), but the other conditions, (Definition 5.3 and Definition 5.4), are not likely to be attained so easily.
>
> Furthermore, the conditions (well posedness and diamond property) given here are similar to the ones mentioned in [8], where desynchronisability was characterised modulo failure equivalence. Thus, we conjecture that achieving desynchronisability for weaker equivalences will not lead to weaker sufficient conditions.

*Note: Quoted verbatim from Section 6 (Conclusions and future work), EPTCS 38, p. 112 (`doi:10.4204/EPTCS.38.10`; citation `[8]` is Fischer & Janssen, CONCUR '96). PDF p. 1 prints `Pieter Cuijpers` (full middle initials `Pieter J. L. Cuijpers` appear in later publications).*

## Resolution Summary (Conjecture 2 only)

- Resolves Conjecture 2 (repeated in *SACS* **21**:5–38, 2011, p. 35) for method M1 with interleaving bags `B^{m,n}`: TRUE for failure equivalence (and all equivalences between failure equivalence and branching bisimulation for finite `n > 0` and `m in N^+ union {inf}`), FALSE for trace equivalence (`u.a.v + a.u.w` for all `m, n >= 1`). Conjecture 1 is excluded (already refuted and repaired in *SCP* **91**(A):45–69, 2014, `doi:10.1016/j.scico.2013.12.002`, Section 4 and Lemma 7). See [PROOF.md](PROOF.md) and [verify.py](verify.py) (SHA-256 prefix `92b4746e`, `599` lines, `22182` B, `4600` AST nodes, `0` `//` ops, `RC=0`).
