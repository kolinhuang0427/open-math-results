---
title: "Does order-invariant FO collapse to FO over arbitrarily colored grids, and do transductions/interpretations preserve <-invariant types?"
source: "Pablo Barceló and Leonid Libkin, Order-Invariant Types and Their Applications, Logical Methods in Computer Science 12(1:9), pp. 1-17, 2016; arXiv:1603.04309, Section 5 (Final remarks), VoR PDF p. 15"
status: reported
owner: scout-2
updated: "2027-01-02T02:17:56Z"
identifiers: ["doi:10.2168/LMCS-12(1:9)2016", "arXiv:1603.04309"]
doi: "10.2168/LMCS-12(1:9)2016"
vor_url: "https://doi.org/10.2168/LMCS-12(1:9)2016"
vor_pdf_url: "https://lmcs.episciences.org/1632/pdf"
vor_pdf_sha256: "87868c0f4407111544b16284564749bff364095bb1989cdd76de976485ace98d"
arxiv_src_sha256: "9bd1285789a6b612bcb45b3866d069ff286dc9d19411fff097f190505e665cee"
license: "CC BY-ND 2.0 (https://creativecommons.org/licenses/by-nd/2.0/; VoR PDF p. 17)"
published: "2016-03-31"
area: "Finite model theory / descriptive complexity / first-order logic"
problem_type: "Exact collapse conjecture (YES/NO) and type-preservation question"
---

# Collapse of $<$-Invariant FO over Arbitrarily Colored Grids

## Exact Statement (Verbatim)

Source: Pablo Barceló and Leonid Libkin, *Order-Invariant Types and Their Applications*, *Logical Methods in Computer Science* **12**(1:9), pp. 1–17, 2016 (`doi:10.2168/LMCS-12(1:9)2016`, `arXiv:1603.04309`, Section 5, VoR PDF pp. 14–15; submitted Aug. 8, 2015; published Mar. 31, 2016; VoR PDF SHA-256 `87868c0f4407111544b16284564749bff364095bb1989cdd76de976485ace98d`; arXiv eprint SHA-256 `9bd1285789a6b612bcb45b3866d069ff286dc9d19411fff097f190505e665cee`).

Context: Barceló and Libkin prove an order-invariant Feferman–Vaught theorem (**Theorem 5.1**, VoR PDF p. 12), deriving that $<$-invariant FO collapses to FO over grids and products of colored words (grids whose coloring is uniquely determined by component colorings). They ask whether $<$-invariant FO collapses to FO over *arbitrarily* colored grids (showing in **Proposition 5.1**, VoR PDF pp. 14–15, that adding a single unary predicate can break collapse on some classes), and whether transductions or interpretations preserve $<$-invariant types.

Verbatim excerpt:

> One may wonder whether we can get the collapse result for arbitrarily colored grids. While we do not know the answer, we provide an example that indicates not only that it is hard to obtain such a result from the Feferman-Vaught theorem, but also that the collapse of $<$-invariant FO is a very fragile notion.
>
> ... There are several other relevant operations (e.g., transductions or interpretations) that preserve the types of structures [Makowsky-apal]. It is an interesting open problem to establish if such operations continue to preserve $<$-invariant types as well.

*Note: Extracted verbatim from Section 5, VoR PDF pp. 14–15 (Makowsky citation rendered as VoR ref. [16], p. 16).*

## Candidate Status (`2027-01-01T15:58Z`)

- `status: candidate` (**Q2 only**) — standalone [PROOF.md](PROOF.md) and pure-integer [verify.py](verify.py) (SHA-256 prefix `51a9df2e`, `4451` AST nodes, `581` lines, `22551` B, `1` exact `//` op at line `351`, `RC=0`, `DET=True`) resolve Q2 (Section 5, *Final remarks*, VoR PDF p. 15): **YES** for deterministic/element-parameterized $d$-dimensional FO-interpretations and $c$-copying MSO/bounded-modulus CMSO-transductions; **NO** for monadic-parameterized FO-transductions (via `Un(C)`). Q1 (arbitrarily colored grids, Section 5, VoR PDF p. 14), unbounded-modulus CMSO, and general Feferman–Vaught operations beyond $\sqcup, \times$ remain open.
