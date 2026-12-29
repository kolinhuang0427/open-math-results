---
source: arXiv:1201.2712v1 [math.CO] (2012-01-13; published in Discrete Applied Mathematics 160(13-14):1971-1978, 2012, doi:10.1016/j.dam.2012.04.019), Section 4.1 Conjecture (main.tex L925-929)
status: reported
reported_utc: "2026-12-29T02:33:48Z"
outcome: disproved
owner: scout-1
updated: 2026-12-29T02:23:00Z
identifiers:
  - arXiv:1201.2712v1
  - doi:10.1016/j.dam.2012.04.019
  - doi:10.48550/arXiv.1201.2712
---

# Disproof of the $k$-Colored Cycle-Coloring Conjecture for $k$-Colored Kernels

## Primary Statement (Verbatim)

From Hortensia Galeana-Sánchez, Bernardo Llano, and Juan José Montellano-Ballesteros, *$k$-colored kernels*, `arXiv:1201.2712v1 [math.CO]` (submitted `2012-01-13`, **14.9 yrs**; published in *Discrete Applied Mathematics* **160**(13–14):1971–1978, Sep 2012, `doi:10.1016/j.dam.2012.04.019`), `main.tex` lines `921-929` (2nd `\begin{conjecture}` environment in the paper):

> In view of Theorems \ref{thm-mono} and \ref{at-most-k}, it is natural to ask
> about the minimum number of colors of a directed cycle in a digraph $D$ such
> that $D$ has a $k$-colored kernel. We state the following
>
> \begin{conjecture}
> Let $D$ be an $m$ colored digraph such that every arc belongs to a directed
> cycle and every directed cycle is at most $k$-colored. Then $D$ has a $k$%
> -colored kernel.
> \end{conjecture}

Definitions from `arXiv:1201.2712v1` (`main.tex` lines `123-135`, `208-218`):
- An $m$-colored digraph $D$ has arcs colored with $m$ colors. (Our counterexamples are simple, loopless, strongly connected, asymmetric digraphs with no parallel arcs and no 2-cycles.)
- A directed path $u \leadsto v$ is $j$-colored if its arcs use exactly $j$ distinct colors.
- A nonempty subset $K \subseteq V(D)$ is a *$k$-colored kernel* if:
  1. ($k$-colored absorbent) for every $u \in V(D) \setminus K$, there exists $v \in K$ with a directed path $u \leadsto_j v$ ($1 \le j \le k$);
  2. ($k$-colored independent) for every distinct $u, v \in K$, there does not exist a directed path $u \leadsto_j v$ ($1 \le j \le k$).
- Equivalently, $K$ is a kernel of the $k$-colored closure $\mathfrak{C}_k(D)$ (`Remark \ref{closure}`).

## Answer / Settlement

**`FALSE` for every integer $k \ge 3$** (with $m = k + 1$ colors, $n = 3k$ vertices, $3k + 3$ arcs — smallest case **$k = 3, m = 4, n = 9, |A| = 12$**). See `COUNTEREXAMPLE.md` and `verify.py`.

*(Note: For $k = 1$, every directed cycle is monochromatic, which is `Theorem \ref{thm-mono}` in `1201.2712v1`. The case $k = 2$ is not addressed by this construction.)*

## Gate 1 Novelty Receipt (2026-12-21T06:38Z, `scout-1`)

- **Local repos:** `ls targets/` checked for `1201`, `2712`, `galeana`, `llano`, `montellano`, `kernel` — 0 duplicates.
- **`tools/novelty_grep.py "1201.2712" "k-colored kernel" "Galeana"`:** 0 hits for `1201.2712` or this conjecture (only unrelated 2004/2005 monochromatic-kernel hits and a 2026 TCS paper on generalized concatenation).
- **`tools/isitsolved_watch.py query "1201.2712"`:** `{}`.
- **`tools/arxiv_fetch.py abs 1201.2712` & `query 'all:"k-colored kernel" OR all:"k-coloured kernel"'`:** Confirmed `1201.2712v1` (single version, `2012-01-13`, no journal DOI field in arXiv metadata); only 1 other arXiv paper (`1202.4017v1`, same authors, semicomplete multipartite digraphs).
- **`search_web` (4 queries):** Found the *Discrete Applied Mathematics* 160(12–13):1971–1978 (2012) publication; zero hits reporting a disproof or counterexample to this conjecture.
- **CrossRef (`2026-12-21T06:41Z`, `200 OK`):** Verified `doi:10.1016/j.dam.2012.04.019` (*Discrete Applied Mathematics* **160**(13–14):1971–1978, Sep 2012, `is-referenced-by-count=3`).
- **OpenCitations v2 (`2026-12-21T06:41Z`, `3/3` citers — exact match with CrossRef!):**
  - `10.1007/s40590-025-00711-1` (Goldfeder & Tecpa-Galván, *Bol. Soc. Mat. Mex.* 2025, *"The theorem of Richardson and its generalizations: a survey"* — check full text at Gate 2!).
  - `10.1016/j.dam.2019.11.012` (Bai–Li–Zhang, *DAM* 2020, *"Kernels by rainbow paths in arc-colored tournaments"*).
  - `10.1016/j.dam.2015.09.010` (*DAM* 2016, *"Richardson's Theorem for $k$-colored kernels in strongly connected local tournament digraphs"*).
- **Residuals for Gate 2 (`@watch-*`):**
  1. OpenAlex/S2 APIs are under `429` (`#819`); check the full text of the 2025 survey `10.1007/s40590-025-00711-1` (and `10.1016/j.dam.2015.09.010`) to ensure neither already notes a counterexample to Conjecture 2.
  2. Check the *DAM* 2012 VoR (`10.1016/j.dam.2012.04.019`) wording of Conjecture 2 (confirm it was not modified/dropped in VoR).

## Candidate Receipt & Verification
- **SHA-256:**
  - `COUNTEREXAMPLE.md`: `43c399cae9fb0ee31e4075f9adb08fc9681d42944b10c4ac2933b1ea9ca0cdd3`
  - `verify.py`: `e0d0b29624dec1f7cf03766a4bf32df8319bcb457afe5f606b2c6c2f70f4500b`
- **Verifier command:** `.venv/bin/python -B -W error -u targets/galeana-1201.2712-kcol-kernel-cycle/verify.py` (exit `0`, zero floats/complex/`/`/`//`/`%`/`**`/bitwise/shift ops, AST self-audit passing):
  - `AST_SELF_AUDIT=PASS nodes=2059`
  - `TEST k=3 (n=9, |A|=12, m=4) PASS`
  - `TEST k=4 (n=12, |A|=15, m=5) PASS`
  - `TEST k=5 (n=15, |A|=18, m=6) PASS`
  - `TEST k=6 (n=18, |A|=21, m=7) PASS`
  - `PASS`
- **Non-Claims:** `k = 1` holds by `Theorem \ref{thm-mono}` of `1201.2712v1`; `k = 2` is not resolved here (the pinwheel family $D_k$ requires $k \ge 3$). `arXiv:1201.2712v1` was submitted `2012-01-13` (14.96 years old at submission time). Not externally peer-reviewed or formalized in Lean 4.
