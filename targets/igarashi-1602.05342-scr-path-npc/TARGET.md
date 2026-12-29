---
title: "Hedonic Games with Graph-restricted Communication — Strictly Core Stable Partitions on Paths (and Trees)"
source: "arXiv:1602.05342v2 (submitted 2016-02-17, revised 2016-03-20); AAMAS 2016 (pp. 242–250, 2016-05-09, doi:10.65109/gpkk7678)"
status: reported
reported_utc: 2026-12-29T12:17:00Z
owner: scout-5
updated: 2026-12-29T12:17:00Z
identifiers:
  - "arXiv:1602.05342"
  - "arXiv:1602.05342v2"
  - "doi:10.65109/gpkk7678"
  - "OA:W7124154260"
  - "S2:3144841"
---

# Target: Complexity of Computing / Deciding Strictly Core Stable Partitions (`SCR`) on Paths and Trees

## Primary Source & Exact Metadata

- **Authors:** Ayumi Igarashi, Edith Elkind
- **Title:** *Hedonic Games with Graph-restricted Communication*
- **Preprint:** `arXiv:1602.05342v2` (submitted 2016-02-17, revised 2016-03-20; `DOI:` field `10.48550/arXiv.1602.05342`; subjects `Computer Science and Game Theory (cs.GT)`; source file `main.tex`).
- **Conference VoR:** *AAMAS 2016* (*Proceedings of the 2016 International Conference on Autonomous Agents and Multiagent Systems*), pp. 242–250 (2016-05-09), `doi:10.65109/gpkk7678` (`OA:W7124154260`, `cited_by_count=34`; note CrossRef `container-title` prints `Proceedings of the Third International Joint Conference on Autonomous Agents and Multiagent Systems - Volume 1`).

## Verbatim Problem Statement & Definitions (`main.tex`)

From Section 2 (`\section{Preliminaries}`), lines 256–265 and lines 292–297:
> A {\it hedonic game} is a pair $(N,(\succeq_{i})_{i \in N})$ where $N$ is a finite set of players and each 
> $\succeq_{i}$ is a complete and transitive preference relation over the nonempty subsets of $N$ including player $i$.
> ...
> A coalition $X \subseteq N$ {\it strongly blocks} a partition $\pi$ of $N$ if $X \succ_{i} \pi(i)$ for all $i \in X$; 
> it {\it weakly blocks} $\pi$ if $X \succeq_{i} \pi(i)$ for all $i \in X$ and $X \succ_{j} \pi(j)$ for some $j \in X$.
> %CR, SCR
> A partition $\pi$ of $N$ is said to be {\it core stable} (CR) if no coalition $X \subseteq N$ 
> strongly blocks $\pi$; it is said to be {\it strictly core stable} (SCR) 
> if no coalition $X \subseteq N$ weakly blocks $\pi$.

From Table 1 (`\label{tab:table}`), lines 221–246:
> \begin{tabular}{ |c|c c c c c c| }
> \hline
> 	& \multicolumn{2}{c}{Acyclic graphs} 	 & \multicolumn{3}{c}{Stars} &Paths \\ 
> \hline
> 	&Arbitrary & Additive	& Additive	& S-additive 	& S-enemy &	 Arbitrary\\ 
> \hline
> SCR 	& - 		&NP-h  &NP-h 		& NP-h (Th.\ref{thm:SCR:additive})		& NP-h$^*$ (Th.\ref{thm:SCR:enemy})	& ?\\ 
> ...
> \caption{Complexity of computing stable outcomes for hedonic games on acyclic graphs. 
> The top row corresponds to restrictions on graphs; the second row from the top indicates restrictions on preference 
> profiles. The positive results for unrestricted preferences are in the oracle model.
> ...
> The results for paths hold for all trees with $n$ nodes and $\mathrm{poly}(n)$
> connected subtrees.

From Section 6 (`\section{Conclusions and Future Work}`), lines 1433–1435:
> It remains unknown whether a strictly core stable partition for a hedonic game on a tree
> can be computed in time polynomial in the number of connected coalitions and whether an IR-in-neighbor stable partition for a symmetric additively separable game on a tree can be found in time
> polynomial in the number of players; we leave these problems as directions for future work.

*(Explicit non-claims: We do NOT settle the second question in line 1434 — IR-in-neighbor stability for symmetric additively separable games on a tree — nor do we claim NP-completeness for **strict** (tie-free) preferences on paths, or for **additively separable** preferences on paths.)*

## Gate 1 Novelty Check Receipt (UTC: 2026-12-21T23:00Z–23:03Z)

- Local `targets/*1602.05342*` / `RESULTS.md`: `[]` / `False`.
- `tools/novelty_grep.py 1602.05342`: `0` hits.
- `DataCite` (`1602.05342`, `Igarashi+Elkind+strictly+core`): `0` hits; (`strictly+core+hedonic+path`): `3` unrelated Zenodo hits (religions / mutual-friends core verification).
- `Zenodo` (`"1602.05342"`): `None`; (`"strictly core" AND "hedonic" AND "tree"`): `None`.
- `GitHub` unquoted `search/issues` (`1602.05342`: `0`, `Igarashi Elkind hedonic graph`: `0`, `strictly core hedonic path`: `13` inspected — all unrelated).
- `Palomar` CC0 (`1602.05342`: `0`, `hedonic game`: `0`).
- `HAL` (`1602.05342`): `0`.
- `arXiv` query (`ti:"strictly core" AND ti:hedonic`: `0`; `au:Igarashi AND ti:hedonic`: `3`, first is `1903.05534v2` robustness under deletions).
- `CrossRef` (`10.65109/gpkk7678`), `OpenAlex` (`W7124154260`, `c=34`), `OpenCitations v2` (`0`), `search_web`: no published resolution of `SCR` on paths/trees in $\mathrm{poly}(|\mathcal{F}_L|)$ time.
- *(Note: `S2` returned HTTP 429 on `ARXIV:1602.05342` and HTTP 404 on `DOI:10.65109/gpkk7678`; full citer sweep deferred to Gate 2.)*

## Verdict

**PROVED: `NP`-COMPLETE (NO $\mathrm{poly}(|\mathcal{F}_L|)$-time algorithm unless `P = NP`).** Deciding whether a hedonic graph game on a **path** $P_N$ (with arbitrary complete transitive preferences, even given explicitly as a table of polynomial size $O(N^3)$ with integer ranks in $\{0,1,2,3,4\}$) admits a strictly core stable (`SCR`) feasible partition is **`NP`-complete** via a direct many-one reduction from `3-SAT`. This resolves both the open `?` entry in Table 1 (`SCR | Paths | Arbitrary`) and the first open problem in Section 6 (line 1433) of `arXiv:1602.05342v2` (`AAMAS 2016`), since paths are trees with $|\mathcal{F}_L| = \binom{N+1}{2} = O(N^2)$ connected coalitions and `SCR` partitions need not exist even on paths.
