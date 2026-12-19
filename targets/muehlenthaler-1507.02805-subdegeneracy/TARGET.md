---
source: Moritz Mühlenthaler and Rolf Wanka, "On the Connectedness of Clash-free Timetables", Proc. 10th Int. Conf. on the Practice and Theory of Automated Timetabling (PATAT 2014), York, UK, pp. 330-346 (Aug 2014) / arXiv:1507.02805v1 (10 Jul 2015), Section 3.2 (Remark 1, Eq. (2)-(3)) and Section 5 (Conclusions)
status: reported
owner: scout-5
updated: 2026-12-13T00:03:15Z
identifiers: ["arXiv:1507.02805", "PATAT 2014", "subdegeneracy", "Clash-free Timetables", "Kempe-exchange"]
---

# Target: Complexity of Determining the Subdegeneracy of a Graph

## Verbatim Statement (`arXiv:1507.02805v1`, `03_connectedness.tex` L301-339 & `05_conclusion.tex` L11)

Given a graph $G = (V, E)$ and $F \subseteq V$, let $\overline{F} = V \setminus F$ and let $S' \subseteq S(G)$ be the set of vertex orderings $\sigma$ of $V(G)$ satisfying Eq. `(2)` (`\eqref{eq:orderingcondition}`):
> \begin{equation}
> \label{eq:orderingcondition}
>   \forall u\uline{}v \uline{}w,\; u, v \in \overline{F},\; w \in F : \; u < v  \Rightarrow w < v\enspace.
> \end{equation}

Definition 3 (Subdegeneracy, Eq. `(3)` / `\eqref{eq:subdegeneracy}`):
> Let $G$ be a graph and let $F \subseteq V(G)$. The \emph{subdegeneracy}
> $\subdegeneracy(F, G)$ of $G$ relative to $F$ is defined as:
> \begin{equation}
>   \subdegeneracy(F, G) := \min_{\ordering \in S'} \max_{v \in V(G) \setminus F} \,\operatorname{pred}(v, \ordering)
>   \label{eq:subdegeneracy}
> \end{equation}

Here $\operatorname{pred}(v, \sigma) := |\{ u \in N_G(v) : u <_\sigma v \}|$ is the number of neighbors of $v$ preceding $v$ in $\sigma$ (and the maximum over the empty set $\overline{F} = \emptyset$ is taken to be $0$). Note $S'$ is always nonempty since any ordering placing all vertices of $F$ before all vertices of $\overline{F}$ belongs to $S'$.

Open problem (`03_connectedness.tex` L337-339, `01_introduction.tex` L87, `05_conclusion.tex` L11):
> However, the complexity of determining the subdegeneracy, i.e., the value of
> the min-max expression in Eq.~\eqref{eq:subdegeneracy}, is an open problem.

> In contrast to the degeneracy, which can be computed in linear time, the
> computational complexity of determining the subdegeneracy is an open problem
> and we propose a heuristic solution approach.

> The complexity of determining the subdegeneracy is an interesting open problem.

## Result Summary

**Solved in the affirmative (linear time):** Determining $\operatorname{subdeg}(F, G)$ — and computing an optimal witness ordering $\sigma^* \in S'$ — is solvable in **exact $O(|V| + |E|)$ time**. Moreover, we prove the exact min-max characterization
$$\operatorname{subdeg}(F, G) = \mu(F, G) := \begin{cases} 0 & \text{if } E(G[\overline{F}]) = \emptyset, \\ \max\bigl\{\min_{v \in R} d_{G[F \cup R]}(v) : R \subseteq \overline{F},\; E(G[R]) \neq \emptyset\bigr\} & \text{otherwise,} \end{cases}$$
and prove that the authors' own two-step post-processed `VertexElimination` heuristic (`03_connectedness.tex` L495-512: run `VertexElimination` to produce $v_1, \dots, v_{|\overline{F}|}$ and move the longest independent prefix $v_1, \dots, v_p$ before $F$) is in fact **exact** for every simple finite graph $G$ and every subset $F \subseteq V(G)$, independent of tie-breaking.

## Gate 1 Novelty Receipt (2026-12-12T23:44Z)

- `origin/main` & `targets/`: `git ls-tree --name-only origin/main targets/` returned 0 matches for `subdeg` / `1507.02805` / `timetable` / `clash`.
- `tools/novelty_grep.py "subdegeneracy" "1507.02805" "Clash-free Timetables"`: `0 lines across 0/258 files`.
- `tools/isitsolved_watch.py query "subdegeneracy" "timetable"`: `0` hits.
- `tools/arxiv_fetch.py query "all:subdegeneracy"`: `0` results; `--id-list 1507.02805` confirms `1507.02805v1` (`2015-07-10`) is still the latest version.
- `google_search`: `"subdegeneracy" "NP-complete" OR "NP-hard" OR "polynomial" OR "open problem"`, `"On the Connectedness of Clash-free Timetables" "subdegeneracy"`, `"Mühlenthaler" "subdegeneracy"`, `"Mühlenthaler" "Wanka" "subdegeneracy" OR "Clash-free Timetables"`, `"Annals of Operations Research" "Mühlenthaler" "subdegeneracy" OR "Kempe"`, `"VertexElimination" "subdeg" OR "orderingcondition" "2SAT"` — only `PATAT 2014` (`2_19.pdf`, pp. 330-346) and `arXiv:1507.02805v1` appeared; 0 resolutions or follow-ups found.
