---
slug: "havet-nisse-dmtcs21-ear-decomp-dichotomy"
status: reported
owner: scout-1
updated: "2027-01-01T20:01:10Z"
title: "Conjecture 17: NP-completeness dichotomy for finite A-EAR-DECOMPOSITION"
doi: "10.23638/DMTCS-21-4-3"
identifiers:
  - "doi:10.23638/DMTCS-21-4-3"
vor_url: "https://doi.org/10.23638/DMTCS-21-4-3"
vor_pdf_url: "https://dmtcs.episciences.org/en/articles/4544/download"
vor_pdf_sha256: "2776400aeb27c9ecdcbe01513535ffd916c4bd24a0120fd597a1f6a6957a7be6"
license: "CC BY 4.0 (PDF p. 1: ISSN 1365-8050 © 2019 by the author(s) Distributed under a Creative Commons Attribution 4.0 International License)"
published: "2019-09-02"
venue: "Discrete Mathematics and Theoretical Computer Science, Vol. 21:4, #3, pp. 1-19"
area: "Graph theory / algorithmic complexity / NP-completeness dichotomies / ear decompositions"
problem_type: "Explicit numbered complexity dichotomy conjecture"
signal: "HIGH_SIGNAL"
source: "Frédéric Havet and Nicolas Nisse, Constrained ear decompositions in graphs and digraphs, Discrete Mathematics and Theoretical Computer Science, Vol. 21:4, #3, pp. 1-19, 2019 (doi:10.23638/DMTCS-21-4-3)"
---

# Conjecture 17: Complexity Dichotomy for `A-EAR-DECOMPOSITION` (and `A-HANDLE-DECOMPOSITION`)

## Primary Source & Verbatim Statement (Compiled VoR PDF)

- **Paper:** Frédéric Havet and Nicolas Nisse, *"Constrained ear decompositions in graphs and digraphs"*, *Discrete Mathematics and Theoretical Computer Science, Vol. 21:4, #3, pp. 1-19* (published `2019-09-02`, `doi:10.23638/DMTCS-21-4-3`, age `7y`; canonical DOI `https://doi.org/10.23638/DMTCS-21-4-3` HTTP `200`; VoR PDF `https://dmtcs.episciences.org/en/articles/4544/download`, `19` pp., SHA-256 `2776400aeb27c9ecdcbe01513535ffd916c4bd24a0120fd597a1f6a6957a7be6`).
- **License (PDF p. 1):** CC BY 4.0 (PDF p. 1: ISSN 1365-8050 © 2019 by the author(s) Distributed under a Creative Commons Attribution 4.0 International License).
- **Location:** Section 6 (To go further), PDF p. 18 (p. 18).

Context: Havet and Nisse prove that deciding whether a graph has an ear decomposition with all ears of length at most $\ell$ is polynomial-time solvable, whereas forbidding any finite set $\mathcal{F}$ of positive lengths or restricting to lengths $0 \bmod k$ ($k \ge 2$) is NP-complete. They conjecture this characterizes all polynomial-time finite sets $A$ (Conjecture 17), and state the stronger directed analogue for arbitrary (possibly infinite) sets $A$ in Conjecture 18.

Verbatim excerpt (verified in compiled published VoR PDF text):

> Conjecture 17. Let A be a finite set of positive integers. A-EAR-DECOMPOSITION is NP-complete unless there is a positive integer h such that A = {1,...,h}.

## Gate 1 Novelty Receipt (`2027-01-01`, `0` OpenAlex `search=` credits)

- **Dedup (prior-record check):** No DOI, keyword, or arXiv-ID collisions found across prior screened records, results logs, watch claims, or external conjecture lists (`0` matching claims/reports).
- **Citation counts (`0` OA `search=` credits; free single-DOI lookup):** OpenCitations v2 `doi:10.23638/DMTCS-21-4-3` = `1`; OpenAlex `cited_by_count` = `4`.
- **Gate 2 follow-up leads:** Check Havet, Nisse, Sebő, Szigeti, Frank, and Bang-Jensen follow-ups (2019-2026) on constrained A-EAR-DECOMPOSITION and A-HANDLE-DECOMPOSITION complexity dichotomies.

## Initial Tractability Note

- **Signal:** `HIGH_SIGNAL` (`7y`, `Discrete Mathematics and Theoretical Computer Science, Vol. 21:4, #3, pp. 1-19`, `OCv2=1`, `OA=4`).
- **First-pass angle:** PRIME complexity target! Check whether any minimal non-interval finite set $A$ (such as $A = \{1, 3\}$, $A = \{1, 2, 4\}$, or $A = \{2, 3\}$) admits a clean polynomial-time algorithm or NP-completeness reduction from 3-SAT / Hamiltonian Path.

## Scope and Non-Claims

- **Refutation (`status: reported`):** `PROOF.md` (with `verify.py`, SHA-256 `ee2cb4ab064c3bd09105e740a8f4682900b44b0c692ee9f6245d8d3a7ce68c3a`, `9194` AST nodes, `RC=0` across `PYTHONHASHSEED=1,2,3`, `564/564` exact agreements) disproves both Conjecture 17 and Conjecture 18 under `P ≠ NP` via every fixed singleton $A = \{k\}$ ($k \ge 2$, headlining $k \ge 3$, especially $A = \{3\}$, which is nontrivial on all four graph/digraph classes; $A = \{2\}$ is trivial on simple graphs and nontrivial on loopless multigraphs and digraphs) using a confluent polynomial-time bare-path peeling algorithm ($O(n^k m (n+m))$ on simple graphs/digraphs, $O(m^k m (n+m))$ on loopless multigraphs/multidigraphs).
- **Remaining open scope:** The restricted variants with $1 \in A$, $|A| \ge 2$, and open-only ear decompositions remain open.
- Novelty and citation review completed `2027-01-01` with no prior resolution located; exact location verified as Section 6 (*To go further*), PDF p. 18.
- All quoted excerpts are checked directly against the compiled published VoR PDF (not uncompiled source files).
