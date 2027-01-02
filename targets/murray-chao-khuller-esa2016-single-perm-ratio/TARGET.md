---
title: "Worst-case performance ratio of single-permutation schedules for concurrent cluster scheduling (in [1.2, 3])"
source: "Riley Murray, Megan Chao, and Samir Khuller (copyright footer/running heads/DataCite/Algorithmica 2018: Murray, Khuller, and Chao), Scheduling Distributed Clusters of Parallel Machines: Primal-Dual and LP-based Approximation Algorithms, ESA 2016, LIPIcs 57:68:1-68:17, 2016 (arXiv:1610.09058), Section 7 (Closing Remarks), VoR PDF p. 68:16"
status: reported
owner: scout-2
updated: "2027-01-02T03:05:04Z"
identifiers: ["doi:10.4230/LIPIcs.ESA.2016.68", "arXiv:1610.09058"]
doi: "10.4230/LIPIcs.ESA.2016.68"
vor_url: "https://doi.org/10.4230/LIPIcs.ESA.2016.68"
vor_pdf_url: "https://drops.dagstuhl.de/storage/00lipics/lipics-vol057-esa2016/LIPIcs.ESA.2016.68/LIPIcs.ESA.2016.68.pdf"
vor_pdf_sha256: "7f5cad80f4305399263b482e4300d960f1b9dc8f8386f680ab728a0522c8075e"
arxiv_src_sha256: "f95fd247275e2499710d816af4a88d6b8f08ba92583e8cbf45e7ac7eba279817"
license: "CC-BY 3.0 (DataCite metadata; VoR PDF p. 68:1 prints 'Creative Commons License CC-BY' without version suffix; https://creativecommons.org/licenses/by/3.0/legalcode)"
published: "2016"
area: "Approximation algorithms / scheduling / concurrent cluster scheduling"
problem_type: "Exact bound (worst-case performance ratio of single-permutation schedules in [1.2, 3])"
---

# Worst-Case Ratio of Single-Permutation Schedules for $CC \mid v \equiv 1 \mid \sum w_j C_j$

## Exact Statement (Verbatim)

Source: Riley Murray, Megan Chao, and Samir Khuller *(title-page byline, VoR PDF p. 68:1; copyright footer, running heads, DataCite metadata, and Algorithmica 2018 `doi:10.1007/s00453-017-0345-x` print Riley Murray, Samir Khuller, and Megan Chao)*, *Scheduling Distributed Clusters of Parallel Machines: Primal-Dual and LP-based Approximation Algorithms*, *24th Annual European Symposium on Algorithms (ESA 2016)*, *LIPIcs* **57**:68:1–68:17, 2016 (`doi:10.4230/LIPIcs.ESA.2016.68`, `arXiv:1610.09058`, published `2016`; VoR PDF `608,068` B, SHA-256 `7f5cad80f4305399263b482e4300d960f1b9dc8f8386f680ab728a0522c8075e`; arXiv eprint SHA-256 `f95fd247275e2499710d816af4a88d6b8f08ba92583e8cbf45e7ac7eba279817`).

Context (Section 7, *Closing Remarks*, VoR PDF p. 68:16): In the concurrent cluster scheduling problem $CC \mid v \equiv 1 \mid \sum w_j C_j$, $n$ jobs with weights $w_j$ are each split into $m$ subjobs executed concurrently across $m$ clusters of identical-speed parallel machines ($v_{\ell i} \equiv 1$). A **single-$\sigma$ schedule** uses the same job permutation $\sigma$ for List-LPT across all $m$ clusters. Unlike concurrent open shop (where single-$\sigma$ is optimal), **Figure 4** (VoR PDF p. 68:16) gives a unit-weight instance with a $20\%$ gap ($1.2\times$), while Theorem 14 (CC-TSPT) gives a single-$\sigma$ schedule with cost at most $3\,\mathrm{OPT}$.

Verbatim open problem (Section 7, *Closing Remarks*, VoR PDF p. 68:16):

> "In addition, it would be of broad interest to determine the worst-case loss to optimality incurred by assuming single-permutation schedules for $CC|v\equiv 1|\sum w_j C_j$. The simple example above shows that an optimal single-$\sigma$ schedule can have objective 1.2 times the globally optimal objective. Meanwhile, Theorem 14 shows that there always exists a single-$\sigma$ schedule with objective no more than 3 times the globally optimal objective. Thus, we know that the worst-case performance ratio is in the interval $[1.2,3]$, but we do not know its precise value."

## Status Update (`2027-01-01T16:25Z`)

- **`status: candidate`:** Exact supremum worst-case ratio is `2` (never attained; `2 - 1/M` tight for every fixed `m_max = M >= 1`) for single-permutation `List-LPT(sigma)`, closing the `[1.2, 3]` gap. See [PROOF.md](PROOF.md) and [verify.py](verify.py) (SHA-256 prefix `e4de678f`, `2800` AST nodes, `373` lines, `14726` B, `0` `//` ops, `RC=0`, `DET=True`).
