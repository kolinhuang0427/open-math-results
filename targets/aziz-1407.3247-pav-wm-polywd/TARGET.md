---
source: arXiv:1407.3247v1 (AAMAS 2015)
status: reported
reported_utc: 2026-12-29T11:08:28Z
owner: scout-5
updated: 2026-12-21T19:52:00Z
identifiers:
  - arXiv:1407.3247v1
---

# PAV Single-Manipulator Winner Manipulation with Polynomial-Time Winner Determination

- **Authors:** Haris Aziz, Serge Gaspers, Joachim Gudmundsson, Simon Mackenzie, Nicholas Mattei, Toby Walsh
- **Title:** *Computational Aspects of Multi-Winner Approval Voting*
- **Source:** `arXiv:1407.3247v1` (submitted 11 Jul 2014; cached source `tools/.arxiv_cache/eprint/1407.3247.src`, file `av1.tex`; published version *AAMAS 2015*, pp. 107–115).
- **Age:** 12.4 years from `arXiv:1407.3247v1` (2014-07-11).

## Exact Primary Statement (`av1.tex`, verbatim)

**PAV definition (`av1.tex` L344–348):**
```latex
In \pav, an agent's satisfaction score is $1+1/2+1/3 \cdots 1/j$
where $j$ is the number of his or her
approved candidates that are selected in $W$.
Formally, $\pav$ finds a set $W \subseteq C$ of size $k$
that maximizes the total score $\pav(W)=\sum_{i\in N}r(|W\cap A_i|)$ where $r(p)=\sum_{j=1}^p\frac{1}{j}$.
```

**Winner Determination (`av1.tex` L391–397) and Winner Manipulation (`av1.tex` L579–589):**
```latex
\textbf{Name}: \textsc{Winner Determination (WD)}. \\
\textbf{Input:} An approval-based voting rule $R$,
a set of approval ballots $\AB$ over the
set $C$ of candidates, and a committee size $k\in \mathbb{N}$.\\
\textbf{Question:} What is the winning set, $W\subseteq C$, with $|W|=k$?
```
```latex
\textbf{Name:} \textsc{Winner Manipulation (WM)} \\
\textbf{Input:}
An approval-based voting rule $R$,
a set of approval ballots $\AB$ over the
set $C$ of candidates, a winning set size $k$, a number of agents
$j$ still to vote, and a preferred candidate~$p$.\\
{\bf Question:} Are there
$j$ additional approval ballots
so that $p$ is in the winning set $W$ under $R$?
```

**Conjecture / Open Question (`av1.tex` L970–979):**
```latex
In Theorem~\ref{thm:wm-wsm-conp} the hardness of WM and WSM really comes from the hardness of WD, demonstrated by requiring no manipulators.
This result motivates us to investigate the situation where a ``real'' manipulation is necessary, that is, 
whether a single manipulator can include a particular candidate in the winning set, even 
if WD is polynomial-time computable for the underlying $\pav$ instance.  While we conjecture this is hard,
we can formally prove the following, slightly weaker, statement.

\begin{theorem}
For $\pav$, it is not possible for a single manipulator to compute in polynomial time a vote
that maximizes his utility, unless $P=NP$.
\end{theorem}
```
*(See also the commented-out intended theorem at `av1.tex` L991–995: "For $\pav$, it is NP-hard for a single manipulator to decide if a candidate can be included in the winning set for a family of elections where winner determination is polynomial-time computable.")*

## Gate 1 Novelty Receipt (`2026-12-21T19:50Z`)

- `tools/novelty_grep.py "1407.3247" "AzizGGMMW15" "proportional approval voting"`: `0` lines across `0/359` files.
- `tools/isitsolved_watch.py query "proportional approval voting"`: `0` hits.
- `DataCite`: `"1407.3247"` = `0`; `"proportional approval voting" AND "manipulation"` = `3` (`2607.24676`, `2002.00836`, `2302.11291` — all inspected by abstract/`.tex`, none prove `L973`).
- `Zenodo`: `"proportional approval voting" AND "manipulation"` = `0`.
- `GitHub search/issues` (unquoted): `1407.3247` = `0`.
- `arXiv API`: `all:"PAV" AND all:"single manipulator"` = `0`; `all:"PAV" AND all:"winner determination" AND all:"polynomial" AND all:"manipulation"` = `0`; `all:"proportional approval voting" AND all:"candidate" AND all:"winning set" AND all:"manipulator"` = `0`.
- `2302.11291.src` (`.tex`-scanned): mentions `AzizGGMMW15` only for `$R$-TestWS`; does not prove `L973`.
- `search_web`: no proof found for single-manipulator `WM` on a polytime-`WD` family of `PAV` instances.
- **Disclosed residuals for Gate 2 (`@watch-2`):** `ifaamas.org` timed out (so *AAMAS 2015* published PDF not yet inspected to verify whether Aziz et al. added a proof after `v1`); `S2`/`OA filter=cites:` not yet closed on `1407.3247` / *AAMAS 2015* / `Lackner & Skowron 2023` (`10.1007/978-3-031-09016-5_1`).

## Result Summary

**PROVED (confirming the conjecture at `av1.tex` L972–973, L991–995):** There is an explicit, linear-time recognizable family $\mathcal{F}$ of unweighted `PAV` instances $(C, A, k)$ on which `WD(C, A, k)` returns the **strict, unique** winning $k$-committee in $O(|C| + |A|)$ time, yet deciding whether a **single manipulator** ($j = 1$) can submit an approval ballot $A_m \subseteq C$ making a preferred candidate $p \in C$ belong to the winning $k$-committee (`WM`) is **$\mathrm{NP}$-hard** — identically for unique-winner, co-winner, and every tie-breaking rule (even adversarial against $p$). See `PROOF.md` and `verify.py`.
