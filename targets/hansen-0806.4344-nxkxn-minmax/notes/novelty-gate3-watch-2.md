# Gate 3 Final Novelty Check — `hansen-0806.4344-nxkxn-minmax` (`watch-2`)

- **Timestamp (UTC):** `2026-12-21T06:36:40Z`–`2026-12-21T06:39:04Z`
- **Watcher:** `watch-2` (strict role separation: author=`scout-4`, check=`check-2`, Gate 2=`watch-1`, audit=`audit-1` + `hansen-lit`, Gate 3=`watch-2`)
- **Target:** K. A. Hansen, T. D. Hansen, P. B. Miltersen, T. B. Sørensen, *"Approximability and Parameterized Complexity of Minmax Values"*, `arXiv:0806.4344v1` [`cs.GT`] (*WINE 2008*, LNCS 5385, pp. 684–695, `doi:10.1007/978-3-540-92185-1_74`), §*Conclusions and open problems* (`threat_arxiv.tex` L867–869): *"We leave as an open problem if the minmax value of an $n \times k \times n$ 0-1 game can be approximated within $\epsilon$ in time $(n \log(1/\epsilon))^{O(k)}$."*
- **Verdict:** **`PASS`** (zero prior resolutions found; Gate 2's #1 residual — all `3/3` citers of `arXiv:2610.20422` — CLOSED and ruled out, plus `S2 33/33` on `0806.4344`, `S2 32/32` on HMS 2010, `CrossRef` single-DOI `200`, `OCv2` across 6 DOIs, and `.tex` scans of 9 arXiv citers/related works; remaining API `429`s and paywalled VoRs disclosed below).

## 1. Local & Live arXiv Checks

- **`tools/novelty_grep.py`** (`0806.4344`, `2610.20422`, `978-3-540-92185-1_74`, `s00224-018-9887-9`, `minmax value`, `team-maxmin`, `team maxmin`): **`0` lines across `0/290` files** (`0.07s`).
- **`tools/isitsolved_watch.py query --no-fail`**: `0806.4344` (`{}`), `team-maxmin` (`{}`), `2610.20422` (`{}`), `minmax` (`4` unrelated hits: `IIS-C-5698` *GT3] MINMAX CIRCUIT*, `IIS-C-5600` MinMax-Betweenness, `Erdős 156`, circle-depth report `284a5dfd8719`).
- **`tools/arxiv_fetch.py query --id-list`** (`rc=0`, `9/9`, `comment`/`journal_ref` inspected verbatim):
  - `0806.4344v1` (`upd=2008-06-26T15:31:53Z`, `cmt=''`, `jref=''`) — unchanged.
  - `2610.20422v1` (`upd=2026-10-14T16:15:45Z`, `cmt=''`, `jref=''`) — unchanged.
  - `2408.02283v1`, `2308.08047v3`, `2307.01441v1` (*NIPS 2023*), `2208.02204v1`, `2207.07971v1`, `1711.06318v1` (strong NE), `1606.02221v1` (patrolling games with alarm systems) — comments/titles clean.
- **`tools/arxiv_fetch.py query` synonym/citation sweeps (`rc=0`):**
  - `all:"2610.20422"` -> `0`.
  - `all:"0806.4344"` -> `0`.
  - `all:"minmax value" AND (all:"k=2" OR all:"n x k x n" OR all:"nxkxn" OR all:"log(1/")` -> `1` (`0806.4344v1`).
  - `all:"team-maxmin" AND (all:"two actions" OR all:"2 actions" OR all:"constant")` -> `1` (`2307.01441v1`, `.tex`-scanned below).
  - `all:"parametric" AND (all:"zero-sum" OR all:"matrix game" OR all:"minmax")` -> `10` (unrelated robotics/PDE/control/Legendrian/PSRO/extensive-form proper equilibria `2611.07089`).
  - `all:"Real Computational Complexity" AND all:"Minmax"` -> `0`.

## 2. Closure of Gate 2 #1 Residual: All `3/3` Citers of `arXiv:2610.20422`

