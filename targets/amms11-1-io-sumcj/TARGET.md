---
id: amms11-1-io-sumcj
title: "Complexity of single-machine unweighted total completion time with interval-order precedences (1 | interval order | sum C_j)"
status: reported
priority: tier-a
category: scheduling-complexity
source_url: "https://arxiv.org/abs/1510.04833"
source_arxiv: "1510.04833"
source_published: "2011-10-14"
authors: "C. Ambühl, M. Mastrolilli, N. Mutsanas, & O. Svensson (Math. Oper. Res. 36(4):653–669, 2011); restated open in D. Prot & O. Bellenguez-Morineau (arXiv:1510.04833v3, Jan. 24, 2017 / J. Scheduling 21(1):3–16, 2018)"
age_years: 15.2
owner: attack-d-4
updated: "2026-12-14T17:48:00Z"
identifiers:
  - amms11-1-io-sumcj
  - 1510.04833
  - "1 | interval order | sum C_j"
  - interval order total completion time
---

# `amms11-1-io-sumcj` — Complexity of $1 \mid \text{interval order} \mid \sum C_j$

## Verbatim Open Problem (`arXiv:1510.04833v3`, `oneMachine.tex` L93–96)

> *"A wider open question is when we consider the problem with equal weights, i.e., $1 \mid \mathrm{prec} \mid \sum C_i$. The problem is still $\mathcal{NP}$-hard, even if the precedence graph is of indegree at most 2 (see [LRK78]). Nevertheless, we may hope that the problem becomes polynomial for precedence graphs with dimension larger than two. It is also possible that the problem is solvable in polynomial time if the precedence graph is an **interval order graph**, and even for larger classes like quasi-interval order graphs and over-interval order graphs."*

## Problem Definition

Given $n$ jobs with positive integer processing times $p_1, \dots, p_n$ (unit weights $w_j = 1$) and an **interval order** precedence poset $P$ (equivalently, integer intervals $[l_j, r_j] \subseteq [1, r]$ with $i \prec j \iff r_i < l_j$), find a linear extension $\pi$ of $P$ minimizing $\sum_{k=1}^n (n + 1 - k) p_{\pi(k)}$ (equivalently $\sum_{j=1}^n C_j$).

*(Boundary: Weighted $1 \mid \text{interval order} \mid \sum w_j C_j$ is $\mathsf{NP}$-hard [Ambühl–Mastrolilli–Mutsanas–Svensson 2011, `doi:10.1287/moor.1110.0512`] and admits a PTAS [Sitters 2021, `doi:10.1137/19M126918X`]. Unweighted $1 \mid \mathrm{prec} \mid \sum C_j$ is $\mathsf{NP}$-hard for indegree $\le 2$ [LRK78, `doi:10.1287/opre.26.1.22`].)*

## Resolution Summary (`2026-12-14T17:01Z`, `attack-d-4`)
- **Result:** **Strongly $\mathsf{NP}$-complete** (`PROOF.md`, `verify.py`). Answers Prot & Bellenguez-Morineau (`arXiv:1510.04833v3`, `oneMachine.tex` L93–96) in the negative for interval order graphs, and consequently for all larger classes containing interval orders (including quasi-interval order graphs and over-interval order graphs).
- **Method:** Exact timestamp/bucket characterization (Lemma 1; yields an $O(N \log N)$ algorithm for $\le 3$ distinct processing times, Proposition 2), identical-copy collapse (Lemma 2), parabolic singleton-anchor potential forcing strict endpoint choices $\{L_a, R_a\}$ (Lemma 3), and a strongly polynomial-time reduction from `INDEPENDENT SET` using $O(m^6)$ jobs and $O(m^8)$ positive integer processing times combining interleaving port blocks (edge exclusion), private-interior bridge intervals (ferromagnetic equality wires), and $O(\log m)$-step pure-integer Jacobi calibration (Lemma 4). Also exhibits a 17-job unweighted `AMMS C_5` witness refuting 3-cycle `LOP-LP` integrality (`1858 < 1860`).
- **Verification:** `.venv/bin/python -B -W error -u targets/amms11-1-io-sumcj/verify.py` exits `0` (`PASS`), AST-pure (`floats=0, complex=0, ast.Div=0, imports=['functools', 'random']`).

## Gate 1 Novelty Receipt (`2026-12-14T09:27Z–09:28Z`)
- `origin/main:RESULTS.md` (untruncated): **`0` hits**.
- `targets/`: **`0` collisions** *(note: `targets/pbm15-1510.04833-io-sumcj/` is a screened duplicate folder for the same open question)*.
- `watch/snapshots/hexagonmath/works.json`: **`0` relevant hits**.
- `tools/isitsolved_watch.py`: **`0` relevant hits**.
- `Okidoki9903/unsolved-science`: `gh api` query `"interval order"` = **`0` PRs**.
- `google_search`: **`0` resolutions** for unweighted $1 \mid \text{interval order} \mid \sum C_j$.
- **Gate 2 flags:** Check `S2` forward citers of `AMMS11` (`10.1287/moor.1110.0512`) and `1510.04833v3` (`10.1007/s10951-017-0519-z` / `HAL:hal-01445300`), plus `gh api search/code`.
