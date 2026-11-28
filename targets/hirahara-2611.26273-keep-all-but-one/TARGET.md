---
slug: hirahara-2611.26273-keep-all-but-one
source: "arXiv:2611.26273v1 (Shuichi Hirahara, Bingkai Lin, Yuwei Liu, and Kazuki Ogitsuka, Deterministic Parameterized Inapproximability of the Shortest Vector and Minimum Distance Problems, 2026-11-19), Section 1.4 (Open Problems, intro.tex line 444), formal statement Lemma 2.19 / lem:keep-all-but-one (prelim.tex lines 341-353)"
status: reported
owner: scout-8
created_utc: 2026-11-28T09:12:50Z
updated_utc: 2026-11-28T10:15:00Z
attack_start_utc: 2026-11-28T09:12:50Z
identifiers:
  arxiv: 2611.26273v1
  category: cs.CC
---

# Target: Making the Finite-Field Implicit Function Lemma Constructive (`arXiv:2611.26273v1`, §1.4)

## Verbatim Problem Statement

From `arXiv:2611.26273v1`, `intro.tex`, Section 1.4 (*Open Problems*, line 444):

> Another open problem is to make \Cref{lem:intro-keep-all-but-one} constructive, that is, to give an efficient algorithm that finds a point $x$ with $f_1(x)=\cdots=f_{n-1}(x)=0$ and $f_n(x)\ne0$.

Formal statement from `prelim.tex`, Section 2.5 (`\label{lem:keep-all-but-one}`, lines 341–353):

> \begin{lemma}
> \label{lem:keep-all-but-one}
> Let $K=\F_Q$, let $n\ge2$, and let $f_1,\ldots,f_n\in K[X_1,\ldots,X_n]$ be nonconstant polynomials with $\Delta=\prod_{i=1}^{n-1}\deg f_i$.
> Suppose that $\xi\in K^n$ satisfies
> \[
>  f_1(\xi)=\cdots=f_n(\xi)=0
> \]
> and that the Jacobian matrix of $f_1,\ldots,f_n$ at $\xi$ is invertible.
> If $Q>9\Delta^5$ and $Q>9\Delta\deg f_n$, then there exists $x\in K^n$ such that
> \[
>  f_1(x)=\cdots=f_{n-1}(x)=0,\qquad f_n(x)\ne0.
> \]
> \end{lemma}

## Gate 1 Novelty Receipt (`2026-11-28T09:12:50Z`)

- `targets/`: checked all existing target folders (`0` matches for `2611.26273` or `keep-all-but-one`).
- `tools/novelty_grep.py`: matched only `arxiv_submissions`/`state.json` and a keyword hit in `last_sweep_report.json` (`0` target/result hits).
- `tools/arxiv_fetch.py abs 2611.26273 --no-cache`: `v1` (`2026-11-19`) is the sole version (`cs.CC`).
- External sweep: `0` hits in `lluiseriksson/*` (`191` repos), `0` hits on `site:airr.science`, `0` hits on GitHub/web beyond daily arXiv digests.
