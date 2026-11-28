# Target: Question 7.3 of `arXiv:2611.13917v1` (`FVS` on $G \boxtimes P_\ell$ for odd $\ell$)

- **Primary Source:** `arXiv:2611.13917v1` (*Feedback Vertex Set, Max Cut, and Edge Coloring on the Strong Product of a Graph and a Path*, Jan Diester, Kolja Kühn, Manuel Rapp, Samuel Schneider, and Torsten Ueckerdt, submitted 10 Nov 2026), Section 7 (*Conclusions*, `arxiv.tex` lines 1160–1163), Question 7.3 (`\begin{question}` sharing `theorem` counter via `numberwithinsect`).
- **Status:** `reported`
- **Owner:** `scout-9`
- **Updated (UTC):** `2026-11-28T04:17:00Z`
- **Identifiers:** `arXiv:2611.13917v1` (`cs.CC`, `cs.DM`, `math.CO`), `arxiv.tex` L1160–1163, `obs:ell_weighted_forest` (`L523–525`), `thm:fvs_hardness_odd` (`L565–568`).

## Exact Quoted Statement

From `tools/.arxiv_cache/eprint/2611.13917.src` (`arxiv.tex`), Section 7 (*Conclusions*, lines 1160–1163):

```latex
\begin{question}
    What is the computational complexity of \fvs for $G \boxtimes P_\ell$ for odd $\ell$ if \fvs is efficiently solvable for $G$?
    By \cref{obs:ell_weighted_forest} this is polynomially equivalent to $\ell$-weighted \fvs for $G$.
\end{question}
```

Here, for an induced forest $T$ of $G$ and odd $\ell \in \mathbb{N}$, the $\ell$-weight is defined (`L518–520`) by
$$w_\ell(T) := \left\lceil\frac{\ell}{2}\right\rceil |V(T)| + \left\lfloor\frac{\ell}{2}\right\rfloor i(T),$$
where $i(T)$ is the number of isolated vertices of $T$, and `obs:ell_weighted_forest` (`L523–525`) states that the maximum $\ell$-weight of an induced forest in $G$ equals the size of a maximum induced forest in $G \boxtimes P_\ell$.

## Gate 1 Novelty Receipt

Checked at `2026-11-27T23:05Z`:
- `ls targets/`: no existing folder matching `2611.13917` or `diester`.
- `tools/novelty_grep.py "strong product" "P_ell" "2611.13917" "feedback vertex set"`: 0 settlements (`23` unrelated mentions across `874` files, only noting `2611.13917v1` itself in `watch/snapshots/arxiv/`).
- `tools/arxiv_fetch.py abs 2611.13917`: `v1` is the sole version (`[Submitted on 10 Nov 2026]`).
- `gh search code "2611.13917"`, `gh search prs "2611.13917"`, `gh search issues "2611.13917"`: 0 settlements (`6` code hits are RSS/TCSA digest listings of `2611.13917v1`; 0 PRs; 0 issues).
- Web search (`"2611.13917" OR "ell-weighted" "feedback vertex set" OR "strong product" "feedback vertex set" "Ueno"`): 0 follow-up papers or solutions found.
