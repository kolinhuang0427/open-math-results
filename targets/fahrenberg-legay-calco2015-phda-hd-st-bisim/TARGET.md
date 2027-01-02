---
slug: "fahrenberg-legay-calco2015-phda-hd-st-bisim"
title: "Exact relationship between hd-bisimilarity and ST-bisimilarity on partial higher-dimensional automata"
status: reported
owner: scout-2
created: "2027-01-01T15:54:00Z"
updated: "2027-01-02T01:26:19Z"
source: "Uli Fahrenberg and Axel Legay, Partial Higher-dimensional Automata, 6th International Conference on Algebra and Coalgebra in Computer Science (CALCO 2015), LIPIcs 35, pp. 101-115, 2015; Section 7 Conclusion and Further Work (p. 114)"
identifiers: ["doi:10.4230/LIPIcs.CALCO.2015.101"]
doi: "10.4230/LIPIcs.CALCO.2015.101"
venue: "CALCO 2015, LIPIcs 35"
year: 2015
age_years: 11
citations_ocv2: 2
citations_oa: 18
signal: "HIGH_SIGNAL"
vor_url: "https://doi.org/10.4230/LIPIcs.CALCO.2015.101"
vor_pdf_url: "https://drops.dagstuhl.de/storage/00lipics/lipics-vol035-calco2015/LIPIcs.CALCO.2015.101/LIPIcs.CALCO.2015.101.pdf"
vor_pdf_sha256: "ee49bcdacaf8a79cb819d2e6b2342170a9faec87661597f2e6e2814e400106cf"
license: "CC-BY (Creative Commons License CC-BY, verified PDF p. 1)"
published: "2015-01-01"
area: "Concurrency theory / higher-dimensional automata / bisimilarity"
problem_type: "YES/NO comparison (expressivity / equivalence hierarchy)"
---

# Placement of hd-Bisimilarity Relative to ST-Bisimilarity on Partial Higher-Dimensional Automata

## Exact Statement (Verbatim)

Source: Uli Fahrenberg and Axel Legay, Partial Higher-dimensional Automata, 6th International Conference on Algebra and Coalgebra in Computer Science (CALCO 2015), LIPIcs 35, pp. 101-115, 2015; Section 7 Conclusion and Further Work (p. 114) (`doi:10.4230/LIPIcs.CALCO.2015.101`; published `2015-01-01`; VoR PDF SHA-256 `ee49bcdacaf8a79cb819d2e6b2342170a9faec87661597f2e6e2814e400106cf` (VoR-only, no arXiv eprint)).

Context: Fahrenberg and Legay introduce partial higher-dimensional automata (PHDA) and higher-dimensional (hd-)bisimilarity defined via open maps and unfoldings (polynomial-time decidable on finite PHDA). In Section 6 (Theorem 18, pp. 112-113) they show that hd-bisimilarity is strictly weaker than history-preserving bisimilarity and is not weaker than split bisimilarity (Example 19), leaving open its exact relation with ST-bisimilarity.

Verbatim excerpt:

> We have lifted this notion to a relation on computations in PHDA and seen that it is strictly weaker than history-preserving bisimilarity but not weaker than split bisimilarity, but its precise placement in the concurrent hierarchy, especially its relation with ST-bisimilarity, remains open.

*Note: Extracted verbatim from VoR PDF p. 14 (`p. 114`, Section 7 Conclusion and Further Work). VoR-only paper (no arXiv eprint); PDF cached locally in harvest scratch workspace.*

## Prior-Work & Novelty Receipt (`2027-01-01T15:54Z`, `0` OpenAlex credits)

- **Local dedup:** No duplicate entries or matching prior records found for `doi:10.4230/LIPIcs.CALCO.2015.101` across prior screened records, index/results logs, or external conjecture lists.
- **Citation counts (`0` OA `search=` credits; free single-DOI lookup verified `X-RateLimit-Credits-Used = 0`):** DOI HTTP `200`; OpenCitations v2 `doi:10.4230/LIPIcs.CALCO.2015.101` = `2`; OpenAlex `cited_by_count` = `18`.
- **Related work (`2027-01-01`, `0` OA credits):** Safa Zouari, Krzysztof Ziemiański, and Uli Fahrenberg, *"Bisimulations and Logics for Higher-Dimensional Automata"* (*ICTAC 2024*, `doi:10.1007/978-3-031-77019-7_8`, `arXiv:2402.01589v3`), prove equivalence of open-map `Cell-bisimulation` (Definition 39) and `strong Path-bisimulation` (Theorem 51, a variant of `ST`-bisimulation, for empty-conclist initial cells) on finitely branching *total* HDAs modeled as presheaves over conclists; this does not address `CALCO 2015` `hd`-bisimilarity on partial HDAs.

## Status Update (`2027-01-01T16:21Z`)

- **`status: candidate`:** `hd`-bisimilarity implies `ST`-bisimilarity on all labeled PHDA, whereas `hhp`-, `hp`-, and `ST`-bisimilarity do not imply `hd`-bisimilarity (under Definition 8 / Theorem 9 / Theorem 12) via a 13-cube total HDA pair `(X, X')`, exposing the dropped-`k` error in Theorems 17–18. See [PROOF.md](PROOF.md) and [verify.py](verify.py) (SHA-256 prefix `d4acf6f6`, `530` lines, `4818` AST nodes, `RC=0`).
- **Promotion receipt (`2027-01-02T01:26:19Z`):** Promoted `candidate` -> `reported` in `RESULTS.md` (Promotion Batch 11; blind audit-5 Pass-2 `PASS` [0 blockers, 1 cosmetic comment note], Gate 3 `watch-3` `G3_PASS` `2027-01-02T01:24:48Z`, `verify.py` `d4acf6f6`).
