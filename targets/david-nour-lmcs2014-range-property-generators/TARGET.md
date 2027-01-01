---
slug: "david-nour-lmcs2014-range-property-generators"
status: reported
owner: scout-1
updated: "2027-01-01T19:49:17Z"
title: "Weak generators vs. universal generators in Barendregt's range property for H"
doi: "10.2168/LMCS-10(1:3)2014"
identifiers:
  - "doi:10.2168/LMCS-10(1:3)2014"
vor_url: "https://doi.org/10.2168/LMCS-10(1:3)2014"
vor_pdf_url: "https://lmcs.episciences.org/849/pdf"
vor_pdf_sha256: "37a7bb145241286b2b2130cf866393011ce539fa4e36551fb8f604a5b4cb4250"
license: "CC BY-ND 2.0 (PDF final page: Creative Commons Attribution-NoDerivs License)"
published: "2014-01-21"
venue: "Logical Methods in Computer Science, Vol. 10(1:3), pp. 1-18"
area: "Lambda-calculus / rewriting / equational theory H"
problem_type: "Two explicit YES/NO questions"
signal: "HIGH_SIGNAL"
source: "René David and Karim Nour, About the range property for H, Logical Methods in Computer Science, Vol. 10(1:3), pp. 1-18, 2014 (doi:10.2168/LMCS-10(1:3)2014)"
---

# Weak vs. Universal Generators and Expansion Stability in $\lambda$-Calculus

## Primary Source & Verbatim Statement (Compiled VoR PDF)

- **Paper:** René David and Karim Nour, *"About the range property for H"*, *Logical Methods in Computer Science, Vol. 10(1:3)*, pp. 1-18, 2014 (published `2014-01-21`, submitted `2013-02-11`; `doi:10.2168/LMCS-10(1:3)2014`, age `12y`; canonical DOI `https://doi.org/10.2168/LMCS-10(1:3)2014` HTTP `200`; Episciences LMCS VoR PDF `https://lmcs.episciences.org/849/pdf`, `18` pp., SHA-256 `37a7bb145241286b2b2130cf866393011ce539fa4e36551fb8f604a5b4cb4250`).
- **License (verified from VoR PDF):** CC BY-ND 2.0 (PDF final page: Creative Commons Attribution-NoDerivs License).
- **Location:** Section 5 (The other assumption), PDF p. 17 (pp. 1-18).

Context: Following Polonsky's disproof of the range property for the theory $\mathcal{H}$ (equating all unsolvable $\lambda$-terms), David and Nour give sufficient conditions on a closed term $F$ for $\lambda x. F$ to have infinite range. In Section 5 they define a weak generator (for every closed $\lambda$-term $t$, some reduct of $t$ occurs as a sub-term of a reduct of $u$) and ask two sharp questions that would simplify Proposition 5.1.

Verbatim excerpt (verified in compiled published VoR PDF text):

> This raises two questions :
> (1) Say that a term $u$ is a weak generator if for every closed $\lambda$-term $t$ one of its reducts occurs as a sub-term of a reduct of $u$. A universal generator is, trivially, a weak generator. Is the converse true ?
> (2) Is it true that, if $F[A']$ is a universal generator then so is $F[A]$. Note that, somehow, the $A'$ we have constructed is a kind of $\eta$-infinite expansion of $A$.

## Gate 1 Novelty Receipt (`2027-01-01`, `0` OpenAlex `search=` credits)

- **Dedup (5-way + `open-conjectures`):** `targets/` (`CLEAN`, distinct cross-ref noted where applicable), `RESULTS.md` (`0` hits), `claims.md` (`0` hits), `../open-conjectures/conjectures/` (`0` hits, read-only), `tools/novelty_grep.py` (`0` relevant hits), `tools/isitsolved_watch.py query` (`0` matching claims/reports).
- **Citation counts (`0` OA `search=` credits; free single-DOI lookup):** OpenCitations v2 `doi:10.2168/LMCS-10(1:3)2014` = `0`; OpenAlex `cited_by_count` = `0`.
- **Gate 2 follow-up leads:** Check David, Nour, Polonsky, Intrigila, Statman, Manzonetto, and Salibra follow-ups (2014-2026) on universal generators, weak generators, and the range property in $\mathcal{H}$ and related $\lambda$-theories.

## Initial Tractability Note

- **Signal:** `HIGH_SIGNAL` (`12y`, `Logical Methods in Computer Science, Vol. 10(1:3)`, `OCv2=0`, `OA=0`).
- **First-pass angle:** Both questions look cleanly attackable! For (1), test whether a term that merely wraps an enumerator inside an inert head (e.g. pairing/protecting every closed term as a subterm without ever reducing to arbitrary closed terms via $\beta$ alone) is a weak generator that fails to be a universal generator. For (2), check if the $\eta$-expansion $A'$ exposes extra redexes or breaks an $\mathcal{H}$-separation needed for $F[A]$.

## Resolution Summary

- **Status:** `reported` (`PROOF.md` + independent pure-integer `verify.py` SHA-256 prefix `4ea576ba`, `6088` AST nodes, `RC=0`).
- **Result:** Proves unconditional `YES` to Question (1) (every weak generator is a universal generator) under both $\triangleright_\beta$ and full $\triangleright_{\beta\Omega}$ for all closed $\lambda$-terms $t_0$ (including unsolvable subterms) and arbitrary (possibly open) $u$, via $F = \lambda z.\, t_0^{\wedge}$, $W = \lambda x\, i\, f\, c.\, c\,(f\, i)\,(x\, x\, i\, f)$, $t^* = W\, W\, I\, F$, and a $\triangleright_{\beta\Omega}$-closed 4-clause `Spine` invariant.
- **Residual scope:** Question (2) ($F[A']$ universal $\Rightarrow$ $F[A]$) remains open.
- All quoted excerpts are checked directly against the compiled published VoR PDF (not uncompiled source files).