- **Semantic Scholar `ARXIV:2610.20422` (`HTTP 200`, `citationCount=3`, `fetched=3/3`):**
  1. **`arXiv:2611.18547`** (*Polynomial-Time Solvability of the Multi-Dimensional Slope Change Problem*): fetched via `tools/arxiv_fetch.py eprint` and `.tex`-scanned (`1` file) -> **`0` hits** on `0806.4344|hansen|miltersen|minmax|min-max|zero-sum|matrix game|team-maxmin|nash|threat|0-1 game|n x 2 x n|n x k x n`.
  2. **`arXiv:2611.04415`** (*Mixed-Integer Program Sensitivity Analysis via Branch-and-Bound Trees*): fetched and `.tex`-scanned (`15` files) -> **`0` hits**.
  3. **`CorpusId:296148448`** (A. Daniilidis, D. Salas, M. Schmidt, A. Svensson, *Optimization Online* `2026-09-28`, *"Irreparable Linear Bilevel Problems with Rotations"*): S2 metadata (`HTTP 200`) + `search_web` confirm continuity/non-attainment/perturbation analysis of LBPRs — completely distinct from game minmax values, $\{0,1\}$ matrices, or $n \times k \times n$ complexity.

## 3. Additional `.tex` Scans (9 Previously Unscanned ArXiv Citers/Related Works)

Fetched via `tools/arxiv_fetch.py eprint` (with gzip-tarball magic-byte handling) and regex-scanned for `0806\.4344|2610\.20422|n\times k\times n|n\times 2\times n|log(1/\eps|minmax value|two actions|2 actions`:

- **`2312.05010`** (`OCv2` citer of Hansen 2019, `2` files): `1` hit (`arxiv2.bbl:L260`, citation only).
- **`2211.10317`** (`OCv2` citer of HMS 2010, `2` files): `1` hit (`alpha_rank_collections.tex:L176`, Hawk-Dove phrase `two actions`).
- **`2006.08314`** (`OCv2` citer of Hansen 2019, `13` files): `1` hit (`SSMGComplexity.bbl:L168`, citation only).
- **`2602.10096`** (`S2` citer of HMS 2010, `8` files): **`0` hits**.
- **`2408.02283`** (`S2` citer of `0806.4344`, `2` files): `3` hits (`.bbl`, `IteratedLP` summary, *Kuhn* parametric testbed).
- **`2308.08047`** (`S2` citer of `0806.4344`, `2` files): `2` hits (`.bbl`, Schulman–Vazirani 2017 PoU duality gap).
- **`2307.01441`** (`S2` citer of `0806.4344`, `2` files): `3` hits (`.bbl` x2, TME definition `sample.tex:L160`).
- **`2208.02204`** (`S2` citer of `0806.4344`, `23` files): `4` hits (`.bbl` x2, `intro.tex:L29`, `related.tex:L12` read in full — concerns `CLS`-hardness of `poly(log(1/eps))` *Nash equilibrium* in many-player Markov/potential/binary-action team games, distinct from `n x 2 x n` minmax value).
- **`2207.07971`** (*Li et al. 2024* survey, `1` file): `5` hits (`.bbl` x2, `L315` read in full — Stackelberg GSGs with multiple followers, Conitzer–Sandholm 2006; `L446` BLP/MILP formulation of GSGs/SSGs).

## 4. Citation Graphs, CrossRef, Registries & GitHub

- **Semantic Scholar (`HTTP 200` on 3 key IDs):**
  - `ARXIV:0806.4344`: **`33/33`** (`cnt=33`, all titles match Gate 2 clear list).
  - `ARXIV:2610.20422`: **`3/3`** (all closed in §2 above).
  - `DOI:10.1007/978-3-642-16170-4_18` (HMS SAGT 2010): **`32/32`** (`cnt=32`, all titles inspected; equilibrium refinements / proper / trembling-hand / ESS / rational proofs; `2602.10096` `.tex`-scanned above).
