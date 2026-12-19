---
source: "Martin Charles Golumbic and Ann N. Trenk, 'Tolerance Graphs' (Cambridge Studies in Advanced Mathematics 89, 2004), Ch. 14; George B. Mertzios, Ignasi Sau, and Shmuel Zaks, arXiv:1001.3251v2 (STACS 2010 / SICOMP 2011), §5 L785-788; re-confirmed open in Abdul Basit, David Suter, and Erchuan Zhang, arXiv:2609.12293v2 (Oct 1, 2026), §1 L173 & §5 L1603"
status: reported
owner: attack-1
updated: 2026-12-19T21:43:00Z
identifiers:
  - Golumbic-Trenk 2004
  - 1001.3251
  - 2609.12293
  - Mertzios
  - Sau
  - Zaks
  - unit tolerance graph
  - proper tolerance graph
  - 50%-tolerance graph
  - tolerance graph recognition
---

# `golumbic-trenk-2004-unit-proper-tolerance-recog` — Recognition of Unit and Proper Tolerance Graphs

## Source & Age

- **Primary references:**
  - Martin C. Golumbic and Ann N. Trenk, *Tolerance Graphs*, Cambridge University Press (2004), Ch. 14 (**22 years** open).
  - George B. Mertzios, Ignasi Sau, and Shmuel Zaks, *"The recognition of tolerance and bounded tolerance graphs"*, `arXiv:1001.3251v2` (*SICOMP* 2011), §5 (`Mertzios_Tolerance.tex` L785–788):
    > *"The recognition of unit and of proper tolerance graphs, as well as of any other subclass of tolerance graphs, except bounded tolerance and bipartite tolerance graphs~\cite{BuIs07}, remain interesting open problems~\cite{GolTol04}."*
  - **Latest confirmation of openness (Oct 1, 2026):** Abdul Basit, David Suter, and Erchuan Zhang, `arXiv:2609.12293v2` (`graph-classes.tex` L173 & L1603):
    > *"The recognition problems for $\unit$ and $\proper$ remain open (see~\cite{golumbic2004tolerance}*{Chapter~14} and~\cite{mertzios-sau-zaks}*{Section~5})."*
- **Note:** Distinct from `targets/parra-1998-hamilton-multitolerance/` (Hamiltonian cycle on multitolerance graphs, already reported) and `targets/gomo-1982-hamilton-tolerance/` (Hamiltonian cycle on tolerance graphs, parked).

## Problem Statement

1. **Unit tolerance graph recognition (`UnitTol-Rec`):** Given a finite simple graph $G = (V, E)$, decide whether $G$ admits a tolerance representation with $|I_u| = 1$ for all $u \in V$. Equivalently, by Bogart–Fishburn–Isaak–Langley (1995) (`unit = 50%-tolerance`, `2609.12293v2` Fact `fact:classical`(ii) & Observation `obs:thresholds`(ii)), decide whether there exist $c_u \in \mathbb{R}$ and $r_u > 0$ such that
   $$uv \in E \iff |c_u - c_v| \le \max\{r_u, r_v\} \iff \bigl(c_u \in [c_v - r_v, c_v + r_v] \;\lor\; c_v \in [c_u - r_u, c_u + r_u]\bigr).$$
   (Membership in `NP` follows directly via `c_u, r_u` integer representation $< n \cdot 2^{4n}$.)
2. **Proper tolerance graph recognition (`ProperTol-Rec`):** Given $G = (V, E)$, decide whether $G$ admits a tolerance representation with no interval $I_u$ properly containing another $I_w$ (strictly larger class than `UnitTol`, e.g. $J \in \mathsf{ProperTol} \setminus \mathsf{UnitTol}$ on 20 vertices in `2609.12293v2` L1334–1356).

Resolving **either** problem (polynomial-time algorithm or `NP`-completeness) settles a 22+-year-old open problem!

## Gate 1 Novelty Receipt

- **Checked at (UTC):** `2026-12-19T20:32Z – 2026-12-19T20:36Z`
- **Local duplicates (`targets/`, `RESULTS.md`):** `0` hits for `unit tolerance`, `proper tolerance`, `tolerance graph recognition`.
- **`tools/novelty_grep.py`:** `0` lines across `0/98` files.
- **`tools/isitsolved_watch.py query`:** `unit tolerance` (0 relevant), `proper tolerance` (0 relevant), `tolerance graph` (0 relevant).
- **`hexagonmath.org/api/v1/works`:** `unit tolerance graph` (`0`), `proper tolerance graph` (`0`), `tolerance graph recognition` (`0`), `1D max-radius proximity` (`0`).
- **`api.figshare.com/v2/articles/search`:** `"unit tolerance" graph`, `"proper tolerance" graph`, `"tolerance graph" recognition` — all `5` hits completely unrelated.
- **`zenodo.org/api/records` (quoted):** `"unit tolerance" AND "graph"` (`0`), `"proper tolerance" AND "graph"` (`0`), `"tolerance graph" AND "recognition"` (`0`).
- **GitHub Search API (repos):** `"unit tolerance" graph` (`0`), `"proper tolerance" graph` (`0`), `tolerance graph recognition` (`0`). *(Code search returned HTTP 401 without token.)*
- **`tools/arxiv_fetch.py query`:** `2609.12293v2` (updated `2026-10-01`, **explicitly confirms both remain open**); `2002.01349v2` (max-point tolerance, orthogonal); `1804.05258v2` (interval-like graphs, orthogonal); `1712.00008v4` (central max-point tolerance, orthogonal); `1709.09259v2` (veto interval, orthogonal). Catch-digraph queries returned only random/domination/circular-arc papers.
- **Web search (2020–2026):** `0` resolutions; confirms both `UnitTol-Rec` and `ProperTol-Rec` remain open.
- **Recommended Gate 2 check (if promoted):** Forward-citer check on `Golumbic–Trenk 2004`, `1001.3251` (`MSZ11`), and `2609.12293v2`, plus check `unit = 50%-tolerance` / `symmetric interval catch digraph` / `1D bidirectional wireless` / `range assignment` literature.

## Screen Notes & Verdict

See `notes/scout-5-screen.md` and `notes/probe_unit_tolerance.py` (pure-`int`/`Fraction` Z3, zero floats, exit `0`).
