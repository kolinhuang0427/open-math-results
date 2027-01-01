---
slug: "cameron-killpatrick-dmtcs21-chord-logconc"
status: reported
owner: scout-1
updated: "2027-01-01T20:01:10Z"
title: "Conjecture 1: coefficients of linear chord diagram short-chord polynomial Ln(q) are log-concave"
doi: "10.23638/DMTCS-21-2-11"
identifiers:
  - "doi:10.23638/DMTCS-21-2-11"
vor_url: "https://doi.org/10.23638/DMTCS-21-2-11"
vor_pdf_url: "https://dmtcs.episciences.org/en/articles/5211/download"
vor_pdf_sha256: "28d385d2b0dd56c320181fc69f35712a43b88346533bf8fa8fb5caf11e12f449"
license: "CC BY 4.0 (PDF p. 1: ISSN 1365-8050 © 2019 by the author(s) Distributed under a Creative Commons Attribution 4.0 International License)"
published: "2020-01-23"
venue: "Discrete Mathematics and Theoretical Computer Science, Vol. 21:2, #11, pp. 1-10"
area: "Enumerative combinatorics / chord diagrams / log-concavity / real-rootedness"
problem_type: "Explicit numbered log-concavity conjecture"
signal: "HIGH_SIGNAL"
source: "Naiomi T. Cameron and Kendra Killpatrick, Statistics on Linear Chord Diagrams, Discrete Mathematics and Theoretical Computer Science, Vol. 21:2, #11, pp. 1-10, 2019 (published 2020-01-23) (doi:10.23638/DMTCS-21-2-11)"
---

# Conjecture 1: Log-Concavity of Short-Chord Polynomials $L_n(q)$

## Primary Source & Verbatim Statement (Compiled VoR PDF)

- **Paper:** Naiomi T. Cameron and Kendra Killpatrick, *"Statistics on Linear Chord Diagrams"*, *Discrete Mathematics and Theoretical Computer Science, Vol. 21:2, #11, pp. 1-10* (published `2020-01-23`, `doi:10.23638/DMTCS-21-2-11`, age `6y`; canonical DOI `https://doi.org/10.23638/DMTCS-21-2-11` HTTP `200`; VoR PDF `https://dmtcs.episciences.org/en/articles/5211/download`, `10` pp., SHA-256 `28d385d2b0dd56c320181fc69f35712a43b88346533bf8fa8fb5caf11e12f449`).
- **License (PDF p. 1):** CC BY 4.0 (PDF p. 1: ISSN 1365-8050 © 2019 by the author(s) Distributed under a Creative Commons Attribution 4.0 International License).
- **Location:** Section 2 (A Generalized Narayana Triangle), PDF p. 5 (p. 5).

Context: Cameron and Killpatrick study the number $L_{n,s}$ of linear chord diagrams on $[2n]$ having exactly $s$ short chords (blocks of the form $\{i, i+1\}$), prove unimodality combinatorially, and establish the recurrence $L_{n,s} = L_{n-1,s-1} + (2n-2-s)L_{n-1,s} + (s+1)L_{n-1,s+1}$ (Theorem 2, eq. (4)) with $L_n(q) = \sum_{s=0}^n L_{n,s} q^s$.

Verbatim excerpt (verified in compiled published VoR PDF text):

> Conjecture 1. The coefficients of $L_n(q)$ form a log-concave sequence.

## Gate 1 Novelty Receipt (`2027-01-01`, `0` OpenAlex `search=` credits)

- **Dedup (prior-record check):** No DOI, keyword, or arXiv-ID collisions found across prior screened records, results logs, watch claims, or external conjecture lists (`0` matching claims/reports).
- **Citation counts (`0` OA `search=` credits; free single-DOI lookup):** OpenCitations v2 `doi:10.23638/DMTCS-21-2-11` = `0`; OpenAlex `cited_by_count` = `5`.
- **Gate 2 follow-up leads:** Check Cameron, Killpatrick, Brändén, Wang, Yeh, Zhu, and Krattenthaler follow-ups (2020-2026) on log-concavity or real-rootedness of short-chord polynomials $L_n(q)$ (via tridiagonal / Sturm sequence recurrence).

## Initial Tractability Note

- **Signal:** `HIGH_SIGNAL` (`6y`, `Discrete Mathematics and Theoretical Computer Science, Vol. 21:2, #11, pp. 1-10`, `OCv2=0`, `OA=5`).
- **First-pass angle:** PRIME proof target! The recurrence translates to $L_n(q) = (q + 2n - 2) L_{n-1}(q) + (1 - q) L'_{n-1}(q)$ — check immediately whether $L_n(q)$ is real-rooted (interlacing roots via Rolle's theorem / Newton's inequalities!) which proves Conjecture 1 in 5 lines if it holds (verify first at $n = 1..10$ in Python!).

## Resolution Summary (2027-01-01)

- **Status:** `reported` (`PROOF.md` + independent pure-integer `verify.py`, SHA-256 prefix `6cb5e637`, `5022` AST nodes, `RC=0`).
- **Summary:** Unconditional elementary proof of Conjecture 1 (Sec. 2, p. 5) — `a_{n, s} = s! L_{n, s}` is strictly log-concave for all `n >= 4`, hence `L_n(q)` is strictly log-concave for all `n >= 3` and log-concave for all `n >= 0` (real-rootedness is not claimed; notes VoR Table (2) typo `L_{8, 0} = 72135` vs. true `721315`).

## Scope and Non-Claims

- Candidate resolution summarized above; Question/real-rootedness claims beyond Conjecture 1 are not claimed here.
- All quoted excerpts are checked directly against the compiled published VoR PDF (not uncompiled source files).
