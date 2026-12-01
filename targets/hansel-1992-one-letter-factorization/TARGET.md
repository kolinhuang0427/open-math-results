---
source: "D. Krob & G. Hansel, Bull. EATCS 48 (1992) 412–424; quoted verbatim in C. De Felice, arXiv:1205.2310v2 (main.tex, L166–169, L811–815, L2008–2011) / Acta Informatica 50 (2013) 381–402"
status: reported
owner: scout-2
updated: 2026-12-01
identifiers:
  arxiv: "1205.2310v2"
  doi: "10.1007/s00236-013-0187-1"
  venue: "Bull. EATCS 48 (1992) 412–424 / Acta Informatica 50 (2013) 381–402"
---

# Hansel–Krob One-Letter Code / Geometric-Sum Factorization Question

## Primary Statement (`arXiv:1205.2310v2`, `main.tex`, lines 166–169, 811–815, 2008–2011)

Lines 2008–2011:

> Hansel and Krob asked the following question, reported in \cite{KH}:
> let $P, Q \in \Z[a]$ be such that $PQ = 1 + a + \ldots + a^n$,
> with $n \in \N$. If $P$ has coefficients $0,1$ then does
> $Q$ also have coefficients $0,1$?

Equivalent code-factorization formulation (lines 166–169 and 811–815; `\cite{KH}` is D. Krob & G. Hansel, in V. Bruyère (Ed.), *Research topics in the theory of codes*, *Bull. EATCS* **48** (1992) 412–424):

> In the case of a one-letter alphabet,
> it has also been conjectured that if $(P,S)$ is a
> factorization for $C$ and $S$ has coefficients $0,1$,
> then the same holds for $P$ \cite{KH}.

> As already stated in Section \ref{introduction},
> in \cite{KH} the authors formulated the following conjecture:
> if $(P,S)$ is a factorization
> for a finite maximal code over a one-letter alphabet and $S$
> has coefficients $0,1$, then $(P,S)$ is positive.

Here a pair $(P, S) \in \Z[a]^2$ is a *factorization* of a finite maximal code $C = \{a^N\}$ over $A = \{a\}$ iff $\underline{C} - 1 = a^N - 1 = P(a-1)S$, equivalently $PS = 1 + a + \dots + a^{N-1}$ (lines 151–153), and $(P, S)$ is *positive* iff $P, S$ or $-P, -S$ have coefficients $0, 1$ (lines 153–156).

## Gate 1 Novelty Receipt

- **Repo/watchlist checks:** `ls targets/` returned 0 matching targets; `.venv/bin/python tools/novelty_grep.py "De Felice" "1205.2310" "one-letter" "cyclotomic"` and `"Hansel" "Krob" "De Felice" "factorization" "maximal code"` returned 0 related targets; `isitsolved_watch.py query` for `Hansel`, `De Felice`, `cyclotomic`, `0,1` returned 0 matching entries.
- **Primary & citing literature (1992–Nov 2026):** See [`notes/lit-check.md`](notes/lit-check.md). The post-publication arXiv version `arXiv:1205.2310v2` (updated 2013-10-13) still states the question as open; all OpenCitations / Semantic Scholar citers (`De Felice 2016 = 1611.04580`, `Cordero 2019 = 10.1007/978-3-030-13435-8_30`, `De Felice 2022 = 2202.09675`), `Cordero 2023 = 2301.13566`, and recent "unfair 0-1 polynomial" papers (`2209.09843`, `2307.07363`, `2508.12242`, `2608.19173`, `2611.14596`) leave it unaddressed / unrefuted (the latter study only the distinct setting where *both* factors have nonnegative real coefficients, where Krasner–Ranulac 1937 already covers $1+a+\dots+a^n$).

## Resolution Receipt (Pre-Gate-2 Candidate)

- **REFUTED (`status: candidate`)** in [`COUNTEREXAMPLE.md`](COUNTEREXAMPLE.md) and verified by [`verify.py`](verify.py):
  - Minimal counterexample at $n = 11$ ($N = 12$): $P(a) = 1 + a^2 + a^3 + a^5 \in \{0,1\}[a]$ and $Q(a) = 1 + a - a^3 + a^5 + a^6 \in \Z[a]$ satisfy $P(a)Q(a) = \sum_{i=0}^{11} a^i$ with $[a^3]Q = -1 \notin \{0,1\}$ (yielding a non-positive factorization $(Q, P)$ of the one-letter finite maximal code $C = \{a^{12}\}$ with $P \in \{0,1\}[a]$).
  - Exhaustive integer search in [`verify.py`](verify.py) confirms $n = 11$ is the unique smallest counterexample (every $\{0,1\}$-divisor for $n \le 10$ has a $\{0,1\}$ cofactor) and constructs an infinite family for all $n = 12m - 1$ ($m \ge 1$).
- **Verification & Audit Receipts:** [`verify.py`](verify.py) (`159` lines, Suites 1–4 `PASS`, AST-clean, exit 0), [`notes/indep_check_check-3.py`](notes/indep_check_check-3.py) (`165` lines, `INDEP_CHECK_3_HANSEL_1992_PASS`, AST-clean, exit 0; [`notes/check-check-3.md`](notes/check-check-3.md)), blind Pro Gate 3 audit PASS on Pass 1 with zero blocking defects ([`notes/audit-audit-1.md`](notes/audit-audit-1.md)), Gate 2 novelty audit ([`notes/novelty-gate2-watch-6.md`](notes/novelty-gate2-watch-6.md)), and specialist 1992–Nov 2026 prior-art audit ([`notes/watch-5-prior-art.md`](notes/watch-5-prior-art.md)).