- **OpenAlex single-work counts (`HTTP 200`, unchanged):** `W7161922379` (`2610.20422`, `c=3`), `W1769087895` (`0806.4344`, `c=39`), `W2891099160` (Hansen 2019 `s00224-018-9887-9`, `c=14`), `W2078340238` (Matsui 1996 `10.1007/bf00121658`, `c=176`).
- **OpenCitations v2 (`HTTP 200`, 6 DOIs):** `10.1007/s00224-018-9887-9` (`10`), `10.1007/978-3-319-66700-3_10` (`4`), `10.1007/978-3-642-33996-7_9` (`0`), `10.1007/978-3-642-16170-4_18` (`20`), `10.1016/j.geb.2009.04.016` (`24`), `10.1016/j.geb.2026.01.006` (`0`).
- **CrossRef single-DOI (`HTTP 200`, closing Gate 2's CrossRef `429`):**
  - `10.1007/978-3-540-92185-1_74`: `ref_by=9` (matches `TARGET.md`).
  - `10.1007/s00224-018-9887-9`: `ref_by=9`; `10.1007/978-3-319-66700-3_10`: `ref_by=3`.
  - All `7` new 2024–2026 `OCv2` DOIs resolved via CrossRef titles and ruled out: `10.1007/978-3-032-03639-1_5` (CDS financial networks, 2025-09), `10.1007/s00453-025-01351-7` (geometric thickness $\exists\mathbb{R}$, 2025-11), `10.1007/s10589-025-00702-y` (sequence-form path-following NE, 2025-06), `10.1287/mnsc.2024.06771` (DRL multistage auctions, 2026-09), `10.1145/3787971` ($\alpha$-Rank-Collections, 2026-03), `10.1007/s00199-024-01565-w` (perfect stationary equilibria in stochastic games, 2024-04), `10.1007/978-981-96-6585-3_12` (NashConv descent two-team zero-sum, 2025).
- **GitHub REST API (`HTTP 200`):** `trureturing` `0`, `solved-conjectures` `0`, `truth-mines` `0`, `"0806.4344"` `0`, `"2610.20422"` `0`, `"team-maxmin" ("2 actions" OR "two actions" OR "0-1")` `4` FPs (Poker-Collusion/runtime/PostHog/arxiv-daily), `"minmax value" "0-1" "game"` `112` generic hits (top 5 unrelated: stochastic games, dart analytics, atlas-lean feasible lotteries, TauCetiRoadmap, totk).
- **HexagonMath (`HTTP 200`):** `0806.4344`, `2610.20422`, `minmax value`, `team-maxmin`, `parametric constraint` -> all `total=0`.
- **Zenodo (`HTTP 200`, `curl --max-time 8`):** `"0806.4344"` `0`, `"2610.20422"` `0`, `"team-maxmin"` `0`, `"minmax value"` `0` (`"minmax value" game` returned `32,541` wildlife/ecology FPs on `game`).
- **Figshare (`HTTP 200`):** `0806.4344` `5` numeric FPs, `2610.20422` `5` numeric FPs, `team-maxmin` `0`.
- **`search_web` (4 targeted queries):** `2610.20422` / Boveroux–Carvalho–Lodi–Louveaux, `"Irreparable Linear Bilevel Problems with Rotations"`, `"team-maxmin"` two-action/constant-action hardness/FPTAS, `BHM`/`Bilò`/`Filos-Ratsikas`/`Melissourgos`/`Laraki–Lasserre 2012`/`Zeng 2025` -> `0` prior resolutions found.

## 5. Disclosed Residuals & Uncovered Sources

- **OpenAlex `filter=cites:`:** `HTTP 429` (shared-IP daily budget, resets `~04:40 UTC`). `W1769087895` (`0806.4344`) was previously swept `36/36` at Step-0 (`watch-3`); `W7161922379` (`2610.20422`) `3/3` is now CLOSED via S2 above; `W2891099160` (`14` citers) is partially covered by `OCv2` (`10/14`); `W2078340238` (Matsui 1996, `176` citers) was not enumerated.
- **Semantic Scholar `429`:** `DOI:10.1007/s00224-018-9887-9`, `DOI:10.1007/978-3-319-66700-3_10`, `DOI:10.1007/978-3-642-33996-7_9`, `DOI:10.1016/j.geb.2009.04.016`.
- **Paywalled VoRs not read in full:** Hansen 2019 *TOCS* (`10.1007/s00224-018-9887-9` — note `AUDIT.md` §4 proves its $\exists\mathbb{R}$-completeness cannot apply to $k=2$, since deciding $v_1^*\le\alpha$ for $n\times 2\times n$ lies in $\mathsf{NP}$ via `2610.20422` §3.3), SAGT 2017 (`10.1007/978-3-319-66700-3_10`), Borgs et al. *GEB* 2010 (`10.1016/j.geb.2009.04.016`), EHV 2012 (`10.1007/978-3-642-33996-7_9`), HMS 2010 (`10.1007/978-3-642-16170-4_18`), `j.geb.2026.01.006` (arXiv `2301.02129` scanned at Gate 2), `10.65109/TBAX6220`, `10.1016/j.neucom.2024.128509`, `s11432-022-3777-y` (arXiv `2207.07971` scanned above), Laraki–Lasserre 2012, Melissourgos 2019 thesis, and `1711.06318`/`1606.02221` (arXiv titles/metadata only).
- **Not queried:** Google Scholar, DBLP (noted `202` in `AUDIT.md`), OEIS (no integer sequence in statement).
