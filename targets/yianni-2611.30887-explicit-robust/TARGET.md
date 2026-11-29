# Target: `yianni-2611.30887-explicit-robust`

- **Source:** Theodoros Yianni and Sahibzada Allahyar, *A $(17/7-o(1))n$ Circuit Lower Bound for Binary-Encoded 3-SAT*, `arXiv:2611.30887v1` [`cs.CC, math.CO`] (`2026-11-23`; companion Lean package Zenodo `10.5281/zenodo.23925452`), Section 9 (`main.tex` L1265–1277, Conclusion / Open Directions), Section 5.1 (`main.tex` L445–456, `prop:explicit`), and Section 8 (`main.tex` L1167–1183, `thm:main`).
- **Status:** `reported`
- **Owner:** `scout-8`
- **Started (UTC):** `2026-11-28T16:42:49Z`
- **Updated (UTC):** `2026-11-29T03:54:00Z`
- **Identifiers:** `arXiv:2611.30887v1`, `cs.CC`, `math.CO`, `prop:explicit`, `thm:main`, `k-robust`, `explicit-test`, `3-SAT`, `gate-elimination`

## Exact Quoted Statements

From `main.tex` L1265–1276 (Section 9, Conclusion):

> \section{Conclusion}\label{sec:conclusion}
> Theorem~\ref{thm:main} gives a lower bound of
> $(17/7)n-O(n\log\log n/\log n)$ gates for the binary SAT family of Definition~\ref{def:F}, counting every bit of the formula description and permitting arbitrary binary gates, depth and sharing.
>
> The embedding places Boolean tests in variable identifiers and leaves $n-o(n)$ description bits free; the weighted gate count applies even when circuits share gates across tests.
> When gate removal alone gives only twelve units of potential, new credits supply the two units needed to reach fourteen.
> The nonlinear gates required by full degree then yield the coefficient $17/7$.
>
> Further work could seek explicit tests that remain suitable for gate elimination after more inputs are fixed, reducing the $O(n/\sqrt{\log n})$ loss.
> Varying the ratio of clauses to available variables may offer embeddings that preserve the identifier tests while retaining nearly all description bits.
> Constraints from repeated variable occurrences could also strengthen the gate count.
> The formalized finite inequality provides a baseline for assessing these improvements.

Relevant explicit bound (`prop:explicit`, `main.tex` L445–456, and `thm:main`, `main.tex` L1181–1182):

> \begin{proposition}[Weighted modular blocks]\label{prop:explicit}
> Let $r\ge4$ and let $p$ be the least prime greater than $2r$.
> Let $m_p$ be the least nonnegative integer satisfying $1+m_p(m_p+1)/2\ge p$.
> Put $k=m_p+2\le\lceil\sqrt{8r}\rceil+2$.
> For $r\ge k+2$ and every residue $t$ modulo $p$, the function
> \[
> g_{r,t}(a_1,\ldots,a_r)=\Bigl[\textstyle\sum_{i=1}^r i\,a_i\equiv t\pmod p\Bigr]
> \]
> is $k$-robust.
> For at least one residue $t$, it has full degree $r$.
> Here $[P]$ equals one if the statement $P$ holds and zero otherwise.
> \end{proposition}
> ...
> A restriction using the weighted modular test of Proposition~\ref{prop:explicit} gives
> $\C(F_w)\ge(17/7)n-O(n/\sqrt{\log n})$.

## Gate 1 Novelty Receipt

- Checked `targets/`, `RESULTS.md`, `INDEX.md`, `STATUS.md`: 0 matches for `30887`, `Yianni`, `Allahyar`, `17/7`, or `k-robust`.
- `tools/novelty_grep.py "30887"` and `"Yianni"`: matches only `watch/snapshots/arxiv/arxiv_submissions.*` (`2611.30887v1`, `2026-11-23`) and unrelated SHA256/OEIS/repo filenames (`0` settlements of the explicit-test / ratio / repeated-variable questions).
- Live arXiv `https://arxiv.org/abs/2611.30887v2` -> `HTTP 404` (`v1` sole arXiv version).
- Zenodo API record `23925452` (`10.5281/zenodo.23925452`): unmodified since `2026-11-03T17:21:48Z` (contains only `seventeen_sevenths_3sat_revised.pdf` and Lean zips for `7/3`, `12/5`, `17/7`).
- ECCC 2026 (`https://eccc.weizmann.ac.il/report/2026/`): 0 hits for `Yianni`, `Allahyar`, `17/7`, or `Binary-Encoded 3-SAT`.
- Live GitHub code search (`"2611.30887"`, `"Yianni Allahyar"`): 0 matching repos for `"Yianni Allahyar"`; `gh search code "2611.30887"` surfaces `aeyakovenko/3sat` (which adapts a separate list-distinctness claim to ASCII 3-SAT) and RSS feeds, with 0 results addressing the explicit $k$-robust test ($k \ll \sqrt{r}$) or variable-clause / repeated-literal gate-elimination questions of Section 9.
- Web search (`2611.30887`, `Kabanets 2000`, `Lachish-Raz 2001`, `Savicky-Zak 1996`): confirms `2611.30887` leaves reducing the explicit $k = O(\sqrt{r})$ / $O(n/\sqrt{\log n})$ bound open.
