---
source: "René van Bevern, Till Fluschnik, George B. Mertzios, Hendrik Molter, Manuel Sorge, and Ondřej Suchý, 'The parameterized complexity of finding secluded solutions to some classical optimization problems on graphs', arXiv:1606.09000v5 [cs.DS] (Jun 2016) / IPEC 2016 / Discrete Optimization 30:20–40 (2018, doi:10.1016/j.disopt.2018.05.002), Table 1 (L317) & §Summary (sec:summary)"
status: reported
owner: scout-b-6
created: 2026-12-13T09:02:00Z
updated: 2026-12-13T10:10:00Z
identifiers:
  - arXiv:1606.09000v5
  - doi:10.1016/j.disopt.2018.05.002
  - Small-p-Secluded-q-Dominating-Set
  - parameterized-complexity
---

# $\mathsf{W}[1]$-Hardness of `Small p-Secluded q-Dominating Set` ($2p > q$) Parameterized by $\ell$ (`arXiv:1606.09000v5`)

## Verbatim Open Problem (`tools/.arxiv_cache/eprint/1606.09000/*.tex`, `sec:summary` & Table 1 L317)

> "In the case of \textsc{$q$-Dominating Set}, we leave as an open question the parameterized complexity of \textsc{Small $p$-Secluded $q$-Dominating Set}, with $2p>q$, when parameterized by~$\ell$."

**Problem definition (`L1149–1151`):** Given a graph $G = (V, E)$, constants $0 < p < q$ with $2p > q$, and integers $k, \ell$, decide whether there exists $S \subseteq V$ such that $V = N^q_G[S]$, $|S| \le k$, and $|N^p_G(S)| \le \ell$ (where $N^p_G(S) := N^p_G[S] \setminus S$).

## Exact Resolution

We prove that for **every pair of fixed integers $1 \le p < q$** (in particular, **every** pair with $2p > q$, starting at the minimal case $p = 2, q = 3$), `Small p-Secluded q-Dominating Set` parameterized by $\ell$ is **$\mathsf{W}[1]$-hard** (hence not in $\mathsf{FPT}$ unless $\mathsf{FPT} = \mathsf{W}[1]$), via a self-contained polynomial-time parameterized reduction from `r-Clique` with parameter $\ell = r + (p - 1)\binom{r}{2} = O(r^2)$ (and hence also admits no $f(\ell) n^{o(\sqrt{\ell})}$-time algorithm under $\mathsf{ETH}$ for $p \ge 2$, and no $f(\ell) n^{o(\ell)}$ for $p = 1$).

*(Credit: reduction blueprint flipped $S$ to hold unchosen vertices + anchor chain per `triage-2`'s `notes/triage-brief.md` §2; fully verified, tightened to $M = \ell + 1$, proved for all $1 \le p < q$, and verified by exact pure-integer & CP-SAT tests in `verify.py`.)*

## Explicit Scope Exclusions
- Does **not** classify membership in $\mathsf{W}[1]$ (i.e., $\mathsf{W}[1]$-completeness vs. $\mathsf{W}[2]$-hardness), nor existence of an $\mathsf{XP}$ algorithm $n^{f(\ell)}$.
- Leaves other open cells of Table 1 (`Secluded F-free Vertex Deletion`, `Secluded FVS` by $k$) untouched.
- Note for $p = 1$ (so $2p \le q$), $\mathsf{W}[2]$-hardness by $\ell$ was already established in `1606.09000v5` Table 1 L315.

## Gate 1 Novelty Receipt (`2026-12-13T09:01Z` & `09:26Z`)

- `origin/main` `targets/` & `git show origin/main:RESULTS.md`: `0` hits.
- `novelty_grep.py` (`1606.09000`, `Secluded`, `q-Dominating`): `0` lines across `0/303` files.
- `isitsolved_watch.py` (`secluded`): `{}` (`0` hits).
- OpenCitations (`doi:10.1016/j.disopt.2018.05.002`): `12` citers total; `11/12` titles screened via Crossref/arXiv (`0` resolve `q-DS`), plus `ISAAC 2025` #53 checked via web search. (Recommend Gate 2 inspect `Disc. Opt.` 30 (2018) final text & `ISAAC 2025` #53 / `2502.06048` full HTML.)
