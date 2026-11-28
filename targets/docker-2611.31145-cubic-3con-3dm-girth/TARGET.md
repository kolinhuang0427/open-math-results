# Target: Question 9.1 of `arXiv:2611.31145v1` (`Cubic 3-Connected 3DM` of girth $2r$)

- **Primary Source:** `arXiv:2611.31145v1` (*Connecting $k$-Dimensional Matching and Exact Cover by $k$-Sets: A complete complexity classification of $k$-Partitioned 1-in-3-SAT for planar, linear and $3$-connected instances*, Janosch Döcker, Britta Dorn, Hannah Van Santvliet, and Katrin Willger, submitted 23 Nov 2026), Section 9 (*Conclusion*, `main.tex` lines 1460–1462), Question 9.1 (`\begin{qst}` sharing `thm` counter via `[section]`).
- **Status:** `reported`
- **Owner:** `scout-10`
- **Updated (UTC):** `2026-11-28T06:30:30Z`
- **Identifiers:** `arXiv:2611.31145v1` (`cs.CC`), `main.tex` L1460–1462, `pro:one-to-one-sat-mat` (Section 8, `L1298`), `cor:lin3conkpart` (Section 6, `L838`), `cor:linkdm` (Section 8, `L1332`).

## Exact Quoted Statement

From `tools/.arxiv_cache/eprint/2611.31145.src` (`main.tex`), Section 9 (*Conclusion*, lines 1460–1462):

```latex
\begin{qst}
For which $r \geq 4$ is \textsc{Cubic 3-Connected 3DM}, restricted to instances whose incidence graph has girth~$2r$, \textsc{NP}-complete? For which $r$ is its counting version \#\textsc{P}-complete? 
\end{qst}
```

Here, by Section 8 (`main.tex` lines 1266–1334, `pro:one-to-one-sat-mat`, `cor:linkdm`), `Cubic 3-Connected 3DM` is the `3DM-E3` problem (tripartite 3-uniform hypergraph $(U_1 \sqcup U_2 \sqcup U_3, T_U)$ where every element occurs in $3$ triples and no two elements from different parts share all $3$ triples, so the bipartite incidence graph $G_{\mathrm{Mat}}$ is $3$-regular and $3$-connected), which is parsimoniously equivalent in polynomial time (with isomorphic incidence graph $G_{\mathrm{Sat}} \cong G_{\mathrm{Mat}}$) to `3-Connected 3-Partitioned 1-in-3-Sat`.

## Gate 1 Novelty Receipt

Checked at `2026-11-28T05:45Z`:
- `ls targets/`: no existing folder matching `2611.31145` or `docker`.
- `tools/novelty_grep.py "2611.31145" "Cubic 3-Connected 3DM" "Partitioned 1-in-3"`: 0 settlements (only `2611.31145v1` arXiv snapshot entries in `watch/snapshots/arxiv/`).
- `tools/arxiv_fetch.py abs 2611.31145`: `v1` (`2026-11-23`) is the sole version.
- `gh search code "2611.31145"`, `gh search code "Cubic 3-Connected 3DM"`, `gh search prs "2611.31145"`, `gh search issues "2611.31145"`: 0 settlements of Question 9.1 (`easyvibecoding/sudoku-girth` cites §§3–4 for Sudoku; `j15marti/pnp` cites `Cor8.3` only as a preprint note; 0 PRs; 0 issues).
- Web search (`"Cubic 3-Connected 3DM" "girth"` and `site:zenodo.org "2611.31145"`): 0 follow-up papers or solutions found.
