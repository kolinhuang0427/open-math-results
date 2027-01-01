---
title: "Conservativity of Infinitely Branching Datatypes (W-Types) in HasCASL Without Unique Choice"
status: reported
owner: scout-1
updated: "2027-01-01T09:12:03Z"
source: "Lutz Schröder, Bootstrapping Inductive and Coinductive Types in HasCASL, Logical Methods in Computer Science 4(4:17), 2008, pp. 1–27 (submitted 2007-12-15, published 2008-12-25; 27 PDF pp., 338,317 B), §3 p. 13 and Remark 5.12 p. 23"
identifiers: ["doi:10.2168/LMCS-4(4:17)2008", "lmcs:1166"]
doi: "10.2168/LMCS-4(4:17)2008"
vor_url: "https://lmcs.episciences.org/1166"
vor_pdf_url: "https://lmcs.episciences.org/1166/pdf"
vor_pdf_sha256: "47e4d63c9d6f434ab98381bc18f5fdc35b20a08d0ad697f45777f6f49cf649f0"
license: "Creative Commons Attribution-NoDerivs License (PDF p. 27; Episciences landing page lists https://arxiv.org/licenses/nonexclusive-distrib/1.0)"
published: "2008-12-25"
area: "Type theory / categorical logic / constructive mathematics / specification languages"
problem_type: "YES/NO (conservativity of infinitely branching datatypes and W-types without unique choice)"
---

# Conservativity of Infinitely Branching Datatypes (W-Types) in HasCASL Without Unique Choice

## Problem Statement (Verbatim)

Source: Lutz Schröder, *Bootstrapping Inductive and Coinductive Types in HasCASL*, *Logical Methods in Computer Science* **4**(4:17), 2008, pp. 1–27 (`doi:10.2168/LMCS-4(4:17)2008`, `lmcs:1166`; submitted `2007-12-15`, published `2008-12-25`; served VoR PDF `338,317` B, `27` pp. == `pp. 1–27`, `0` errata, SHA-256 `47e4d63c9d6f434ab98381bc18f5fdc35b20a08d0ad697f45777f6f49cf649f0`; license discrepancy: PDF p. 27 prints `Creative Commons Attribution-NoDerivs License` [raw PDF URI `http://creativecommons.org/about/licenses`], while Episciences landing page lists `https://arxiv.org/licenses/nonexclusive-distrib/1.0`).

HasCASL's internal logic is intuitionistic higher-order logic of partial functions **without unique choice** (corresponding categorically to partial cartesian closed categories with equality, sums, and a natural numbers object; quasitoposes in the full setting). Section 5 proves conservativity of finitely branching initial datatypes (Theorem 5.9) via partial-function-space universal types `DTree` and a depth function, bypassing unique choice.

**Open question (§3, p. 13, verbatim):**

> *"Whether or not datatype declarations are conservative in the latter case, which in particular includes the case of infinite branching, remains an open problem; under unique choice, declarations of infinitely branching datatypes are conservative [10, 18, 2]."*

**Refined statement (Remark 5.12, p. 23, verbatim):**

> *"It is an open problem whether our use of the depth function for this purpose in the case of initial datatypes can be generalised so as to cover also infinitely branching datatypes such as the type `Tree a b` from Example 2.2, or more generally W-types, i.e. initial algebras for general polynomial functors $P_q$ as in Remark 5.11 (such types do exist in toposes with nno [16, 10]; even more generally, the existence of W-types implies the existence of initial algebras for dependent polynomial functors [5])."*

*(Example 2.2, p. 9: `free type Tree a b ::= leaf a | branch (b -> List (Tree a b))`.)*

## Resolution

- **Status:** Negative resolution (**NO**) via the typed-assembly quasitopos $\mathbf{Asm}(\mathbf{T})$ over Gödel's System $\mathbf{T}$; see [PROOF.md](PROOF.md), [verify.py](verify.py), [AUDIT.md](AUDIT.md) (Pass-2 `PASS`), and [notes/novelty-g3-watch-3-20270101.md](notes/novelty-g3-watch-3-20270101.md) (`G3_PASS`).

## Initial Screening Notes

- See [notes/novelty-scout-1.md](notes/novelty-scout-1.md) for 5-way local dedup (`0` siblings), `novelty_grep.py`, `isitsolved`, OpenAlex (`3` citations total, `0` relevant), `OCv2` (`2`), and web prior-art checks (`0` prior solutions found).
- See [notes/flash-second-look-scout-1.md](notes/flash-second-look-scout-1.md) for initial categorical/logical analysis (`HARD` — strong candidate for Pro: separating `pccc+eq+sums+nno` without unique choice vs. extending `PTree` with ordinals/well-founded partial maps).
