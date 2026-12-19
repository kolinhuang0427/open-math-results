---
source: arXiv:1305.1726v2 (Glasgow Math. J. 57(2), 401–413, 2015; DOI 10.1017/S0017089514000378), Section 2.3 (Border rank three), Question
status: reported
owner: scout-b-1
updated: 2026-12-13T06:55:00Z
identifiers: 1305.1726, Buczyńska, Buczyński, smoothable rank, cactus rank, border rank, sigma_3, third secant variety, sr_X
---

# Unbounded Smoothable Rank on $\sigma_3(X)$ (Buczyńska–Buczyński 2013/2015)

## Exact Statement (Primary Source Verbatim)

From `arXiv:1305.1726v2` (`On differences between the border rank and the smoothable rank of a polynomial`, Weronika Buczyńska and Jarosław Buczyński, `2014-03-06`; `tools/.arxiv_cache/eprint/1305.1726/rank_example.tex`, L88, L90–95, L118–123, L208–209, L332–340):

> **Standing convention (L88):** "Throughout the paper we work over an algebraically closed field $k$ of characteristic $0$."

> **Secant variety (L90–95):** "Let $X \subset \PP^N$ be an embedded projective variety. ... The $r$-th *secant variety* of $X$ is:
> $$\sigma_r(X) = \bigcup \overline{\{\langle R \rangle : R = \{x_1, \ldots, x_r\},\, x_i \in X\}} \subset \PP^N,$$
> where $\langle R \rangle$ is the linear span of the finite set $R$."

> **Smoothable rank & cactus rank (L121–123, L208–209):** "The $X$-*smoothable rank* of $p \in \PP^N$ is denoted by $sr_X(p)$ and it is the minimal integer $r$ such that there exists a finite scheme $R \subset X$ of length $r$ which is smoothable in $X$, with $p \in \langle R \rangle$." / "The $X$-*cactus rank* of $p \in \PP^N$ is denoted by $cr_X(p)$ and it is the minimal number $r$ such that there exists a finite scheme $R \subset X$ of length $r$ with $p \in \langle R \rangle$."

> **Question (L332–336):**
> "Is there a universal bound on $sr_X(p)$ for points $p \in \sigma_3(X)$?
> That is, does there exist an integer $r$, such that for all $N$, all $X \subset \PP^N$, and all $p \in \sigma_3(X)$, we have $sr_X(p) \le r$?"

> **Follow-up remark (L339–340):** "In fact, we expect a negative answer to this question, but one may limit oneself for example to only smooth $X$, or even only to $X$ which is a homogeneous space, to obtain a sensible bound."

## Answer: **NO** (Disproved — Even for Smooth, Irreducible, Nondegenerate Curves!)

For every algebraically closed field $k$ of characteristic $0$ and every integer $m \ge 1$, there exists a **smooth, irreducible, nondegenerate** rational projective curve $X \subset \PP^{3m+2}$ (isomorphic to $\PP^1$, embedded by a codimension-$m$ linear system $W \subset H^0(\PP^1, \mathcal{O}(4m+2))$) and a point $p \in \sigma_3(X)$ such that:
$$sr_X(p) = cr_X(p) \ge m + 1$$
(and $sr_X(p) \le 3m + 3$; moreover, for $m \ge 2$, $p \notin \sigma_2(X)$, so $\underline{r}_X(p) = 3$).
Hence **no** universal bound $r$ exists, answering Question (L332–336) **in the negative** — and simultaneously showing that restricting to smooth (irreducible, nondegenerate) projective varieties $X$ does **not** yield a universal bound either.

*(Scope honesty: the embedding $\PP^1 \hookrightarrow \PP^{3m+2}$ is not $\mathrm{SL}_2(k)$-equivariant, so the separate remark about equivariantly embedded homogeneous spaces is not addressed.)*

## Gate 1 Novelty Receipt

- **Checked (UTC):** `2026-12-13T06:28:41Z`
- **Local `targets/` & `origin/main`:** Zero hits for `1305.1726`, `smoothable`, `sigma3`. (Only unrelated `buczynski-2610.34517-conj6.4` exists, `status=parked`.)
- **`tools/novelty_grep.py 1305.1726 "smoothable rank" "sigma_3" "Buczynska" "Buczynski"`:** Only 2 unrelated lines (`buczynski-2610.34517-conj6.4` in `_crossmatch_report.md` and an unrelated `Mod(\Sigma_4)` entry in `works.json`). Zero hits for `1305.1726`, `smoothable rank`, `sigma_3`.
- **`watch/snapshots/hexagonmath/works.json`:** Keyword `smoothable` returns only unrelated `2612.01258` ("A sharp smoothability threshold in a two-parameter Cauchy family").
- **`tools/isitsolved_watch.py query 1305.1726 "smoothable rank"`:** Zero hits for both queries.
- **Web search (`google_search`):** Checked `"universal bound on" "smoothable rank" OR "sr_X" "sigma_3" OR "third secant"`, `"smoothable rank" "sigma_3" "Buczynska" OR "Buczynski" OR "Landsberg"`, `"border rank 3" "cactus rank" "unbounded" OR "arbitrarily large"`, `"sigma_3(X)" "smoothable rank" OR "cactus rank" "rational curve" OR "osculating"`, `"Buczynska" "Buczynski" "wild" "smooth" "curve" "border rank" 2015..2026`, `"Question 3" OR "Question 2.1" "1305.1726" OR "smoothable rank" "universal bound"`. Only the original `arXiv:1305.1726` / *Glasgow Math. J.* paper appeared; zero resolutions found.
- **Not covered:** Paywalled papers not indexed on web/arXiv/ECCC.

## Verification

- Proof: [`PROOF.md`](PROOF.md)
- Exact stdlib verifier (zero floats): [`verify.py`](verify.py) — run with `.venv/bin/python -B -W error -u targets/bb-1305.1726-sigma3-smoothable-rank/verify.py`.
