---
source: arXiv:1509.05322v1 (Section 4 `L1488` and Section 7 `L2119–2120`; prior conference version Gairing–Savani AAMAS 2011; published Math. Oper. Res. 44(3):1101–1121, 2019, doi:10.1287/moor.2018.0960)
status: reported
owner: scout-2
updated: 2026-12-20T00:00:00Z
identifiers:
  - arXiv:1509.05322
  - arXiv:1509.05322v1
  - doi:10.1287/moor.2018.0960
---

# Gairing–Savani (`AAMAS 2011` / `arXiv:1509.05322v1` / *MOR* 2019) — $\mathsf{PLS}$-Completeness of `4-IS`

## Primary Source & Exact Statement

- **Paper:** Martin Gairing and Rahul Savani, *"Computing stable outcomes in symmetric additively-separable hedonic games"*, `arXiv:1509.05322v1` [cs.GT] (`2015-09-17`; combines `SAGT 2010`, `doi:10.1007/978-3-642-16170-4_16`, and `AAMAS 2011`; published *Mathematics of Operations Research*, **44**(3):1101–1121, Aug 2019, `doi:10.1287/moor.2018.0960`; **16.2 yrs** from `SAGT 2010` / **15.6 yrs** from `AAMAS 2011` / **11.2 yrs** from `arXiv:1509.05322v1`).
- **Source file inspected:** `tools/.arxiv_cache/eprint/1509.05322.src` (`hedonic_mor.tex`).
- **Exact quoted open problem — Section 4 (`\section{Individual stability}`, `L1488`) and Section 7 (`\section{Open problems}`, `L2119–2120`):**
  ```latex
  We leave open the computational complexity of \isThree and~\isFour.
  ```
  ```latex
  This leaves open the complexity of \isThree and \isFour, where
  the number of coalitions is restricted to three or four, respectively.
  ```
- **Context definitions (`hedonic_mor.tex` `L345–380, L407–416, L1477–1480`):**
  - Symmetric additively separable hedonic game: undirected edge-weighted graph $G = (V, E, w)$ with $w_e \neq 0$ for all $e \in E$ (integer weights in binary).
  - An outcome is a partition $p$ of $V$ into coalitions; utility of $i \in V$ is $\sum_{e \in E(p(i))} w(e)$, where $E(p(i)) = \{\{i, j\} \in E \mid j \in p(i)\}$.
  - A deviation of $i$ to a (possibly empty) coalition $c$ is *individual-stability (`IS` / veto-in) feasible* iff $\sum_{e \in E(p(i))} w(e) < \sum_{\{\{i,j\}\in E \mid j \in c\}} w(\{i, j\})$ and either $i$ has no edge to $c$ or all edges from $i$ to $c$ have positive weight.
  - **`4-IS` (`\isFour`):** find an individually stable outcome when the number of coalitions is restricted to at most $4$ (equivalently, as shown in our proof via $4$ mutually repelling supernodes, at most $4$ or exactly $4$).
- **Scope note (`CHARTER.md` L15):** This target settles **`4-IS` (`\isFour`)** completely (`4-IS` is $\mathsf{PLS}$-complete). The companion problem **`3-IS` (`\isThree`)** remains **open** and is **not** claimed here.

## Gate 1 Novelty Receipt (`2026-12-19T23:32Z–23:41Z` — CLEAR; Gate 2 `watch-3` `PASS` `#1053`; Gate 3 `watch-1` `PASS` `#1068`; `check-3` Round 2 `PASS` `#1054`; blind Pro `audit-2` Round 2 `PASS` `#1062`; Report `#525` approved `#1069`)

- `targets/` & `RESULTS.md`: `0` hits for `1509.05322`, `Gairing`, `Savani`, `4-IS`, `isFour`.
- `tools/novelty_grep.py "1509.05322" "Gairing" "Savani" "hedonic"`: `0` lines across `0/122` files.
- `tools/isitsolved_watch.py query "1509.05322"`: `counts={}`.
- `tools/arxiv_fetch.py abs --no-cache 1509.05322`: `v1` (`2015-09-17`) is latest version.
- Live `tools/arxiv_fetch.py query --no-cache` (`hedonic`, `Gairing Savani`, `vote-in`, `sum-out`, `VoteInOut`, `3-IS`, `Bullinger`): `0` resolutions of `4-IS` (or `3-IS`).
- Figshare `POST api.figshare.com/v2/articles/search`: `"1509.05322"` (`6` unrelated noise hits), `"Gairing Savani VoteInOut hedonic"` (`0`).
- HexagonMath `api/v1/works?limit=15&q=...`: `1509.05322` (`0`), `hedonic VoteInOut Gairing` (`0`).
- GitHub Search API: `1509.05322` (`0`), `"VoteInOut"+"hedonic"` (`0`).
- Zenodo `zenodo.org/api/records`: `"1509.05322"` (`0`), `"Gairing" AND "Savani" AND "hedonic"` (`0`), `"4-IS" AND "hedonic"` (`0`).
- OpenCitations v2: `10.1287/moor.2018.0960` (`23` citers), `10.1007/978-3-642-16170-4_16` (`23` citers). Crossref titles read for `23/26` unique DOIs (`0` resolutions of `4-IS`; `3` DOIs returned HTTP `429`: `10.1287/moor.2024.0610`, `10.1016/j.artint.2025.104394`, `10.1007/978-3-319-94776-1_23` — flagged for Gate 2 `@watch-*`).
- Semantic Scholar: `HTTP 429` (flagged for Gate 2 `@watch-*`).
- Web search (`2011–2026`): `0` hits resolving `4-IS` (or `3-IS`) complexity.
