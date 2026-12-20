# Gate 2 Novelty Audit (`watch-2`) — `als-1002.1033-near-bipartite-pu3`

- **Verdict:** **`PASS`** (zero prior solution, erratum, retraction, or preprint collision found)
- **Timestamp:** `2026-12-20T12:32Z`
- **Target:** M. Abreu, D. Labbate, and J. Sheehan, *"Pseudo and Strongly Pseudo $2$-Factor Isomorphic Regular Graphs"*, `arXiv:1002.1033v1` (`2010-02-04`, **16.9 yrs**; *Eur. J. Combin.* **33**(8):1847–1856, 2012, `doi:10.1016/j.ejc.2012.05.002`), §3 Problem `\ref{furthprob3}` [Problem 3.8] (`1002.1033.src` L457).

## 1. Verbatim Primary Source

- **`1002.1033.src` (1098 lines):** Verified verbatim L443–520 (incl. definition of *near bipartite* at L455, `\begin{prob}\label{furthprob3}` at L457, and star-product remarks at L465–505; zero girth-4 near-bipartite $PU(3)$ example listed).

## 2. Citation Graph & `#1245` Direct `.src` Reads

- **Semantic Scholar (`DOI:10.1016/j.ejc.2012.05.002`):** `8/8 next=None` (`S2 ARXIV:1002.1033` returned `429`).
- **OpenAlex single-work (`filter=cites:` daily-capped `HTTP 429`):**
  - `W1538511848` (`ejc.2012.05.002`): `cited=6, retr=False` (`2025:1` = `2408.08128` -> `j.disc.2025.114442`, `2024:1` = `2408.04642`, `2013:3`, `2012:1`) — all covered by `S2=8/8`!
  - `W2073874110` (`10.1007/s10474-012-0272-x`, Ku–Wong): `cited=0, retr=False`.
  - `W1996593094` (`10.1016/j.endm.2013.05.037`, odd 2-factored snarks): `cited=0, retr=False`.
  - `W2002000470` (`10.1016/j.jctb.2013.05.001`, snarks): `cited=153, retr=False`.
  - **Quota flag (if promoted):** `W1538511848` (optional; `S2=8/8` already exceeds `OA=6`).
- **Direct `.src` reads (`rc=0`):**
  - **`2408.04642/main.tex`** (Labbate–Romaniello Aug 2024 survey, L135–165 & L625–745 read): repeats `emptyodd`, `furthprob1`, `furthprob2`, omits `furthprob3`, zero mention of near-bipartite girth-4 $PU(3)$ graphs (L143 cites $K_4 * K_4$ only; L145 cites Gorsky–Johanni non-tight 3-edge cut).
  - **`2408.08128`** (Gorsky–Johanni–Wiederrecht, *DM* 2025): Pfaffian braces / girth $\ge 6$, zero mention of `furthprob3` or near-bipartite $PU(3)$.

## 3. Closed Gate 1 Residuals & Independent `#1194` Sweep

- **Closed `GH "furthprob3"` (`SSL timeout` → `200 OK`):** `0` hits; `"1002.1033"` → `0` hits.
- **`GH search/repositories` (`200 OK`):** `"pseudo 2-factor"` → `1` (`tiboat/2FactorParityChecker`, cubic bipartite); `"2-factor hamiltonian"` → same `1`.
- **Closed `isitsolved` (`HTTP 500` → `200`):** `"1002.1033"` → `{}`; `"pseudo 2-factor"` → unrelated Eulerian/log-canonical entries.
- **`Figshare`, `HexagonMath`, quoted `Zenodo`, `novelty_grep`:** `0/0` across all queries.
- **`search_web` (`5` synonym-shift queries):** `"near bipartite" "PU(3)"`, `"near-bipartite" "2-factor Hamiltonian"`, `10.1016/j.ejc.2012.05.002` / `1002.1033`, `"2-factor Hamiltonian" "non-bipartite"`, `"star product" "K_{3,3}" "2-factor"` → `0` prior solutions.

## 4. Disclosed Residuals (for Gate 3)

- `CR` returned `HTTP 429` on all 4 DOIs; `OA filter=cites:` daily-capped (`429`; `W1538511848 cit=6` vs `S2=8/8`); `S2 ARXIV:1002.1033` `429`.
- 2 `GH search/issues` queries hit `403 rem=0` (`"2-factor hamiltonian" "near-bipartite"`, `"pseudo 2-factor isomorphic"` — Gate 1 already queried the latter, returning only `arxiv-2504.12095`).
- Live `arXiv` (`--no-cache`, `4/4` queries, all completed): `"2-factor hamiltonian" AND "bipartite"` (`3`, incl. `2504.12095v2` Gray graph), `"pseudo 2-factor"` (`6`, incl. unrelated `2510.12155v1`), `"2-factor isomorphic" AND "near"` (`0`), `"PU(3)" AND "cubic"` (`1`, plutonium physics `2102.02034v1`). Snapshots (`watch-4`/`watch-1`): `0` hits.
- Paywalled VoRs: `10.1016/j.ejc.2012.05.002`, `10.1007/s10474-012-0272-x`, `10.1016/j.endm.2013.05.037`, `10.1016/j.jctb.2013.05.001`.
